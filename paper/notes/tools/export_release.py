#!/usr/bin/env python3
"""Build the public code release of FedExec-SQL from one commit of fedicl-sql.

    python3 paper/notes/tools/export_release.py                 # origin/main of fedicl-sql
    python3 paper/notes/tools/export_release.py --sha <commit>  # another commit
    python3 paper/notes/tools/export_release.py --out <dir>     # default: release/FedExec-SQL

The folder is rebuilt from the committed tree (`git archive`), never from the
working tree, and everything in it except `.git/` and a local `.venv/` is replaced:

1. code: the files of CODE_FILES and the tests not in TEST_EXCLUDED, then
   `release_code.patch` (removal of unreported features, neutral docstrings,
   a platform-neutral vLLM launcher); every other file of fedls_sql/, scripts/,
   experiments/ and tests/ must match EXCLUDED, so a file added upstream stops
   the export until it is classified here;
2. `release_template/`: the hand-written files (README, .gitignore, Makefile,
   scripts/rebuild_data.py, scripts/paired_tests.py), copied over the code;
3. `docs/extended_results/` as committed;
4. `data_manifest/`: the identities of the processed data and client partitions
   (no benchmark text), from processed_data/ of the commit;
5. `paper_results/`: the compact records of the rows the paper uses, found from
   section 12 of paper/manuscript/generated/results.md (written by `make numbers`)
   and the ARMS table of overview_results.py; prediction CSVs keep the model's
   output and the scores and drop the benchmark text (question, gold SQL, prompt);
6. `COMMANDS.md`: the resolved commands of those rows, from queues/*.toml;
7. checks: grep for personal and lab material, printed at the end (exit 1 on a hit).

A new paper row needs `make numbers` (so results.md lists it) and, when its arm
name is new, one line in ARMS of overview_results.py. A changed upstream file
that the patch touches fails `git apply`; regenerate the patch from a fixed
staging copy (see the end of this docstring).

Regenerating the patch: export with `--no-patch --out <scratch>`, `git init` and
commit there, `git apply` the current patch (fix what no longer applies), edit, and
write `git diff > paper/notes/tools/release_code.patch` (tracked code files only;
the template files are copied over afterwards and stay out of the patch).

The release's own commits (`git init` once, then a commit per export) are made by
hand in the release folder after its tests pass (`uv sync --extra dev && uv run pytest -q`).
"""
from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import importlib
import io
import json
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CODE_REPO = ROOT / "fedicl-sql"
TOOLS = Path(__file__).resolve().parent
TEMPLATE = TOOLS / "release_template"
PATCH = TOOLS / "release_code.patch"
RESULTS_MD = ROOT / "paper" / "manuscript" / "generated" / "results.md"
DEFAULT_OUT = ROOT / "release" / "FedExec-SQL"

# ----------------------------------------------------------------------------- code

CODE_FILES = [
    ".python-version", "pyproject.toml", "uv.lock",
    "experiments/client_train/run.py", "experiments/eval_arms/run.py",
    "experiments/federated/run.py", "experiments/federated_pref/run.py",
    "fedls_sql/__init__.py", "fedls_sql/_ompfix.py",
    "fedls_sql/data/__init__.py", "fedls_sql/data/bird.py", "fedls_sql/data/federated.py",
    "fedls_sql/data/hardness.py", "fedls_sql/data/protocol.py", "fedls_sql/data/spider.py",
    "fedls_sql/eval/__init__.py", "fedls_sql/eval/_vendor/__init__.py",
    "fedls_sql/eval/_vendor/spider/LICENSE", "fedls_sql/eval/_vendor/spider/__init__.py",
    "fedls_sql/eval/_vendor/spider/evaluation.py", "fedls_sql/eval/_vendor/spider/exec_eval.py",
    "fedls_sql/eval/_vendor/spider/process_sql.py",
    "fedls_sql/eval/loop.py", "fedls_sql/eval/metrics.py", "fedls_sql/eval/sql_exec.py",
    "fedls_sql/eval/sql_pool.py", "fedls_sql/eval/sql_worker.py", "fedls_sql/eval/standard.py",
    "fedls_sql/eval/stats.py", "fedls_sql/eval/test_suite.py",
    "fedls_sql/federated/__init__.py", "fedls_sql/federated/aggregate.py",
    "fedls_sql/federated/participation.py", "fedls_sql/federated/pref_rounds.py",
    "fedls_sql/federated/round_loop.py", "fedls_sql/federated/stage_chain.py",
    "fedls_sql/models/__init__.py", "fedls_sql/models/student.py", "fedls_sql/models/tokenizer.py",
    "fedls_sql/models/vllm_student.py",
    "fedls_sql/preference/__init__.py", "fedls_sql/preference/pairs.py",
    "fedls_sql/preference/sampling.py",
    "fedls_sql/prompts/__init__.py", "fedls_sql/prompts/builder.py",
    "fedls_sql/runtime/__init__.py", "fedls_sql/runtime/checkpoint.py",
    "fedls_sql/runtime/eval_manifest.py", "fedls_sql/runtime/lanes.py",
    "fedls_sql/runtime/manifest.py", "fedls_sql/runtime/progress.py",
    "fedls_sql/runtime/resources.py", "fedls_sql/runtime/results.py", "fedls_sql/runtime/tmpdir.py",
    "fedls_sql/training/__init__.py", "fedls_sql/training/checkpointing.py",
    "fedls_sql/training/dataset.py", "fedls_sql/training/dpo.py",
    "fedls_sql/training/lora_trainer.py", "fedls_sql/training/losses.py",
    "fedls_sql/utils/__init__.py", "fedls_sql/utils/files.py", "fedls_sql/utils/logging.py",
    "fedls_sql/utils/seeding.py",
    "scripts/build_db_tiers.py", "scripts/build_federated.py", "scripts/build_processed.py",
    "scripts/build_processed_bird.py", "scripts/build_processed_spider_realistic.py",
    "scripts/build_processed_spider_syn.py", "scripts/build_processed_spider_test.py",
    "scripts/compare_predictions.py", "scripts/download_bird.py", "scripts/download_spider.py",
    "scripts/download_spider_realistic.py", "scripts/download_spider_syn.py",
    "scripts/error_breakdown.py", "scripts/eval_standard.py",
    "scripts/materialize_protocol_v2_dataset.py", "scripts/model_size.py",
    "scripts/reaggregate_round.py", "scripts/relabel_samples.py", "scripts/reuse_samples.py",
    "scripts/score_test_suite.py", "scripts/train_length_probe.py", "scripts/vllm_generate.py",
    "docs/extended_results/README.md", "docs/extended_results/extended_results.pdf",
]

# Tests of code that the release leaves out (every other file under tests/ is shipped).
TEST_EXCLUDED = [
    "tests/test_active_queue.py", "tests/test_audit_bird_baseline.py",
    "tests/test_audit_gold_execution.py", "tests/test_build_teacher_targets.py",
    "tests/test_cache_reuse_audit.py", "tests/test_curve.py", "tests/test_db_fuzz.py",
    "tests/test_db_fuzz_label_noise.py", "tests/test_exec_filter.py", "tests/test_figure_example.py",
    "tests/test_filter_teacher_targets_exmatch.py", "tests/test_gpu_worker_console.py",
    "tests/test_hint_probe.py", "tests/test_label_budget_probe.py", "tests/test_label_timeouts.py",
    "tests/test_log_times.py", "tests/test_logit_cache.py", "tests/test_losses_ntd.py",
    "tests/test_pair_composition.py", "tests/test_pass_at_k.py", "tests/test_prefix_probe.py",
    "tests/test_strict_labels.py", "tests/test_task_queue.py", "tests/test_test_suite_generated.py",
    "tests/test_vote.py", "tests/test_tokenizer_compat.py",
]

# Source files deliberately left out: lab instructions and notes, the GPU queue, the
# experiments the paper does not report (teacher and server stages, strict labels on
# database variants, generated test suites, hint and prefix probes, the execution
# filter, pass@k and voting, label-budget probes), audits and data handled below.
EXCLUDED = [
    "AGENTS.md", "CLAUDE.md", "README.md", "Makefile", ".gitignore", ".pre-commit-config.yaml",
    "artifacts/*", "audits/*", "processed_data/*", "queues/*", "docs/*",
    "experiments/*/results/*", "experiments/federated/README.md",
    "fedls_sql/eval/db_fuzz*.py", "fedls_sql/eval/exec_filter.py", "fedls_sql/eval/vote.py",
    "fedls_sql/models/teacher_local.py", "fedls_sql/models/tokenizer_compat.py",
    "fedls_sql/preference/hints.py", "fedls_sql/preference/strict_labels.py",
    "fedls_sql/runtime/curve.py", "fedls_sql/runtime/task_queue.py",
    "fedls_sql/training/kd_trainers.py", "fedls_sql/training/logit_cache.py",
    "scripts/audit_*.py", "scripts/build_processed_spider_dk.py", "scripts/build_processed_synsql.py",
    "scripts/build_teacher_*.py", "scripts/curve.py", "scripts/db_fuzz_*.py",
    "scripts/download_spider_dk.py", "scripts/exec_filter.py", "scripts/figure_example.py",
    "scripts/filter_teacher_targets_exmatch.py", "scripts/gpu_worker.py", "scripts/hint_probe.py",
    "scripts/label_budget_probe.py", "scripts/label_timeouts.py", "scripts/log_times.py",
    "scripts/lucky_sql.py", "scripts/pair_composition.py", "scripts/pass_at_k.py",
    "scripts/prefix_probe.py", "scripts/probe_spider_boundaries.py", "scripts/publish_results.py",
    "scripts/queue_when.py",
]

# ----------------------------------------------------------------------------- records

# The paper's rows: section 12 of results.md, one table per (set, model, seed).
SET_TITLES = {"BIRD dev": "bird", "Spider test": "spider", "Spider dev": "spiderdev",
              "Spider-Syn": "syn", "Spider-Realistic": "realistic"}
MODEL_TITLES = {"DeepSeek-Coder-1.3B": "dsc13", "Qwen2.5-Coder-0.5B": "qwen05"}
SET_NAMES = {"bird": "BIRD dev", "spider": "Spider test", "spiderdev": "Spider dev",
             "syn": "Spider-Syn", "realistic": "Spider-Realistic"}
MODEL_NAMES = {"qwen15": "Qwen2.5-Coder-1.5B-Instruct", "qwen05": "Qwen2.5-Coder-0.5B-Instruct",
               "dsc13": "DeepSeek-Coder-1.3B-Instruct"}
# Prediction columns kept: identifiers, the model's output and its scores. The question,
# the gold SQL and the full prompt are benchmark content, rebuilt from the evaluation CSV
# by row_id (the row index).
PREDICTION_COLUMNS = ["row_id", "arm", "db_id", "predicted", "ex", "em", "exec_error", "hardness",
                      "prompt_tokens", "output_tokens", "finish_reason"]
# Records the paper reads that no evaluation row points to: the timing of the Spider
# preference rounds taken from the run logs (their round records hold no timing) and the
# parameter count of the main model.
EXTRA_RECORDS = ["audits/protocol_v2/run_times/dpo_k2/round_1.json",
                 "audits/protocol_v2/run_times/dpo_k2/round_2.json",
                 "audits/protocol_v2/model_size/Qwen2.5-Coder-1.5B-Instruct.json"]
RECORDS_DIR = "paper_results"

# ----------------------------------------------------------------------------- checks

CHECKS = {
    "personal names and machine paths": r"phungthan|user01st|edric|/Users/|/home/[a-z]|[A-Za-z]:\\\\[A-Za-z]|fediclkd|@gmail|@[a-z0-9-]+\.(edu|ac)\b",
    "keys and tokens": r"hf_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|BEGIN (RSA|OPENSSH) PRIVATE",
    "lab notes and instructions": r"AGENTS\.md|CLAUDE\.md|LAB_LOG|PIPELINE_NEXT|RESEARCH_STATE|CLAIMS\.md|REBUTTAL|\(owner|the owner|owner, 20",
    "queue and lab tooling": r"gpu_worker|queue_when|publish_results|queues/|\.queue_state|scripts\.curve|task_queue",
    "unreported experiments": r"teacher|Teacher|\bKD\b|kd_|Hinton|fkl|logit_cache|strict_labels|strict-variants|db_fuzz|exec_filter|pass_at_k|hint_probe|prefix_probe|SynSQL|synsql|Spider-DK|SPIDER_DK|FedNTD|secure_sum",
    "earlier project": r"archive/|pre-reset|FedLS-SQL|fedicl_sql|fedicl-sql",
}
# Files where a match is part of the code's own vocabulary, not lab material: the WSL
# path conversion of the vLLM launcher (its docstring and test use a generic D:\ path).
CHECK_ALLOW = {
    "personal names and machine paths": [r"^fedls_sql/models/vllm_student\.py$", r"^tests/test_vllm_student\.py$"],
}
# The records are checked for personal material only: they are the run records as committed,
# and their configurations name every option of the code that ran, also those that were off.
RECORD_CHECKS = ("personal names and machine paths", "keys and tokens")
CHECK_SKIP_SUFFIXES = (".pdf", ".lock")


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, **kw)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def archive(sha: str, dest: Path) -> None:
    data = run(["git", "-C", str(CODE_REPO), "archive", sha], capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(dest, filter="data")


def classify(src: Path) -> tuple[list[str], list[str]]:
    """(files to ship, unclassified files) among the code paths of the source tree."""
    files = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())
    ship, unknown = [], []
    for rel in files:
        if rel in CODE_FILES:
            ship.append(rel)
        elif rel.startswith("tests/") and rel not in TEST_EXCLUDED:
            ship.append(rel)
        elif rel in TEST_EXCLUDED or any(fnmatch.fnmatch(rel, pat) for pat in EXCLUDED):
            continue
        else:
            unknown.append(rel)
    missing = [f for f in CODE_FILES if f not in files]
    if missing:
        raise SystemExit(f"CODE_FILES not in the commit: {missing}")
    return ship, unknown


def clear(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.name in (".git", ".venv"):
            continue
        shutil.rmtree(child) if child.is_dir() else child.unlink()


# ----------------------------------------------------------------------------- data manifest

def csv_identity(path: Path) -> dict:
    raw = path.read_bytes()
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        columns = next(reader)
        rows = list(reader)
    body = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows).encode("utf-8")
    return {"sha256": sha256_bytes(raw), "line_endings": "crlf" if b"\r\n" in raw[:4096] else "lf",
            "rows": len(rows), "columns": columns, "content_sha256": sha256_bytes(body)}


def data_manifest(src: Path, out: Path) -> list[str]:
    """Split metadata (no question text) and the identity of every processed CSV."""
    written, files = [], {}
    base = src / "processed_data"
    for csv_path in sorted(base.rglob("*.csv")):
        rel = csv_path.relative_to(src).as_posix()
        if "/teacher_targets/" in rel or "/SYNSQL/" in rel or "/SPIDER_DK/" in rel:
            continue
        if rel.endswith("/clients.csv"):
            continue
        files[rel] = csv_identity(csv_path)
    dest = out / "data_manifest"
    for meta in sorted(base.rglob("federated/*/*/meta.json")) + sorted(base.rglob("db_tiers.json")):
        rel = meta.relative_to(src)
        for name in (rel, rel.with_name("clients.csv")) if meta.name == "meta.json" else (rel,):
            target = dest / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src / name, target)
            written.append(target.relative_to(out).as_posix())
    (dest / "files.json").write_text(json.dumps(files, indent=2) + "\n", encoding="utf-8")
    written.append("data_manifest/files.json")
    return written


# ----------------------------------------------------------------------------- paper rows

def used_rows() -> dict[tuple, list[str]]:
    """(set, model, seed, line, round) -> where the paper uses it, from results.md section 12."""
    text = RESULTS_MD.read_text(encoding="utf-8")
    start = text.index("\n## 12.")
    end = text.index("\n## 13.", start)
    rows, combo = {}, None
    for line in text[start:end].splitlines():
        if line.startswith("### "):
            title = line[4:].strip()
            parts = [p.strip() for p in title.split(",")]
            ds = SET_TITLES[parts[0]]
            model, seed = "qwen15", 0
            for p in parts[1:]:
                if p.startswith("seed "):
                    seed = int(p.split()[1])
                else:
                    model = MODEL_TITLES[p]
            combo = (ds, model, seed)
        elif line.startswith("| `") and combo:
            cells = [c.strip() for c in line.strip("|").split("|")]
            key = (*combo, cells[0].strip("`"), int(cells[1]))
            rows[key] = [cells[-2], cells[-1]]  # result commit (or --), where it is used
    return rows


def load_overview():
    sys.path.insert(0, str(TOOLS))
    try:
        return importlib.import_module("overview_results")
    finally:
        sys.path.pop(0)


def norm(path: str) -> str:
    return path.replace("\\", "/").rstrip("/")


def eval_rows(src: Path, ov) -> dict[tuple, dict]:
    out = {}
    for metrics in sorted((src / "experiments/eval_arms/results").glob("*/metrics.json")):
        d = json.loads(metrics.read_text(encoding="utf-8"))
        ds = ov.DATASET_OF_SET.get(Path(d.get("eval_set", "")).as_posix())
        if ds is None:
            continue
        model = ov.MODEL_SHORT.get(d.get("model"), d.get("model"))
        for arm, a in d["arms"].items():
            stem = arm.removesuffix("_vllm_inproc")
            if stem in ov.SKIP or stem not in ov.ARMS:
                continue
            line, r = ov.ARMS[stem]
            key = (ds, model, int(d.get("seed", 0)), line, r)
            if key in out:
                raise SystemExit(f"two evaluations for {key}")
            out[key] = {"dir": metrics.parent, "arm": arm, "adapter": norm(a.get("adapter") or ""),
                        "eval_set": d["eval_set"], "ex": a["ex"]}
    return out


class Records:
    """The compact records of the paper's rows and their training lineage."""

    def __init__(self, src: Path):
        self.src = src
        self.files: set[str] = set()
        self.notes: list[str] = []
        self.fed = self._index("experiments/federated/results", ("m_g", "adapter"))
        self.ct = self._index("experiments/client_train/results", ("out_dir",))
        self.by_run = {p.name: p for p in (src / "experiments/federated/results").glob("*")}
        self.by_run.update({p.name: p for p in (src / "experiments/client_train/results").glob("*")})

    def _index(self, rel: str, keys: tuple[str, ...]) -> dict[str, list[Path]]:
        index: dict[str, list[Path]] = {}
        for metrics in sorted((self.src / rel).glob("*/metrics.json")):
            d = json.loads(metrics.read_text(encoding="utf-8"))
            for k in keys:
                if d.get(k):
                    index.setdefault(norm(d[k]), []).append(metrics.parent)
        return index

    def add(self, rel: str) -> None:
        if not (self.src / rel).is_file():
            raise SystemExit(f"record not in the commit: {rel}")
        self.files.add(rel)

    def add_dir(self, rel: Path) -> None:
        for p in sorted((self.src / rel).rglob("*")):
            if p.is_file():
                self.add(p.relative_to(self.src).as_posix())

    def federated_row(self, row: Path, seen: set) -> None:
        if row in seen:
            return
        seen.add(row)
        self.add_dir(row.relative_to(self.src))
        m = json.loads((row / "metrics.json").read_text(encoding="utf-8"))
        if m.get("experiment") == "federated" and int(m.get("round", 1)) > 1:
            # the earlier rounds of the same line
            out = norm(m["m_g"]).rsplit("/round_", 1)[0]
            for r in range(1, int(m["round"])):
                for prev in self.fed.get(f"{out}/round_{r}/fedavg_adapter", []):
                    self.federated_row(prev, seen)
        parent = (m.get("parent") or {}).get("result_dir")
        if parent:
            self.federated_row(self.src / norm(parent), seen)
        if m.get("experiment") == "client_train":
            init = (json.loads((row / "config.json").read_text(encoding="utf-8")) or {}).get("init_adapter")
            for prev in self.ct.get(norm(init), []) if init else []:
                self.federated_row(prev, seen)

    def pref_root(self, audit: str, arm: str, last_round: int, seen: set) -> None:
        key = (audit, arm, last_round)
        if key in seen:
            return
        seen.add(key)
        root = self.src / audit
        self.add(f"{audit}/setup.json")
        self.add(f"{audit}/{arm}/arm.json")
        for r in range(1, last_round + 1):
            if (root / arm / f"round_{r}").is_dir():
                self.add_dir(Path(audit) / arm / f"round_{r}")
        arm_def = json.loads((root / arm / "arm.json").read_text(encoding="utf-8"))
        cont = arm_def.get("continues")
        if cont:
            self.pref_root(norm(cont["audit"]), cont["arm"], int(cont["round"]), seen)
        setup = json.loads((root / "setup.json").read_text(encoding="utf-8"))
        run_id = (setup.get("parent") or {}).get("run_id")
        if run_id:
            self.federated_row(self.by_run[run_id], set())

    def training(self, adapter: str) -> None:
        if not adapter or adapter == "base":
            return
        m = re.match(r"artifacts/protocol_v2/([^/]+)/([a-z]+)/round_(\d+)/global_adapter$", adapter)
        if m:
            self.pref_root(f"audits/protocol_v2/{m.group(1)}", m.group(2), int(m.group(3)), set())
            return
        m = re.match(r"artifacts/protocol_v2/(reagg_[^/]+)/(r\d+)/([a-z]+)/global_adapter$", adapter)
        if m:
            self.add(f"audits/protocol_v2/{m.group(1)}/{m.group(2)}/{m.group(3)}.json")
            self.add(f"audits/protocol_v2/{m.group(1)}/{m.group(2)}/pairs.json")
            source = json.loads((self.src / f"audits/protocol_v2/{m.group(1)}/{m.group(2)}/{m.group(3)}.json")
                                .read_text(encoding="utf-8"))["source"]
            self.pref_root(norm(source["audit"]), source["arm"], int(source["round"]), set())
            return
        rows = self.fed.get(adapter, []) + self.ct.get(adapter, [])
        if len(rows) != 1:
            raise SystemExit(f"{len(rows)} training rows for adapter {adapter}")
        self.federated_row(rows[0], set())


def test_suite_records(src: Path, chosen: list[dict]) -> dict[tuple, str]:
    """For each chosen prediction file, the first official test-suite summary that scores it."""
    wanted = {(c["dir"].name, f"{c['arm']}.csv") for c in chosen}
    found = {}
    for summary in sorted((src / "audits/protocol_v2/test_suite").glob("*/summary.json")):
        d = json.loads(summary.read_text(encoding="utf-8"))
        if "suite" in d:  # a generated suite (not in the paper)
            continue
        for s in d["sources"].values():
            p = Path(norm(s["path"]))
            key = (p.parts[-3], p.name)
            if key in wanted and key not in found:
                found[key] = summary.parent.relative_to(src).as_posix()
    return found


ABS_PATH = [
    (re.compile(r"[A-Za-z]:(\\\\|\\|/)(?:[^\"\\/,\]]+(\\\\|\\|/))*?fedicl-sql(\\\\|\\|/)"), ""),
    (re.compile(r"/(?:home|Users|mnt/[a-z])/(?:[^\"/,\]]+/)*?fedicl-sql/"), ""),
]


def sanitize(text: str) -> str:
    for pattern, repl in ABS_PATH:
        text = pattern.sub(repl, text)
    return text


def strip_predictions(src_csv: Path, dest: Path) -> None:
    csv.field_size_limit(1 << 30)
    with open(src_csv, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        cols = [c for c in PREDICTION_COLUMNS if c in reader.fieldnames]
        rows = [{c: r[c] for c in cols} for r in reader]
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def write_records(src: Path, out: Path) -> tuple[list[dict], dict, list[str]]:
    ov = load_overview()
    used = used_rows()
    evals = eval_rows(src, ov)
    rec = Records(src)
    chosen, pending = [], []
    for key, (commit, where) in sorted(used.items()):
        e = evals.get(key)
        if e is None:
            pending.append(f"{SET_NAMES[key[0]]}, {key[1]}, seed {key[2]}: {key[3]} round {key[4]} ({commit})")
            continue
        chosen.append({"key": key, "where": where, **e})
        rec.training(e["adapter"])
    ts = test_suite_records(src, chosen)
    for rel in sorted(set(ts.values())):
        rec.add_dir(Path(rel))
    for rel in EXTRA_RECORDS:
        rec.add(rel)
    dest = out / RECORDS_DIR
    # evaluation rows: config, metrics and the stripped predictions of the used arm
    for c in chosen:
        rel = c["dir"].relative_to(src)
        for name in ("config.json", "metrics.json"):
            target = dest / rel / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(sanitize((c["dir"] / name).read_text(encoding="utf-8")), encoding="utf-8")
        strip_predictions(c["dir"] / "predictions" / f"{c['arm']}.csv",
                          dest / rel / "predictions" / f"{c['arm']}.csv")
    for relf in sorted(rec.files):
        target = dest / relf
        target.parent.mkdir(parents=True, exist_ok=True)
        data = (src / relf).read_bytes()
        try:
            target.write_text(sanitize(data.decode("utf-8")), encoding="utf-8", newline="")
        except UnicodeDecodeError:
            target.write_bytes(data)
    # the index of the rows
    with open(dest / "ROWS.csv", "w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["set", "model", "seed", "line", "round", "ex", "evaluation",
                    "predictions", "adapter", "test_suite"])
        for c in chosen:
            ds, model, seed, line, r = c["key"]
            rel = c["dir"].relative_to(src).as_posix()
            w.writerow([SET_NAMES[ds], MODEL_NAMES.get(model, model), seed, line, r,
                        f"{100 * c['ex']:.2f}", f"{RECORDS_DIR}/{rel}",
                        f"{RECORDS_DIR}/{rel}/predictions/{c['arm']}.csv", c["adapter"],
                        f"{RECORDS_DIR}/{ts[(c['dir'].name, c['arm'] + '.csv')]}"
                        if (c["dir"].name, c["arm"] + ".csv") in ts else ""])
    return chosen, {"pending": pending, "files": len(rec.files)}, sorted(rec.files)


# ----------------------------------------------------------------------------- commands

def queue_commands(src: Path) -> list[tuple[str, list[str]]]:
    """(source id, argv) of every task and every curve step of the committed queue files."""
    sys.path.insert(0, str(src))
    try:
        tq = importlib.import_module("fedls_sql.runtime.task_queue")
        cv = importlib.import_module("fedls_sql.runtime.curve")
        import os
        import tomllib
        out = []
        cwd = os.getcwd()
        os.chdir(src)  # curve records are read relative to the repository root
        files = [src / "queues" / n for n in ("active.toml", "parked.toml") if (src / "queues" / n).is_file()]
        datas = [tomllib.loads(p.read_text(encoding="utf-8")) for p in files]
        values: dict[str, str] = {}
        for data in datas:
            for var, raw in (data.get("vars") or {}).items():
                try:
                    values[var] = tq._expand(str(raw), values, f"var {var}")
                except ValueError:
                    pass
        for path, data in zip(files, datas):
            for entry in data.get("task") or []:
                try:
                    argv = shlex.split(tq._expand(entry["cmd"], values, entry["id"]))
                except ValueError:
                    continue
                out.append((entry["id"], argv))
            if not data.get("curve"):
                continue
            _, curves = cv.load_curves(path)
            for curve in curves.values():
                try:
                    start = cv.curve_start(curve, curves, log=lambda *_: None)
                except (SystemExit, Exception):  # noqa: BLE001  a curve whose start was never recorded
                    continue
                for k in range(1, curve.max_steps + 1):
                    local = cv.step_values(curve, k, values, start)
                    for kind, argv in cv.step_commands(curve, k, local):
                        out.append((f"{curve.name} step {k} {kind}", argv))
        return out
    finally:
        os.chdir(cwd)
        sys.path.pop(0)
        for mod in [m for m in sys.modules if m == "fedls_sql" or m.startswith("fedls_sql.")]:
            del sys.modules[mod]


def opt(argv: list[str], name: str) -> str | None:
    """The value of an option as argparse reads it: the last occurrence wins."""
    values = opts(argv, name)
    return values[-1] if values else None


def opts(argv: list[str], name: str) -> list[str]:
    return [argv[i + 1] for i, a in enumerate(argv[:-1]) if a == name]


def target(argv: list[str]) -> str:
    return argv[2] if len(argv) > 2 and argv[1] == "-m" else (argv[1] if len(argv) > 1 else "")


def artifacts_of(audit: str) -> str:
    return norm(audit).replace("audits/", "artifacts/", 1)


def produced(argv: list[str]) -> list[str]:
    """What a command writes: adapters, or the samples of a preference round (`<root>#samples<r>`)."""
    script, out, rnd, arm = target(argv), norm(opt(argv, "--out") or ""), opt(argv, "--round"), opt(argv, "--arm")
    sub = argv[2] if len(argv) > 2 else ""
    if script == "experiments/federated/run.py":
        if sub == "round":
            return [f"{out}/round_{rnd}/fedavg_adapter"]
        if sub == "run":
            return [f"{out}/round_{k}/fedavg_adapter" for k in range(1, int(opt(argv, "--rounds") or 4) + 1)]
        if sub == "stage":
            return [f"{out}/fedavg_adapter"]
    if script == "experiments/federated_pref/run.py":
        if sub == "round":
            return [f"{out}/{arm}/round_{rnd}/global_adapter", f"{out}#samples{rnd}"]
        if sub in ("read", "collect"):
            return [f"{out}#samples{rnd}"]
    if script == "experiments/client_train/run.py":
        return [out]
    if script == "scripts.reaggregate_round":
        dst = norm(opt(argv, "--dst-out") or "")
        return [f"{dst}/{w}/global_adapter" for w in opts(argv, "--weights")]
    if script in ("scripts.reuse_samples", "scripts.relabel_samples"):
        return [f"{artifacts_of(opt(argv, '--dst') or '')}#samples{rnd}"]
    return []


def needs(argv: list[str], adapter_of_stage: dict[str, str]) -> list[str]:
    """What a command reads that another command writes."""
    script, out, rnd, arm = target(argv), norm(opt(argv, "--out") or ""), opt(argv, "--round"), opt(argv, "--arm")
    sub = argv[2] if len(argv) > 2 else ""
    out_needs = [norm(v) for v in (opt(argv, "--init-adapter"), opt(argv, "--start-adapter"),
                                   opt(argv, "--adapter")) if v]
    label = opt(argv, "--parent-stage")
    if label and label in adapter_of_stage:
        out_needs.append(adapter_of_stage[label])
    if script == "experiments/federated_pref/run.py" and sub in ("round", "read", "collect") and rnd:
        r = int(rnd)
        cont, cround = opt(argv, "--continue-from"), opt(argv, "--continue-round")
        if cont and r == int(cround) + 1:
            out_needs.append(f"{norm(cont)}/{opt(argv, '--continue-arm') or arm}/round_{cround}/global_adapter")
        elif r > 1 and sub == "round":
            out_needs.append(f"{out}/{arm}/round_{r - 1}/global_adapter")
        out_needs.append(f"{out}#samples{r}")
    if script == "scripts.reaggregate_round":
        out_needs.append(f"{out}/{arm}/round_{rnd}/global_adapter")
    if script in ("scripts.reuse_samples", "scripts.relabel_samples"):
        out_needs.append(f"{artifacts_of(opt(argv, '--src') or '')}#samples{rnd}")
    return out_needs


# The evaluation sets of scripts.eval_standard by the CSV they read (fedls_sql.eval.standard).
EVAL_SET_NAMES = {
    "processed_data/protocol_v2/BIRD/original_train9428_dev1534/centralized/test.csv": "bird",
    "processed_data/protocol_v2/SPIDER/processed_train8659_dev1034/centralized/test.csv": "spider",
    "processed_data/SPIDER_TEST/test.csv": "spider_test",
    "processed_data/SPIDER_SYN/test.csv": "syn",
    "processed_data/SPIDER_REALISTIC/test.csv": "realistic",
}
DROPPED_SETS = {"dk"}  # evaluated by the same commands; not in the paper or this release


def sets_of(argv: list[str]) -> list[str]:
    if "--sets" not in argv:
        return ["spider"]
    i = argv.index("--sets") + 1
    out = []
    while i < len(argv) and not argv[i].startswith("--"):
        out.append(argv[i])
        i += 1
    return out


def drop_sets(argv: list[str]) -> list[str]:
    """`argv` without the evaluation sets that the release leaves out."""
    if "--sets" not in argv:
        return argv
    i = argv.index("--sets") + 1
    j = i
    while j < len(argv) and not argv[j].startswith("--"):
        j += 1
    kept = [s for s in argv[i:j] if s not in DROPPED_SETS]
    return argv[:i] + kept + argv[j:]


REPEATABLE = {"--weights", "--predictions", "--contrast", "--sets", "--clients", "--test-csv", "--arms"}


def canonical(argv: list[str]) -> list[str]:
    """`argv` with only the last occurrence of an option given twice (argparse keeps the last)."""
    keep, i, last = [], 0, {}
    for j, a in enumerate(argv):
        if a.startswith("--") and a not in REPEATABLE:
            last[a] = j
    while i < len(argv):
        a = argv[i]
        if a.startswith("--") and a in last and last[a] != i:
            i += 2 if i + 1 < len(argv) and not argv[i + 1].startswith("--") else 1
            continue
        keep.append(a)
        i += 1
    return keep


def commands_for(chosen: list[dict], commands: list[tuple[str, list[str]]], src: Path) -> dict:
    """Training and evaluation commands of each chosen row, parents first."""
    shipped = {f"scripts.{Path(f).stem}" for f in CODE_FILES if f.startswith("scripts/")}
    shipped |= {f for f in CODE_FILES if f.startswith(("experiments/", "scripts/"))}
    seen_argv, useful = set(), []
    for cid, argv in commands:
        if not argv or argv[0] != "python" or target(argv) not in shipped:
            continue
        argv = drop_sets(canonical(argv))
        key = shlex.join(argv)
        if key in seen_argv:
            continue
        seen_argv.add(key)
        useful.append(argv)
    adapter_of_stage = {}
    for argv in useful:
        label = opt(argv, "--stage")
        made = [p for p in produced(argv) if "#" not in p]
        if label and made:
            adapter_of_stage[label] = made[0]
    producers: dict[str, list[int]] = {}
    for i, argv in enumerate(useful):
        for p in produced(argv):
            producers.setdefault(p, []).append(i)
    conflicts = {p: ix for p, ix in producers.items() if len(ix) > 1 and "#" not in p}

    used_conflicts: dict[str, list[int]] = {}

    def visit(key: str, order: list[int], seen: set, by: int | None = None) -> None:
        if key in conflicts:
            used_conflicts[key] = conflicts[key]
        found = [i for i in producers.get(key, []) if i != by]
        if "#" in key:
            # samples copied or relabelled into the root, or drawn by a pair read; otherwise the
            # round that needs them draws them itself
            found = next(([i for i in found if target(useful[i]) in kind or useful[i][2] in kind]
                          for kind in (("scripts.reuse_samples", "scripts.relabel_samples"), ("read", "collect"))
                          if any(target(useful[i]) in kind or useful[i][2] in kind for i in found)), [])
        # an adapter or samples: the last definition in the queue files
        for i in found[-1:]:
            if i in seen:
                continue
            seen.add(i)
            for need in needs(useful[i], adapter_of_stage):
                visit(need, order, seen, by=i)
            order.append(i)

    out = {}
    for c in chosen:
        order: list[int] = []
        visit(c["adapter"], order, set())
        evals = [i for i, argv in enumerate(useful) if target(argv) == "scripts.eval_standard"
                 and opt(argv, "--arm") == c["arm"] and EVAL_SET_NAMES[c["eval_set"]] in sets_of(argv)]
        out[c["key"]] = (order, evals[-1:])
    return {"rows": out, "argv": dict(enumerate(useful)), "conflicts": used_conflicts}


def write_commands(chosen: list[dict], cmds: dict, out: Path) -> list[str]:
    """COMMANDS.md: per paper line, the training commands of its rounds and the evaluation
    of each round the paper reports, in the order they ran."""
    groups: dict[tuple, dict] = {}
    for c in chosen:
        ds, model, seed, line, r = c["key"]
        g = groups.setdefault((ds, model, seed, line), {"rounds": [], "train": [], "eval": []})
        g["rounds"].append(r)
        train, evals = cmds["rows"][c["key"]]
        g["train"] += [i for i in train if i not in g["train"]]
        g["eval"] += [i for i in evals if i not in g["eval"]]
    lines = ["# Commands of the paper's rows", "",
             "Generated from the run records of the experiments. Each section is one line of the",
             "paper (a method or baseline on one evaluation set, model and training seed) and lists",
             "the commands that trained it, each after the commands whose output it reads, then the",
             "evaluation of each round the paper reports. Every command runs from the repository root, resumes when it is run again,",
             "and writes adapters under `artifacts/` and result rows under `experiments/*/results/`",
             "and `audits/`. Commands shared by several lines (the warm-up rounds, a common start)",
             "appear in each of them; run them once. `paper_results/ROWS.csv` maps each row to its",
             "committed record.", ""]
    missing = []
    for key in sorted(groups, key=lambda k: (list(SET_NAMES).index(k[0]), k[1] != "qwen15", k[1], k[2], k[3])):
        ds, model, seed, line = key
        g = groups[key]
        rounds = ", ".join(str(r) for r in sorted(g["rounds"]))
        lines += [f"## {SET_NAMES[ds]}, {MODEL_NAMES.get(model, model)}, seed {seed}: `{line}` "
                  f"(rounds or epochs {rounds})", ""]
        if not g["train"] and line != "base":
            missing.append(f"{key}: no training command found")
        if not g["eval"]:
            missing.append(f"{key}: no evaluation command found")
        lines.append("```bash")
        for i in g["train"]:
            lines.append("uv run " + shlex.join(cmds["argv"][i]))
        for i in g["eval"]:
            lines.append("uv run " + shlex.join(cmds["argv"][i]))
        lines += ["```", ""]
    (out / "COMMANDS.md").write_text("\n".join(lines), encoding="utf-8")
    return missing


# ----------------------------------------------------------------------------- checks

def release_files(out: Path) -> list[Path]:
    """The files of the release (not the Git metadata or a local environment)."""
    return [p for p in out.rglob("*") if p.is_file() and not {".git", ".venv"} & set(p.relative_to(out).parts)]


def checks(out: Path) -> dict[str, list[str]]:
    hits = {}
    files = [p for p in release_files(out) if not p.name.endswith(CHECK_SKIP_SUFFIXES)]
    for name, pattern in CHECKS.items():
        rx = re.compile(pattern)
        allow = [re.compile(a) for a in CHECK_ALLOW.get(name, [])]
        found = []
        for p in files:
            rel = p.relative_to(out).as_posix()
            if any(a.search(rel) for a in allow):
                continue
            if rel.startswith(RECORDS_DIR + "/") and name not in RECORD_CHECKS:
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                if rx.search(line):
                    found.append(f"{rel}:{n}: {line.strip()[:120]}")
        hits[name] = found
    return hits


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sha", default=None, help="fedicl-sql commit (default: origin/main)")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--no-patch", action="store_true", help="skip release_code.patch (to regenerate it)")
    args = ap.parse_args()
    sha = args.sha or run(["git", "-C", str(CODE_REPO), "rev-parse", "origin/main"],
                          capture_output=True, text=True).stdout.strip()
    sha = run(["git", "-C", str(CODE_REPO), "rev-parse", sha], capture_output=True, text=True).stdout.strip()
    out = Path(args.out).resolve()
    with tempfile.TemporaryDirectory(prefix="fedexec-export-") as tmp:
        src = Path(tmp) / "src"
        src.mkdir()
        archive(sha, src)
        ship, unknown = classify(src)
        if unknown:
            raise SystemExit("files of the commit that are neither shipped nor excluded "
                             "(classify them in export_release.py):\n  " + "\n  ".join(unknown))
        code = Path(tmp) / "code"
        for rel in ship:
            (code / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src / rel, code / rel)
        if not args.no_patch:
            # applied outside any Git repository: inside one, git apply skips paths silently
            run(["git", "apply", "--whitespace=nowarn", str(PATCH)], cwd=code)
        clear(out)
        shutil.copytree(code, out, dirs_exist_ok=True)
        for p in sorted(TEMPLATE.rglob("*")):
            if p.is_file():
                target = out / p.relative_to(TEMPLATE)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, target)
        data_files = data_manifest(src, out)
        chosen, info, record_files = write_records(src, out)
        cmds = commands_for(chosen, queue_commands(src), src)
        missing = write_commands(chosen, cmds, out)
        for key, ix in sorted(cmds["conflicts"].items()):
            missing.append(f"{key} is written by {len(ix)} different commands; the last is listed:\n      "
                           + "\n      ".join(shlex.join(cmds["argv"][i])[:400] for i in ix))
        (out / RECORDS_DIR / "SOURCE.txt").write_text(
            f"Records of the experiments as committed at {sha}.\n", encoding="utf-8")
    hits = checks(out)
    size = sum(p.stat().st_size for p in release_files(out))
    count = len(release_files(out))
    print(f"source commit: {sha}")
    print(f"code files: {len(ship)}; data manifest files: {len(data_files)}; "
          f"paper rows: {len(chosen)}; lineage records: {info['files']}")
    print(f"release: {out} ({count} files, {size / 1e6:.1f} MB)")
    for p in info["pending"]:
        print(f"pending (not committed at this commit): {p}")
    for m in missing:
        print(f"commands: {m}")
    bad = False
    for name, found in hits.items():
        print(f"check {name}: {len(found)} hit(s)")
        for f in found[:20]:
            print(f"  {f}")
        bad |= bool(found)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
