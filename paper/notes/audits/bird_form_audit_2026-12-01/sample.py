#!/usr/bin/env python3
"""Draw the audit sample of the BIRD dev form split (Table S7).

Rebuilds the "other" group of the correct predictions of the method (line k2, round 4) with the
rule of `form_facts` in paper/manuscript/tools/paper_numbers.py (the names each query reads from
`gold_tables_columns`, the schema from `prompt_schema`), checks the group sizes against
`form_facts` itself (191 for the method, 136 for FedAvg SFT round 4), and draws 100 row ids with
random.Random(0).sample on the sorted ids.

Writes beside this file:
  sample.jsonl   the 100 items, without any test-suite verdict
  ts.jsonl       the test-suite verdict of each item, kept apart for the last step

Run from paper/manuscript:
  ../../fedicl-sql/.venv/bin/python ../notes/audits/bird_form_audit_2026-12-01/sample.py
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "paper" / "manuscript" / "tools"))
import paper_numbers as pn  # noqa: E402

sys.path.insert(0, str(pn.CODE))
from fedls_sql.preference.hints import gold_tables_columns  # noqa: E402

DEV = pn.CODE / "data" / "raw" / "bird" / "dev_20240627" / "dev.json"
N = 100
SEED = 0
EXPECT = {"k2": 191, "fedavg": 136}


def other_right(d: pn.Data, line: str) -> dict:
    """Correct predictions outside the gold group, as form_facts splits them: row id -> names."""
    k = pn.key("bird", line, 4)
    out, schemas = {}, {}
    for row_id, x in d.rows_of[k].items():
        if x["db_id"] not in schemas:
            schemas[x["db_id"]] = pn.prompt_schema(x["full_prompt"])
        schema = schemas[x["db_id"]]
        g = gold_tables_columns(x["gold"], schema)
        p = gold_tables_columns(x["predicted"], schema) if x["predicted"].strip() else None
        same = g is not None and p is not None and set(g[0]) == set(p[0]) and set(g[1]) == set(p[1])
        if not same and x["ex"] == "1":
            out[row_id] = (g, p)
    return out


def main() -> None:
    d = pn.Data()
    facts = pn.form_facts(d)
    groups = {}
    for line, n in EXPECT.items():
        groups[line] = other_right(d, line)
        official = facts[f"form.bird.{line}.4.other_right"][0]
        if len(groups[line]) != n or official != n:
            raise SystemExit(f"{line}: rebuilt {len(groups[line])}, form_facts {official}, expected {n}")
    dev = json.loads(DEV.read_text())
    k, base = pn.key("bird", "k2", 4), pn.key("bird", "fedavg", 4)
    ids = random.Random(SEED).sample(sorted(groups["k2"]), N)
    with open(HERE / "sample.jsonl", "w") as f, open(HERE / "ts.jsonl", "w") as t:
        for row_id in ids:
            x, q = d.rows_of[k][row_id], dev[int(row_id)]
            if q["question"] != x["question"] or q["db_id"] != x["db_id"]:
                raise SystemExit(f"row {row_id}: dev.json does not match the predictions")
            g, p = groups["k2"][row_id]
            f.write(json.dumps({
                "row_id": row_id, "db_id": x["db_id"], "question": x["question"],
                "evidence": q.get("evidence", ""), "difficulty": q.get("difficulty", ""),
                "gold": x["gold"], "predicted": x["predicted"],
                "gold_tables": g[0] if g else None, "gold_columns": g[1] if g else None,
                "pred_tables": p[0] if p else None, "pred_columns": p[1] if p else None,
                "baseline_correct": d.rows_of[base][row_id]["ex"] == "1",
            }) + "\n")
            t.write(json.dumps({"row_id": row_id, "ts": int(d.ts_of[k][row_id])}) + "\n")
    print(f"k2 other right {len(groups['k2'])}, fedavg other right {len(groups['fedavg'])}; wrote {N} items")


if __name__ == "__main__":
    main()
