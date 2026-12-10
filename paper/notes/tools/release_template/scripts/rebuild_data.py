"""Rebuild the processed data and the client partitions of the experiments, and check them.

The repository ships no benchmark text. This script turns the downloaded BIRD and
Spider releases (`data/raw/`) into the CSV files the experiments read
(`processed_data/`): the training and evaluation sets and the eight client
partitions. It then compares every file with the identity recorded in
`data_manifest/` (row count, columns and a hash of the rows, and the split
metadata of each partition), so a rebuilt file is known to hold the same rows, in
the same order, as the file used in the experiments.

    uv run python scripts/rebuild_data.py --download   # download, rebuild, check
    uv run python scripts/rebuild_data.py              # rebuild and check (data/raw/ present)
    uv run python scripts/rebuild_data.py --check-only # check existing files

Steps (each is skipped when its output exists):

1. Spider: `build_processed.py` (train 8,659, dev 1,034), then
   `materialize_protocol_v2_dataset.py`; Spider test, Spider-Syn and
   Spider-Realistic with their `build_processed_*.py` scripts.
2. BIRD: `build_processed_bird.py` (train 9,428, dev 1,534), then
   `materialize_protocol_v2_dataset.py --source-row-ids position`.
3. The files are written with the line endings of the files used in the
   experiments (recorded in `data_manifest/files.json`), so the hashes in the
   partition metadata match.
4. Database tiers (`build_db_tiers.py`; Spider's hardness rules, on the query
   parsed by sqlglot for BIRD) and the client partitions (`build_federated.py`,
   split seed 42).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data_manifest"
SPIDER = "processed_data/protocol_v2/SPIDER/processed_train8659_dev1034"
BIRD = "processed_data/protocol_v2/BIRD/original_train9428_dev1534"
SPIDER_TEST = "processed_data/SPIDER_TEST/test.csv"
SPLITS = [  # (dataset dir, split, build_federated options)
    (SPIDER, "alpha_0.1/k5", ["--alpha", "0.1", "--n-clients", "5"]),
    (SPIDER, "alpha_0.5/k5", ["--alpha", "0.5", "--n-clients", "5"]),
    (SPIDER, "alpha_0.5/k10", ["--alpha", "0.5", "--n-clients", "10", "--min-client-dbs", "3"]),
    (SPIDER, "iid/k5", ["--iid", "--n-clients", "5"]),
    (BIRD, "alpha_0.1/k5", ["--alpha", "0.1", "--n-clients", "5"]),
    (BIRD, "alpha_0.5/k5", ["--alpha", "0.5", "--n-clients", "5"]),
    (BIRD, "alpha_0.5/k10", ["--alpha", "0.5", "--n-clients", "10", "--min-client-dbs", "3"]),
    (BIRD, "iid/k5", ["--iid", "--n-clients", "5"]),
]


def step(argv: list[str], done: Path | None = None) -> None:
    if done is not None and done.exists():
        print(f"skip (exists): {done.relative_to(ROOT)}")
        return
    print("run:", " ".join(argv), flush=True)
    subprocess.run([sys.executable, *argv], cwd=ROOT, check=True)


def set_line_endings(rel: str, files: dict) -> None:
    """Write `rel` with the line endings of the file used in the experiments."""
    path = ROOT / rel
    data = path.read_bytes()
    lf = data.replace(b"\r\n", b"\n")
    want = lf if files[rel]["line_endings"] == "lf" else lf.replace(b"\n", b"\r\n")
    if want != data:
        path.write_bytes(want)


def rows_identity(path: Path, columns: list[str]) -> tuple[int, str, list[str]]:
    """Row count and hash of the rows over `columns`, and the extra columns whose value varies
    across rows (a column the current builder adds with one constant value is not a difference)."""
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in columns if c not in reader.fieldnames]
        if missing:
            raise SystemExit(f"{path}: missing columns {missing}")
        extra = [c for c in reader.fieldnames if c not in columns]
        rows, values = [], {c: set() for c in extra}
        for row in reader:
            rows.append([row[c] for c in columns])
            for c in extra:
                values[c].add(row[c])
        filled = {c for c, v in values.items() if len(v) > 1}
    body = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows).encode("utf-8")
    return len(rows), hashlib.sha256(body).hexdigest(), sorted(filled)


def check(files: dict) -> bool:
    ok = True
    for rel, want in sorted(files.items()):
        path = ROOT / rel
        if not path.is_file():
            print(f"MISSING {rel}")
            ok = False
            continue
        n, digest, filled = rows_identity(path, want["columns"])
        same = n == want["rows"] and digest == want["content_sha256"] and not filled
        print(f"{'ok' if same else 'DIFFERS'} {rel} ({n} rows)")
        ok &= same
    for meta in sorted(MANIFEST.rglob("federated/*/*/meta.json")):
        rel = meta.relative_to(MANIFEST)
        built = ROOT / rel
        if not built.is_file():
            print(f"MISSING {rel}")
            ok = False
            continue
        want, got = json.loads(meta.read_text(encoding="utf-8")), json.loads(built.read_text(encoding="utf-8"))
        same = want["db_client"] == got["db_client"] and want["file_sha256"] == got["file_sha256"]
        print(f"{'ok' if same else 'DIFFERS'} {rel} (client of every database, hash of every client file)")
        ok &= same
    return ok


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--download", action="store_true", help="download BIRD, Spider, Spider-Syn and "
                    "Spider-Realistic into data/raw/ first")
    ap.add_argument("--check-only", action="store_true")
    args = ap.parse_args()
    files = json.loads((MANIFEST / "files.json").read_text(encoding="utf-8"))
    if not args.check_only:
        if args.download:
            for script in ("download_spider", "download_spider_syn", "download_spider_realistic",
                           "download_bird"):
                step([f"scripts/{script}.py"])
        step(["scripts/build_processed.py"], ROOT / "processed_data/SPIDER/centralized/train.csv")
        step(["scripts/materialize_protocol_v2_dataset.py", "--train-csv",
              "processed_data/SPIDER/centralized/train.csv", "--test-csv",
              "processed_data/SPIDER/centralized/test.csv", "--dataset-profile", "spider",
              "--dataset-version", "spider-processed-train8659-dev1034", "--out", SPIDER],
             ROOT / SPIDER / "centralized/train.csv")
        step(["scripts/build_processed_spider_test.py"], ROOT / SPIDER_TEST)
        step(["scripts/build_processed_spider_syn.py"], ROOT / "processed_data/SPIDER_SYN/test.csv")
        step(["scripts/build_processed_spider_realistic.py"], ROOT / "processed_data/SPIDER_REALISTIC/test.csv")
        step(["scripts/build_processed_bird.py"], ROOT / "processed_data/BIRD/centralized/train.csv")
        step(["scripts/materialize_protocol_v2_dataset.py", "--train-csv",
              "processed_data/BIRD/centralized/train.csv", "--test-csv",
              "processed_data/BIRD/centralized/test.csv", "--dataset-profile", "bird_with_evidence",
              "--dataset-version", "bird-original-train9428-dev1534", "--source-row-ids", "position",
              "--out", BIRD], ROOT / BIRD / "centralized/train.csv")
        for rel in files:
            if "/federated/" not in rel and (ROOT / rel).is_file():
                set_line_endings(rel, files)
        step(["scripts/build_db_tiers.py", "--train-csv", f"{SPIDER}/centralized/train.csv",
              "--dataset-profile", "spider", "--out", f"{SPIDER}/db_tiers.json"], ROOT / SPIDER / "db_tiers.json")
        step(["scripts/build_db_tiers.py", "--train-csv", f"{BIRD}/centralized/train.csv",
              "--dataset-profile", "bird_with_evidence", "--hardness", "structural",
              "--out", f"{BIRD}/db_tiers.json"], ROOT / BIRD / "db_tiers.json")
        for base, split, options in SPLITS:
            spider = base == SPIDER
            tests = [f"{base}/centralized/test.csv"] + ([SPIDER_TEST] if spider else [])
            step(["scripts/build_federated.py", "--train-csv", f"{base}/centralized/train.csv",
                  "--test-csv", *tests, "--dataset-profile", "spider" if spider else "bird_with_evidence",
                  "--db-tiers", f"{base}/db_tiers.json", *options, "--seed", "42",
                  "--out", f"{base}/federated/{split}"], ROOT / base / "federated" / split / "meta.json")
    if not check(files):
        raise SystemExit("some rebuilt files differ from the files of the experiments (see above)")
    print("all processed files match the files of the experiments")


if __name__ == "__main__":
    main()
