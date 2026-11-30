#!/usr/bin/env python3
"""For the items where the audit verdict and the test-suite verdict disagree, find the suite
variants (fedicl-sql/db_fuzz_cache/bird_dev_suite, seed 0, variants 00 to 99) on which the gold
and the prediction differ, so the reason of the suite can be read.

Approximates the suite's rule: a variant is looked at when the gold runs there and returns at
least one row; results are compared as sets. It does not apply the suite's LIMIT-tie rule, so a
variant listed here may be one the suite does not count when the gold has LIMIT. Read-only.

    python3 ts_check.py
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUITE = HERE.parents[3] / "fedicl-sql" / "db_fuzz_cache" / "bird_dev_suite"


def run(path: Path, sql: str):
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    con.execute("PRAGMA query_only = 1")
    try:
        return set(con.execute(sql).fetchall())
    except Exception as e:  # noqa: BLE001
        return f"error: {e}"
    finally:
        con.close()


def main() -> None:
    items = {x["row_id"]: x for x in map(json.loads, open(HERE / "sample.jsonl"))}
    final = {x["row_id"]: x["verdict_final"] for x in map(json.loads, open(HERE / "final_verdicts.jsonl"))}
    ts = {x["row_id"]: x["ts"] for x in map(json.loads, open(HERE / "ts.jsonl"))}
    rows = [r for r in final if (final[r] in "ER" and ts[r] == 0) or (final[r] == "C" and ts[r] == 1)]
    with open(HERE / "ts_check.jsonl", "w") as f:
        for r in rows:
            x = items[r]
            looked, differ, examples = 0, 0, []
            for k in range(100):
                p = SUITE / x["db_id"] / f"{x['db_id']}_fuzz_s0_{k:02d}.sqlite"
                g = run(p, x["gold"])
                if isinstance(g, str) or not g:
                    continue
                looked += 1
                q = run(p, x["predicted"])
                if q != g:
                    differ += 1
                    if len(examples) < 2:
                        examples.append({"variant": k, "gold": repr(sorted(g, key=repr)[:4])[:250],
                                         "pred": repr(q if isinstance(q, str) else sorted(q, key=repr)[:4])[:250]})
            out = {"row_id": r, "verdict": final[r], "ts": ts[r], "variants_looked": looked,
                   "variants_differ": differ, "examples": examples}
            f.write(json.dumps(out) + "\n")
            print(json.dumps(out))


if __name__ == "__main__":
    main()
