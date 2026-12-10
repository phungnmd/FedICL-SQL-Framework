"""Paired exact McNemar tests with Holm-adjusted p-values, between prediction CSVs.

Each comparison pairs two prediction files of the same evaluation set row by row
(`ex` column) and tests the questions that exactly one of them answers correctly
(two-sided exact binomial test). The Holm correction runs over all comparisons of
one call.

    uv run python scripts/paired_tests.py --paper
    uv run python scripts/paired_tests.py --pair "my test=method.csv,baseline.csv" --pair ...

`--paper` runs the comparisons of the paper (FedExec-SQL after 4 rounds against each
baseline) on the committed predictions listed in `paper_results/ROWS.csv`.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from fedls_sql.eval.stats import holm, mcnemar_exact  # noqa: E402

MAIN = "Qwen2.5-Coder-1.5B-Instruct"
# (set, model, seed of both rows, baseline line, baseline round or epoch); the method is k2 after 4 rounds
PAPER = [
    ("BIRD dev", MAIN, 0, "fedavg", 4),
    ("BIRD dev", MAIN, 1, "fedavg", 4),
    ("BIRD dev", MAIN, 2, "fedavg", 4),
    ("BIRD dev", MAIN, 0, "fedprox", 4),
    ("BIRD dev", MAIN, 0, "feddpo", 4),
    ("BIRD dev", MAIN, 0, "central", 3),
    ("Spider test", MAIN, 0, "fedavg", 4),
    ("Spider test", MAIN, 0, "feddpo", 4),
    ("Spider test", MAIN, 0, "central", 3),
    ("Spider test", "Qwen2.5-Coder-0.5B-Instruct", 0, "fedavg", 4),
    ("Spider test", "DeepSeek-Coder-1.3B-Instruct", 0, "fedavg", 4),
]


def read_ex(path: str | Path) -> dict[str, int]:
    with open(path, encoding="utf-8", newline="") as handle:
        return {row["row_id"]: int(row["ex"]) for row in csv.DictReader(handle)}


def compare(method: str | Path, baseline: str | Path) -> dict:
    a, b = read_ex(method), read_ex(baseline)
    if a.keys() != b.keys():
        raise SystemExit(f"{method} and {baseline} do not cover the same rows")
    only_a = sum(a[i] and not b[i] for i in a)
    only_b = sum(b[i] and not a[i] for i in a)
    return {"n": len(a), "ex_a": round(100 * sum(a.values()) / len(a), 2),
            "ex_b": round(100 * sum(b.values()) / len(b), 2),
            "only_a": only_a, "only_b": only_b, "p": mcnemar_exact(only_a, only_b)}


def paper_pairs() -> dict[str, tuple[str, str]]:
    with open(ROOT / "paper_results" / "ROWS.csv", encoding="utf-8", newline="") as handle:
        rows = {(r["set"], r["model"], int(r["seed"]), r["line"], int(r["round"])): r["predictions"]
                for r in csv.DictReader(handle)}
    pairs = {}
    for ds, model, seed, line, rnd in PAPER:
        name = f"{ds}, {model}, seed {seed}: FedExec-SQL vs {line} (round or epoch {rnd})"
        pairs[name] = (ROOT / rows[(ds, model, seed, "k2", 4)], ROOT / rows[(ds, model, seed, line, rnd)])
    return pairs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--paper", action="store_true", help="the comparisons of the paper")
    ap.add_argument("--pair", action="append", default=[], metavar="NAME=A.csv,B.csv")
    args = ap.parse_args()
    pairs = paper_pairs() if args.paper else {}
    for spec in args.pair:
        name, _, files = spec.partition("=")
        a, _, b = files.partition(",")
        if not (name and a and b):
            ap.error(f"--pair expects NAME=A.csv,B.csv, got {spec!r}")
        pairs[name] = (a, b)
    if not pairs:
        ap.error("give --paper or at least one --pair")
    results = {name: compare(a, b) for name, (a, b) in pairs.items()}
    adjusted = holm({name: r["p"] for name, r in results.items()})
    print("| Comparison | EX A | EX B | Delta | Only A | Only B | p | Holm p |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for name, r in results.items():
        print(f"| {name} | {r['ex_a']:.2f} | {r['ex_b']:.2f} | {r['ex_a'] - r['ex_b']:+.2f} | "
              f"{r['only_a']} | {r['only_b']} | {r['p']:.2g} | {adjusted[name]:.2g} |")


if __name__ == "__main__":
    main()
