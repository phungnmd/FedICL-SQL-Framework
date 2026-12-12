#!/usr/bin/env python3
"""Write the result numbers of the paper from the committed evaluations.

Every number comes from `load()` and `test()` of paper/notes/tools/overview_results.py,
the functions that fill the overview page, so a cell of the paper and the same cell of
the page are one value. A row enters by one line in ARMS of that script.

Writes, under paper/manuscript/generated/:
  numbers.tex   one macro per number the paper prints; none for a p
  numbers.md    the same macros with their values and result commits, and the exact McNemar
                test of every pair a table or the text compares (for reading)
  tab_*.tex     the tabular of each table of the paper and of the Supplementary Materials;
                captions are written with the
                section. No table but the table of tests (tab_tests) prints a p.
  missing.txt   the rows a table needs that are not committed
  results.md    the results the paper uses in one file, for reading (tools/results_book.py)

    python3 tools/paper_numbers.py            # write the files
    python3 tools/paper_numbers.py --check    # also compare every cell with overview.html
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANUSCRIPT = HERE.parent
ROOT = MANUSCRIPT.parents[1]
CODE = ROOT / "fedicl-sql"
GEN = MANUSCRIPT / "generated"
sys.path.insert(0, str(ROOT / "paper" / "notes" / "tools"))
import overview_results as ov  # noqa: E402
import results_book  # noqa: E402

MAIN = "qwen15"
MODEL_NAME = {"qwen15": "Qwen2.5-Coder-1.5B", "qwen05": "Qwen2.5-Coder-0.5B", "dsc13": "DeepSeek-Coder-1.3B"}
SET_NAME = {"bird": "BIRD dev", "spider": "Spider test", "spiderdev": "Spider dev", "syn": "Spider-Syn",
            "realistic": "Spider-Realistic", "dk": "Spider-DK"}
LEVELS = {"bird": (("simple", "s"), ("moderate", "mo"), ("challenging", "c"))}
SPIDER_LEVELS = (("easy", "e"), ("medium", "m"), ("hard", "h"), ("extra", "x"))
ALPHA = 0.05  # the level of the tests of the table of tests; a p that rounds onto it gets a third digit
# A cell whose row is not committed: prints a bold ?? and warns "No committed number", as an
# undefined macro does, so that `make` counts it and `make submit` stops on it (\pending, numbers.tex)
MISSING = "\\pending"
TABCOLSEP = "3.5pt"  # the text is 131 mm wide; the default padding overfills it

# Rows of the paper. A cell is (set, model, seed, line, round); the line names are those of
# ARMS in overview_results.py:
#   local1 .. local5   local SFT of each client, 3 epochs
#   fedavg_<s>, k2_<s> the other BIRD setups (s: iid, a05, a05k10, a05k20, a05k10part5)
#   fedprox            FedProx SFT on the clients of the main split, 4 rounds
#   centralk2          the method at one site: centralized SFT epoch 2, then two pooled preference (parked)
#                      rounds (rounds 3 and 4)
#   pooled             the two preference rounds of the method on the pooled data, from FedAvg SFT
#                      round 2 (rounds 3 and 4)
#   localk2<c>         client c alone: the two preference rounds from its local SFT epoch 2
# The line fedavgp is FedAvg SFT rounds 3 and 4 from FedAvg SFT round 2 at the settings of the
# preference rounds (learning rate, weight decay, warm-up, LoRA dropout): the control of Table 7.
# Tables are numbered as in the paper (OUTLINE.md, section 5): Table 2 tab_main, Table 3
# tab_models and tab_robust, Table 4 tab_federated, Table 5 tab_agreement_main, Table 6 tab_cost,
# Table 7 tab_ablation. tab_clients_main is no longer printed; the figure of EX by GPU minutes
# (fig_cost) is in the extended results.
ROUNDS = 4          # total rounds of the main rows
WARMUP = 2          # FedAvg SFT rounds before the preference rounds
EPOCHS = 3          # centralized and local SFT
LOCAL = [f"local{c}" for c in range(1, 6)]
LOCAL_K2 = [f"localk2{c}" for c in range(1, 6)]  # each BIRD client alone, from its local SFT

# Comparisons the text quotes in points and counts that no table prints: (set, model, line a, round a,
# line b, round b), read b against a. They get a difference and the counts of the questions that only
# one row answers; their exact McNemar p is kept in numbers.md with the others, and has no macro.
TEXT_DIFFS = [
    ("bird", MAIN, "fedavg", 2, "k2", 3),      # the first preference round against its start (A4)
    ("spider", MAIN, "fedavg", 2, "k2", 3),
    ("bird", MAIN, "fedavg", 2, "fedavg", 3),  # a third FedAvg SFT round against the same start (A4)
    ("spider", MAIN, "fedavg", 2, "fedavg", 3),
    ("bird", MAIN, "feddpo", 3, "feddpo", 4),  # the second round of FedDPO (A6)
    ("bird", MAIN, "fedavg", 2, "feddpo", 3),  # the round without the NLL term against its start (B3)
    ("bird", MAIN, "feddpo", ROUNDS, "fixed", ROUNDS),  # the NLL term on the pairs of the first round (B3)
    ("spider", MAIN, "feddpo", ROUNDS, "fixed", ROUNDS),
    ("bird", MAIN, "feddpo", ROUNDS, "nonll", ROUNDS),  # pairs and reference renewed, without the NLL term:
    ("spider", MAIN, "feddpo", ROUNDS, "nonll", ROUNDS),  # with the two rows above, the two-by-two of B10
    ("bird", MAIN, "fedavg", ROUNDS, "rft", ROUNDS),    # training on correct samples alone against FedAvg SFT (B4)
    ("bird", MAIN, "rft", ROUNDS, "k2", ROUNDS),        # the preference term on top of the NLL term alone (B4)
    ("bird", MAIN, "fedavg", 3, "fedavgp", 3),  # FedAvg SFT at the settings of the preference rounds against
    ("spider", MAIN, "fedavg", 3, "fedavgp", 3),  # FedAvg SFT at its own (the control, B9)
    ("bird", MAIN, "fedavg", ROUNDS, "fedavgp", ROUNDS),
    ("spider", MAIN, "fedavg", ROUNDS, "fedavgp", ROUNDS),
    ("spider", MAIN, "fedavg", ROUNDS, "k0", ROUNDS),   # the method with 0 and 3 warm-up rounds against
    ("spider", MAIN, "fedavg", ROUNDS, "k3", ROUNDS),   # FedAvg SFT on Spider test (B5, Section 5.3)
    ("bird", MAIN, "k0", 1, "k0gold", 1),  # gold SQL as the correct side for questions without a correct sample (B8)
    ("bird", MAIN, "fedavg", ROUNDS, "k0", ROUNDS),     # the method without warm-up rounds against FedAvg
                                                        # SFT on BIRD dev (B5, Section 5.3)
    ("bird", MAIN, "k0", ROUNDS, "k2", ROUNDS),         # with and without warm-up rounds on BIRD dev (B5)
    ("spider", MAIN, "k0", 3, "k2", 3),                 # with and without warm-up rounds after three rounds
                                                        # on Spider test (C4)
    ("bird", MAIN, "fedavg", ROUNDS + 1, "k2", ROUNDS),  # the method after four rounds against FedAvg
    ("spider", MAIN, "fedavg", ROUNDS + 1, "k2", ROUNDS),  # SFT after five (Fig. 3 and Table 6, 4.6.3.3;
                                                           # the order of tab_rounds)
]
# Curves of Fig. 3 and of the cost figure of the extended results: (line, rounds) per set; the method
# and FedDPO continue FedAvg SFT round WARMUP. The cost figure draws FedAvg SFT and the method only;
# Fig. 3 also FedDPO and, as a horizontal line, centralized SFT after EPOCHS epochs where its row is
# committed.
CURVES = {
    "bird": {"fedavg": [0, 1, 2, 3, 4, 5], "k2": [3, 4], "feddpo": [3, 4]},
    "spider": {"fedavg": [0, 1, 2, 3, 4, 5], "k2": [3, 4], "feddpo": [3, 4]},
}
CONTINUE = ("k2", "feddpo")  # the lines that start from FedAvg SFT after WARMUP rounds


# ---------------------------------------------------------------- formatting
def f2(v: float) -> str:
    return f"{v:.2f}"


def count(n: int) -> str:
    return f"{n:,}".replace(",", "{,}")


def signed(d: float) -> str:
    return f"+{d:.2f}" if d >= 0 else f"$-${-d:.2f}"


def p_shown(p: float) -> str:
    """The p as printed. One that rounds onto the level of the test gets a third digit, so that
    the printed value shows on which side of the level it lies."""
    s = ov.p_text(p)
    return f"{p:.3g}" if float(s) == ALPHA and p != ALPHA else s


def p_tex(p: float) -> str:
    """The p as the table of tests prints it: below 0.001 in scientific form."""
    s = p_shown(p)
    m = re.fullmatch(r"(\d(?:\.\d)?)e-(\d+)", s)
    return f"${m.group(1)}\\times10^{{-{m.group(2)}}}$" if m else s


def holm(ps: dict) -> dict:
    """Holm-adjusted p of every test of one family (key -> exact p): the rows of the table of tests."""
    order = sorted(ps, key=lambda k: ps[k])
    m, out, running = len(order), {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (m - i) * ps[k]))
        out[k] = running
    return out


# ---------------------------------------------------------------- data
class Data:
    def __init__(self) -> None:
        runs, self.rows_of, self.ts_of = ov.load()
        self.runs = {(x["ds"], x["model"], x["seed"], x["line"], x["r"]): x for x in runs}
        self.used_runs: dict = {}    # key -> tables
        self.used_tests: dict = {}   # (a, b) -> tables
        self.missing: dict = {}      # key -> tables
        self._tests: dict = {}

    def run(self, key: tuple, where: str) -> dict | None:
        x = self.runs.get(key)
        if x is None:
            self.missing.setdefault(key, []).append(where)
            return None
        self.used_runs.setdefault(key, []).append(where)
        return x

    def test(self, a: tuple, b: tuple, where: str) -> dict | None:
        """b against a (fixed: wrong under a and right under b), None when a row is missing. The
        exact McNemar p is kept for the record of numbers.md; only table_tests prints one."""
        if a not in self.runs or b not in self.runs:
            return None
        if (a, b) not in self._tests:
            t = ov.test(self.rows_of, self.ts_of, a, b)
            t["pexact"] = ov.mcnemar(t["fixed"], t["broke"])
            t["d"] = round(self.runs[b]["ex"] - self.runs[a]["ex"], 2)
            if "tsfixed" in t:
                t["tspexact"] = ov.mcnemar(t["tsfixed"], t["tsbroke"])
                t["dts"] = round(self.runs[b]["ts"] - self.runs[a]["ts"], 2)
            self._tests[(a, b)] = t
        self.used_tests.setdefault((a, b), []).append(where)
        return self._tests[(a, b)]


def key(ds: str, line: str, r: int, model: str = MAIN, seed: int = 0) -> tuple:
    return (ds, model, seed, line, r)


# ---------------------------------------------------------------- tables
def tabular(spec: str, lines: list[str], sep: str = TABCOLSEP, size: str = "", pos: str = "") -> str:
    """`pos` is the vertical position of the tabular on its line ("t" for two tables side by side)."""
    return ("\\setlength{\\tabcolsep}{" + sep + "}%\n" + (size + "\n" if size else "") + "\\begin{tabular}"
            + (f"[{pos}]" if pos else "") + "{" + spec + "}\n" + "\n".join(lines) + "\n\\end{tabular}%\n" if pos else
            "\\setlength{\\tabcolsep}{" + sep + "}%\n" + (size + "\n" if size else "") + "\\begin{tabular}{" + spec + "}\n"
            + "\n".join(lines) + "\n\\end{tabular}\n")


def row(cells: list[str]) -> str:
    return " & ".join(cells) + " \\\\"


def bold(s: str) -> str:
    return "\\textbf{" + s + "}"


def best_of(values: list) -> float | None:
    vals = [v for v in values if v is not None]
    return max(vals) if len(vals) > 1 else None


def ex_cells(d: Data, ds: str, rows: list[dict], where: str) -> list[list[str]]:
    """EX and level cells of the rows of one set, the best value of each column in bold
    (rows marked ref are read and not ranked)."""
    levels = LEVELS.get(ds, SPIDER_LEVELS)
    cols = ["ex"] + [k for _, k in levels]
    got = [None if r_.get("key") is None else d.run(r_["key"], where) for r_ in rows]
    best = {c: best_of([x[c] if x and not r_.get("ref") else None for x, r_ in zip(got, rows)]) for c in cols}
    out = []
    for x, r_ in zip(got, rows):
        if x is None:
            out.append([MISSING] * len(cols))
            continue
        out.append([bold(f2(x[c])) if not r_.get("ref") and best[c] is not None and abs(x[c] - best[c]) < 1e-9
                    else f2(x[c]) for c in cols])
    return out


def diff_cell(d: Data, a: tuple, b: tuple, where: str) -> str:
    """Difference of b over a in EX points, MISSING when a row waits."""
    t = d.test(a, b, where)
    return MISSING if t is None else signed(t["d"])


def local_cells(d: Data, ds: str, where: str) -> list[str] | None:
    """Local SFT: mean over the clients, with the lowest and highest client."""
    got = [d.run(key(ds, line, EPOCHS), where) for line in LOCAL]
    if any(x is None for x in got):
        return None
    levels = LEVELS.get(ds, SPIDER_LEVELS)
    ex = [x["ex"] for x in got]
    cells = [f"{sum(ex) / len(ex):.2f} ({min(ex):.2f}--{max(ex):.2f})"]
    cells += [f2(sum(x[k] for x in got) / len(got)) for _, k in levels]
    return cells


def table_main(d: Data) -> str:
    """Table 2: the main rows on BIRD dev and Spider test at ROUNDS rounds, each row but FedAvg SFT
    with its difference from FedAvg SFT of its block, and the execution errors among its
    predictions (the lowest count of the federated rows in bold; local SFT prints the mean over
    the clients). The rows marked ref (no training, local SFT, centralized SFT, the method at one
    site) are read and not ranked. No test: the tests of the headline comparisons are in
    table_tests."""
    lines = ["\\toprule"]
    for ds in ("bird", "spider"):
        where = f"Table 2, {SET_NAME[ds]}"
        levels = LEVELS.get(ds, SPIDER_LEVELS)
        pad = [""] * (4 - len(levels))
        fed = key(ds, "fedavg", ROUNDS)
        # local SFT and FedProx SFT on BIRD dev only, the main dataset; the method at one site from
        # the start is not run (owner, 2026-12-11: the lines are parked)
        rows = [
            {"name": "No training", "key": key(ds, "base", 0), "ref": True},
            {"name": "Local SFT", "local": True, "ref": True, "only": "bird"},
            {"name": "Centralized SFT", "key": key(ds, "central", EPOCHS), "ref": True},
            {"name": "FedAvg SFT", "key": fed, "base": True},
            {"name": "FedProx SFT", "key": key(ds, "fedprox", ROUNDS), "only": "bird"},
            {"name": "FedDPO", "key": key(ds, "feddpo", ROUNDS)},
            {"name": "\\method", "key": key(ds, "k2", ROUNDS)},
        ]
        rows = [r_ for r_ in rows if r_.get("only", ds) == ds]
        cells = ex_cells(d, ds, rows, where)
        lines.append(row([SET_NAME[ds], "EX"] + [name.capitalize() for name, _ in levels] + pad
                         + ["$\\Delta$", "Exec.\\ errors"]))
        lines.append("\\midrule")
        runs = [None if r_.get("key") is None else d.run(r_["key"], where) for r_ in rows]
        ranked = [x["err"] for x, r_ in zip(runs, rows) if x and not r_.get("ref")]
        fewest = min(ranked) if len(ranked) > 1 else None
        for r_, c, x in zip(rows, cells, runs):
            if r_.get("local"):
                lc = local_cells(d, ds, where)
                c = lc if lc else c
                # the mean over the clients, as printed, less FedAvg SFT: a difference of two printed
                # values, with no test (the clients are separate models)
                base = d.run(fed, where)
                tail = signed(round(float(lc[0].split()[0]) - base["ex"], 2)) if lc and base else MISSING
                local = [d.run(key(ds, line, EPOCHS), where) for line in LOCAL]
                errors = count(round(sum(y["err"] for y in local) / len(local))) if all(local) else MISSING
            elif r_.get("base"):
                tail = ""
            else:
                tail = diff_cell(d, r_.get("against", fed), r_["key"], where)
            if not r_.get("local"):
                errors = MISSING if x is None else count(x["err"])
                if x is not None and not r_.get("ref") and x["err"] == fewest:
                    errors = bold(errors)
            lines.append(row([r_["name"]] + c + pad + [tail, errors]))
        if ds == "bird":
            lines += seed_rows(d, where, [k for _, k in levels], pad)
        lines.append("\\midrule" if ds == "bird" else "\\bottomrule")
    return tabular("@{}lrrrrrrr@{}", lines)


def seed_rows(d: Data, where: str, level_keys: list[str], pad: list[str]) -> list[str]:
    """Two rows of the BIRD block of the main table: FedAvg SFT and the method as the mean over the
    training seeds SEEDS (EX with its sample standard deviation, the levels, the mean gain, the mean
    count of execution errors). Empty while a seed row waits (owner, 2026-12-09: the abstract gives
    the mean gain, so a table has to carry it)."""
    st = seed_stats(d, where)
    if st is None:
        return []
    out = ["\\addlinespace"]
    for name, line, mean, sd, tail in (("FedAvg SFT", "fedavg", st["a_mean"], st["a_sd"], ""),
                                       ("\\method", "k2", st["b_mean"], st["b_sd"], signed(st["d_mean"]))):
        runs = [d.run(key("bird", line, ROUNDS, seed=s_), where) for s_ in SEEDS]
        cells = [f"{f2(mean)} $\\pm$ {f2(sd)}"] + [f2(sum(x[k] for x in runs) / len(runs)) for k in level_keys]
        errors = count(round(sum(x["err"] for x in runs) / len(runs)))
        out.append(row([f"{name}, mean of {len(SEEDS)} seeds"] + cells + pad + [tail, errors]))
    return out


def table_models(d: Data) -> str:
    """Table 3, left: the three models on Spider test, FedAvg SFT against the method at ROUNDS rounds.
    The other models are not run on BIRD (owner, 2026-11-28), so the table has no BIRD block: its one
    row would repeat Table 2. The difference is the method less FedAvg SFT; no test (table_tests
    has those of the two other models)."""
    ds, where = "spider", "Table 3"
    # no column of the pretrained model: the two blocks of Table 3 stand side by side (2026-12-08)
    lines = ["\\toprule", row(["Model", "FedAvg SFT", "\\method", "$\\Delta$"]), "\\midrule"]
    for m in ("qwen15", "qwen05", "dsc13"):
        a, b = key(ds, "fedavg", ROUNDS, model=m), key(ds, "k2", ROUNDS, model=m)
        got = [d.run(a, where), d.run(b, where)]
        cells = [f2(x["ex"]) if x else MISSING for x in got]
        lines.append(row([MODEL_NAME[m]] + cells + [diff_cell(d, a, b, where)]))
    lines.append("\\bottomrule")
    return tabular("@{}lrrr@{}", lines, pos="t")


SETUPS = [
    # (set, split directory, partition label, FedAvg SFT line, method line)
    ("bird", "BIRD/original_train9428_dev1534/federated/alpha_0.1/k5", "$\\alpha=0.1$", "fedavg", "k2"),
    ("bird", "BIRD/original_train9428_dev1534/federated/alpha_0.5/k5", "$\\alpha=0.5$", "fedavg_a05", "k2_a05"),
    ("bird", "BIRD/original_train9428_dev1534/federated/iid/k5", "IID", "fedavg_iid", "k2_iid"),
    ("bird", "BIRD/original_train9428_dev1534/federated/alpha_0.5/k10", "$\\alpha=0.5$", "fedavg_a05k10", "k2_a05k10"),
    ("spider", "SPIDER/processed_train8659_dev1034/federated/alpha_0.1/k5", "$\\alpha=0.1$", "fedavg", "k2"),
]
# The rows of Table 4 (the BIRD train partitions on BIRD dev): (split of SETUPS, clients drawn in a round,
# None for all, FedAvg SFT line, method line). The 10-client partition also runs with 5 clients drawn
# in each round (owner, 2026-12-11).
FEDERATED_ROWS = [(split, None, la, lb) for ds, split, _, la, lb in SETUPS if ds == "bird"]
FEDERATED_ROWS.append(("BIRD/original_train9428_dev1534/federated/alpha_0.5/k10", 5,
                       "fedavg_a05k10part5", "k2_a05k10part5"))
TRAIN_NAME = {"bird": "BIRD", "spider": "Spider"}


def split_facts(split: str) -> dict:
    d = CODE / "processed_data" / "protocol_v2" / split
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    with open(d / "clients.csv", encoding="utf-8", newline="") as h:
        clients = list(csv.DictReader(h))
    q = [int(c["questions"]) for c in clients]
    dbs = [int(c["databases"]) for c in clients]
    hard = [100 * (int(c["hard"]) + int(c["extra"])) / int(c["questions"]) for c in clients]
    if len(clients) != meta["n_clients"] or sum(dbs) != len(meta["db_client"]):
        raise SystemExit(f"{split}: clients.csv and meta.json disagree")
    out = {"clients": len(clients), "questions": sum(q), "q_min": min(q), "q_max": max(q), "databases": sum(dbs),
           "db_min": min(dbs), "db_max": max(dbs), "hard_min": min(hard), "hard_max": max(hard), "seed": meta["seed"]}
    if meta["alpha"] is not None:  # the Dirichlet partitions: the concentration and the fewest databases of a client
        out["alpha"], out["min_dbs"] = f"{meta['alpha']:g}", meta["min_client_dbs"]
    return out


def table_setups() -> tuple[str, dict]:
    """Table 2: the five federated setups, read from the committed split files."""
    lines = ["\\toprule",
             row(["", "", "", "\\multicolumn{2}{c}{Questions}", "\\multicolumn{2}{c}{Databases}", "Hard or extra"]),
             "\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}",
             row(["Client data", "Partition", "Clients", "All", "Per client", "All", "Per client", "(\\%)"]),
             "\\midrule"]
    facts = {}
    for ds, split, label, _, _ in SETUPS:
        f = split_facts(split)
        tag = f"{ds}.{split.split('federated/')[1].replace('/', '.').replace('alpha_', 'a')}"
        for k_, v in f.items():
            facts[f"split.{tag}.{k_}"] = v
        lines.append(row([TRAIN_NAME[ds] + " train", label, str(f["clients"]), count(f["questions"]),
                          f"{count(f['q_min'])}--{count(f['q_max'])}", str(f["databases"]), f"{f['db_min']}--{f['db_max']}",
                          f"{f['hard_min']:.0f}--{f['hard_max']:.0f}"]))
    lines.append("\\bottomrule")
    return tabular("@{}llrrrrrr@{}", lines), facts


def table_federated(d: Data) -> str:
    """Table 4: FedAvg SFT against the method on the BIRD train partitions (FEDERATED_ROWS) at
    ROUNDS rounds, with the clients of the partition, the clients that train in a round and the
    difference of the method; then centralized SFT, which pools the clients of every partition, as
    one level across the two columns of results. No test."""
    ds, where = "bird", "Table 4"
    label_of = {split: label for _, split, label, _, _ in SETUPS}
    lines = ["\\toprule", row(["Partition", "Clients", "In a round", "FedAvg SFT", "\\method", "$\\Delta$"]),
             "\\midrule"]
    for split, per_round, la, lb in FEDERATED_ROWS:
        f = split_facts(split)
        a, b = key(ds, la, ROUNDS), key(ds, lb, ROUNDS)
        got = [d.run(a, where), d.run(b, where)]
        cells = [f2(x["ex"]) if x else MISSING for x in got]
        lines.append(row([label_of[split], str(f["clients"]), str(per_round or f["clients"])] + cells
                         + [diff_cell(d, a, b, where)]))
    central = d.run(key(ds, "central", EPOCHS), where)
    lines += ["\\midrule", row(["Centralized SFT", "", "", f"\\multicolumn{{2}}{{c}}{{{f2(central['ex']) if central else MISSING}}}", ""])]
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrr@{}", lines, pos="t")


def table_robust(d: Data) -> str:
    """Table 3, right: Spider dev and the perturbed sets, EX and test-suite accuracy under the official
    suite, at ROUNDS rounds, with the difference of the method from FedAvg SFT; no test (the
    difference from the method without warm-up rounds is computed for the macros of the text and
    not printed as a row, owner, 2026-12-09). BIRD dev is not in it (owner, 2026-12-01: the paper prints
    test-suite accuracy under the official suite only)."""
    # Spider-DK, the one set without an official test suite, is not in the table (owner, 2026-12-09);
    # its rows stay committed; their values are in paper/notes/REBUTTAL_NOTES.md
    cols = [("spiderdev", "ex"), ("spiderdev", "ts"), ("syn", "ex"), ("syn", "ts"),
            ("realistic", "ex"), ("realistic", "ts")]
    lines = ["\\toprule",
             row(["", "\\multicolumn{2}{c}{Spider dev}", "\\multicolumn{2}{c}{Spider-Syn}",
                  "\\multicolumn{2}{c}{Spider-Realistic}"]),
             "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}",
             row([""] + ["EX" if m == "ex" else "TS" for _, m in cols]),
             "\\midrule"]
    rows = [("FedAvg SFT", "fedavg", ROUNDS), ("\\method, no warm-up rounds", "k0", ROUNDS),
            ("\\method", "k2", ROUNDS)]
    for name, line, r in rows:
        cells = []
        for ds, m in cols:
            x = d.run(key(ds, line, r), f"Table 3, {SET_NAME[ds]}")
            cells.append(MISSING if x is None or x.get(m) is None else f2(x[m]))
            if x is not None and x.get(m) is None:
                d.missing.setdefault(key(ds, line, r), []).append(f"Table 3, {SET_NAME[ds]}, test-suite accuracy")
        lines.append(row([name] + cells))
    # the method against FedAvg SFT is printed; against itself without the warm-up rounds it is
    # only computed (the text gives the test-suite range)
    lines.append("\\midrule")
    for label, other, printed in (("against FedAvg SFT", "fedavg", True), ("against no warm-up rounds", "k0", False)):
        deltas = []
        for ds, m in cols:
            t = d.test(key(ds, other, ROUNDS), key(ds, "k2", ROUNDS), f"Table 3, {SET_NAME[ds]}")
            deltas.append(MISSING if t is None or (m == "ts" and "dts" not in t) else signed(t["d"] if m == "ex" else t["dts"]))
        if printed:
            lines.append(row(["$\\Delta$ " + label] + deltas))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrrr@{}", lines)


# The rows of Table 4 by block: (name, line, the sets the row is run on; None for both). A blank cell
# is a variant not run on that set; a run that waits prints MISSING. The FedAvg SFT row of a block
# is the method without its preference rounds; "FedAvg SFT, preference-round settings" (fedavgp) is
# FedAvg SFT continued from round WARMUP at the four settings of the preference rounds (owner,
# 2026-11-28). After ROUNDS - 1 rounds, the row without the NLL term is the first round of FedDPO.
ABLATION = [
    (f"{ROUNDS} rounds", ROUNDS, [
        ("\\method", "k2", None),
        ("FedAvg SFT", "fedavg", None),
        ("FedAvg SFT, preference-round settings", "fedavgp", None),
        ("FedDPO", "feddpo", None),
        ("Fixed pairs and reference", "fixed", None),
        # the method without the NLL term, pairs and reference renewed (FedDPO fixes them as well)
        ("No NLL term", "nonll", None),
        ("No preference term", "rft", None),
        # the two preference rounds on the union of the clients' data, without aggregation (B7);
        # on BIRD dev the row and its pair with the method wait for the evaluation of
        # fedpref_bird_pooled_sftr2_p2_dpo_ddl_r2 (ARMS of overview_results.py)
        ("Preference rounds at one site", "pooled", None),
        # the method from the pretrained model: every round a preference round, no warm-up round
        ("No warm-up rounds", "k0", None),
    ]),
    (f"{ROUNDS - 1} rounds", ROUNDS - 1, [
        ("\\method", "k2", None),
        ("FedAvg SFT", "fedavg", None),
        ("FedAvg SFT, preference-round settings", "fedavgp", None),
        ("No NLL term", "feddpo", None),
        ("No preference term", "rft", None),
    ]),
]


def against_method(d: Data, where: str, me: tuple, k_: tuple, m: str) -> list[str]:
    """The row less the method under metric m, as one cell. A FedAvg SFT row is read from the pair
    of Table 3 (the method against FedAvg SFT), so its difference changes sign."""
    a_, b_, sign = (k_, me, -1) if k_[3] == "fedavg" else (me, k_, 1)
    t = d.test(a_, b_, where)
    if t is None or (m == "ts" and "dts" not in t):
        return [MISSING]
    return [signed(sign * (t["d"] if m == "ex" else t["dts"]))]


def run_value(d: Data, k_: tuple, m: str, where: str, label: str) -> str:
    """The value of metric m of a row, MISSING when the row or its test-suite score waits."""
    x = d.run(k_, where)
    if x is not None and x.get(m) is None:
        d.missing.setdefault(k_, []).append(f"{label}, test-suite accuracy")
    return MISSING if x is None or x.get(m) is None else f2(x[m])


def table_ablation(d: Data, blocks: list | None = None) -> str:
    """Table 4: the parts of a preference round, EX with BIRD dev and Spider test side by side, and
    the difference of each row from the method at the same rounds; no test. The rows are those of
    ABLATION run on either benchmark, and a row not run on one is blank there."""
    sets = ("bird", "spider")
    lines = ["\\toprule",
             row([""] + [f"\\multicolumn{{2}}{{c}}{{{SET_NAME[ds]}}}" for ds in sets]),
             "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
             row([""] + ["EX", "$\\Delta$"] * len(sets)), "\\midrule"]
    # the model every row starts its preference rounds from: no difference
    cells = [f"FedAvg SFT, {WARMUP} rounds"]
    for ds in sets:
        where = f"Table 4, {SET_NAME[ds]}"
        cells += [run_value(d, key(ds, "fedavg", WARMUP), "ex", where, where), ""]
    lines.append(row(cells))
    for label, r, rows in (ABLATION[:1] if blocks is None else blocks):
        lines += ["\\addlinespace", row([f"\\multicolumn{{{1 + 2 * len(sets)}}}{{@{{}}l}}{{\\textit{{{label}}}}}"])]
        for name, line, only in rows:
            cells = [name]
            for ds in sets:
                if only and ds not in only:
                    cells += ["", ""]
                    continue
                where = f"Table 4, {SET_NAME[ds]}"
                me, k_ = key(ds, "k2", r), key(ds, line, r)
                cells += [run_value(d, k_, "ex", where, where)] + ([""] if line == "k2" else against_method(d, where, me, k_, "ex"))
            lines.append(row(cells))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrr@{}", lines)


# Rows of the Supplementary table of server weights: the client adapters of the first preference
# round averaged by the number of pairs (the method), by the number of local questions and equally.
WEIGHTS = [("Number of preference pairs (\\method)", "k2"), ("Number of local questions", "reaggq"),
           ("Equal weights", "reagge")]


# Table 7 by the three components of RQ4 (owner, 2026-12-11; outline 4.7). A block is (title, rows); a row
# is (name, line, round, the row its difference is read against as (line, round) or None, the sets it
# is run on or None for both). The line LOCAL_K2 is the mean over the clients that each run alone, with
# the lowest and the highest client. Every difference is against the method at the same round count,
# one convention for the whole table (owner, 2026-12-11, after the section-by-section read); centralized
# SFT against FedAvg SFT is in Table 2. The preference rounds of every row start from FedAvg SFT after
# WARMUP rounds (the first line of the table), except those of the method without warm-up rounds (from
# the pretrained model) and of the clients alone (each from its local SFT epoch 2).
ABLATION_MAIN = [
    ("Execution feedback and preference term", [
        ("\\method", "k2", ROUNDS, None, None),
        ("No preference term", "rft", ROUNDS, ("k2", ROUNDS), None),
        ("FedAvg SFT, preference-round settings", "fedavgp", ROUNDS, ("k2", ROUNDS), None),
    ]),
    ("Preference construction", [
        ("\\method", "k2", ROUNDS, None, None),
        ("FedDPO", "feddpo", ROUNDS, ("k2", ROUNDS), None),
        ("Fixed pairs and reference", "fixed", ROUNDS, ("k2", ROUNDS), None),
        ("No NLL term", "nonll", ROUNDS, ("k2", ROUNDS), None),
        ("No warm-up rounds", "k0", ROUNDS, ("k2", ROUNDS), None),
    ]),
    ("Federated aggregation", [
        ("\\method", "k2", ROUNDS, None, None),
        ("Preference rounds at one site", "pooled", ROUNDS, ("k2", ROUNDS), None),
        ("Preference rounds at each client alone", "localk2", ROUNDS, ("k2", ROUNDS), ("bird",)),
    ]),
    (f"Aggregation weights, {WARMUP + 1} rounds", [
        (name, line, WARMUP + 1, None if line == "k2" else ("k2", WARMUP + 1), None) for name, line in WEIGHTS
    ]),
]


def table_ablation_main(d: Data) -> str:
    """Table 7: the components of RQ4 on BIRD dev and Spider test (ABLATION_MAIN): EX, its difference
    from the row it is read against, and the execution errors; no test. A row not run on a set is
    blank there; a row that waits prints MISSING."""
    sets = ("bird", "spider")
    lines = ["\\toprule",
             row([""] + [f"\\multicolumn{{3}}{{c}}{{{SET_NAME[ds]}}}" for ds in sets]),
             "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}",
             row([""] + ["EX", "$\\Delta$", "Exec.\\ errors"] * len(sets)), "\\midrule"]
    cells = [f"FedAvg SFT, {WARMUP} rounds"]
    for ds in sets:
        where = f"Table 7, {SET_NAME[ds]}"
        x = d.run(key(ds, "fedavg", WARMUP), where)
        cells += [MISSING if x is None else f2(x["ex"]), "", MISSING if x is None else count(x["err"])]
    lines.append(row(cells))
    for title, rows in ABLATION_MAIN:
        lines += ["\\addlinespace", row([f"\\multicolumn{{{1 + 3 * len(sets)}}}{{@{{}}l}}{{\\textit{{{title}}}}}"])]
        for name, line, r, against, only in rows:
            cells = [name]
            for ds in sets:
                if only and ds not in only:
                    cells += ["", "", ""]
                    continue
                where = f"Table 7, {SET_NAME[ds]}"
                if line == "localk2":
                    got = [d.run(key(ds, x, r), where) for x in LOCAL_K2]
                    base = d.run(key(ds, *against), where)
                    if not all(got):
                        cells += [MISSING] * 3
                        continue
                    ex = [x["ex"] for x in got]
                    mean = round(sum(ex) / len(ex), 2)
                    # the mean over the clients, as printed, less the method: a difference of two printed
                    # values, with no test (the clients are separate models)
                    cells += [f"{mean:.2f} ({min(ex):.2f}--{max(ex):.2f})",
                              MISSING if base is None else signed(round(mean - base["ex"], 2)),
                              count(round(sum(x["err"] for x in got) / len(got)))]
                    continue
                x = d.run(key(ds, line, r), where)
                diff = "" if against is None else diff_cell(d, key(ds, *against), key(ds, line, r), where)
                cells += [MISSING if x is None else f2(x["ex"]), diff, MISSING if x is None else count(x["err"])]
            lines.append(row(cells))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrrr@{}", lines)


def table_rounds(d: Data) -> str:
    """Table S4 of the Supplementary Materials: EX after each round of FedAvg SFT and of the method
    (the values of Fig. 3), and the difference of each row from the method after ROUNDS rounds; no
    test. A round that is not run on a set is blank."""
    sets = ("bird", "spider")
    lines = ["\\toprule",
             row(["", "\\multicolumn{2}{c}{BIRD dev}", "\\multicolumn{2}{c}{Spider test}"]),
             "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
             row(["", "EX", "$\\Delta$", "EX", "$\\Delta$"]), "\\midrule"]
    last = max(max(CURVES[ds]["fedavg"]) for ds in sets)
    rows = [(f"FedAvg SFT, round {r}", "fedavg", r) for r in range(1, last + 1)]
    rows += [(f"\\method, round {r}", "k2", r) for r in range(WARMUP + 1, ROUNDS + 1)]
    for i, (name, line, r) in enumerate(rows):
        if line == "k2" and rows[i - 1][1] == "fedavg":
            lines.append("\\midrule")
        cells = [name]
        for ds in sets:
            if r not in CURVES[ds][line]:
                cells += ["", ""]
                continue
            where = f"Table S4, {SET_NAME[ds]}"
            me, k_ = key(ds, "k2", ROUNDS), key(ds, line, r)
            cells += [run_value(d, k_, "ex", where, where)]
            # the pair is the method after ROUNDS rounds against the earlier row; the cell is the row
            # less the method
            if k_ == me:
                cells += [""]
            else:
                t = d.test(k_, me, where)
                cells += [MISSING if t is None else signed(-t["d"])]
        lines.append(row(cells))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrr@{}", lines)


def table_weights(d: Data) -> str:
    """Supplementary Materials: EX after the first preference round under the three server weights,
    and the difference of each row from the method (the values behind weights.*.ex_max); no test."""
    sets = ("bird", "spider")
    r = WARMUP + 1
    lines = ["\\toprule",
             row(["Aggregation weight"] + [f"\\multicolumn{{2}}{{c}}{{{SET_NAME[ds]}}}" for ds in sets]),
             "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
             row([""] + ["EX", "$\\Delta$"] * len(sets)), "\\midrule"]
    for name, line in WEIGHTS:
        cells = [name]
        for ds in sets:
            where = f"Table of server weights (Supplementary), {SET_NAME[ds]}"
            me, k_ = key(ds, "k2", r), key(ds, line, r)
            cells += [run_value(d, k_, "ex", where, where)] + ([""] if line == "k2" else against_method(d, where, me, k_, "ex"))
        lines.append(row(cells))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrr@{}", lines)


# Rows of the Supplementary table of warm-up schedules: (label, line, round, sets). The schedules are
# read after ROUNDS rounds; the two pairing rules after one preference round from the pretrained
# model, on the same samples and labels (B5, B8).
SCHEDULES = [
    (f"After {ROUNDS} rounds", [
        ("$T_w = 0$", "k0", ROUNDS, ("bird", "spider")),
        (f"$T_w = {WARMUP}$ (\\method)", "k2", ROUNDS, ("bird", "spider")),
        (f"$T_w = {WARMUP + 1}$", "k3", ROUNDS, ("spider",)),
    ]),
    ("After one preference round, $T_w = 0$", [
        ("Preference pairs from samples alone", "k0", 1, ("bird",)),
        ("Gold SQL pairs added for questions without a correct sample", "k0gold", 1, ("bird",)),
    ]),
]


def table_schedules(d: Data) -> str:
    """Supplementary Materials: EX of the method by number of warm-up rounds after ROUNDS rounds, and
    of one preference round from the pretrained model with and without pairs of the gold SQL query;
    no test. A row is printed on the sets the text reads it on."""
    sets = ("bird", "spider")
    lines = ["\\toprule", row([""] + [SET_NAME[ds] for ds in sets]), "\\midrule"]
    for i, (label, rows) in enumerate(SCHEDULES):
        if i:
            lines.append("\\addlinespace")
        lines.append(row([f"\\multicolumn{{{1 + len(sets)}}}{{@{{}}l}}{{\\textit{{{label}}}}}"]))
        for name, line, r, only in rows:
            cells = [name]
            for ds in sets:
                where = f"Table of warm-up schedules (Supplementary), {SET_NAME[ds]}"
                cells += [run_value(d, key(ds, line, r), "ex", where, where) if ds in only else ""]
            lines.append(row(cells))
    lines.append("\\bottomrule")
    return tabular("@{}lrr@{}", lines)


# The headline comparisons of the table of tests, in the order of its rows (by set, then model, then
# the row compared with): (set, model, line, round of the row the method after ROUNDS rounds is
# compared with).
HEADLINE = [
    ("bird", MAIN, "fedavg", ROUNDS), ("bird", MAIN, "fedprox", ROUNDS), ("bird", MAIN, "feddpo", ROUNDS),
    ("bird", MAIN, "central", EPOCHS),
    ("spider", MAIN, "fedavg", ROUNDS), ("spider", MAIN, "feddpo", ROUNDS),
    ("spider", MAIN, "central", EPOCHS),
    ("spider", "qwen05", "fedavg", ROUNDS), ("spider", "dsc13", "fedavg", ROUNDS),
]
# The two main BIRD rows over two more training seeds (owner, 2026-12-01): the method against FedAvg
# SFT of the same seed, tested in the same family as the comparisons above.
SEEDS = (0, 1, 2)
HEADLINE_SEEDS = [("bird", MAIN, "fedavg", ROUNDS, s) for s in SEEDS[1:]]
# A pair is tested in one order, the one the other tables and the text use, so that it has one set of
# macros: FedDPO against the method (Table 4), the method against the other rows.
AGAINST_METHOD = ("feddpo",)
COMPARED_NAME = {"fedavg": "FedAvg SFT", "fedprox": "FedProx SFT", "feddpo": "FedDPO", "central": "Centralized SFT"}


def table_tests(d: Data) -> str:
    """The table of tests of the Supplementary Materials (tab:tests), the only table that prints a p:
    the exact McNemar test of each comparison of HEADLINE on one evaluation set. Its cells: the
    difference in EX points (the method less the baseline), the questions that only the method
    answers correctly and those that only the baseline answers correctly, and the p, Holm-adjusted
    over the committed rows of this table (the one family of the paper), without a mark. A row that
    waits prints MISSING. The set and the model are printed on the first row that has them."""
    lines = ["\\toprule",
             row(["", "", "", "", "\\multicolumn{2}{c}{Correct only with}", ""]),
             "\\cmidrule(lr){5-6}",
             row(["Evaluated on", "Model", "Compared with", "$\\Delta$", "\\method", "Baseline", "$p$"])]
    got = []
    order = []  # the seed rows right after FedAvg SFT of seed 0 on the same set and model
    for h in HEADLINE:
        order.append((*h, 0))
        order += [x for x in HEADLINE_SEEDS if x[:4] == h]
    for ds, model, line, r, seed in order:
        where = f"Table S5, {SET_NAME[ds]}"
        me, other = key(ds, "k2", ROUNDS, model=model, seed=seed), key(ds, line, r, model=model, seed=seed)
        d.run(other, where), d.run(me, where)
        if line in AGAINST_METHOD:
            t = d.test(me, other, where)
            cells = None if t is None else (-t["d"], t["broke"], t["fixed"])
        else:
            t = d.test(other, me, where)
            cells = None if t is None else (t["d"], t["fixed"], t["broke"])
        if t is not None:  # the difference is the share of the questions that only one row answers
            diff, ours, theirs = cells
            if abs(100 * (ours - theirs) / d.runs[me]["n"] - diff) > 0.01 + 1e-9:
                raise SystemExit(f"table of tests, {me} against {other}: the counts do not give the difference {diff}")
        got.append((ds, model, line, t, cells, seed))
    adj = holm({i: t["pexact"] for i, (_, _, _, t, _, _) in enumerate(got) if t is not None})
    shown = (None, None)
    for i, (ds, model, line, t, cells, seed) in enumerate(got):
        if shown[0] != ds:
            lines.append("\\midrule")
        name = [SET_NAME[ds] if shown[0] != ds else "", MODEL_NAME[model] if shown != (ds, model) else "",
                COMPARED_NAME[line] + ("" if seed == 0 else f", seed {seed}")]
        shown = (ds, model)
        if t is None:
            lines.append(row(name + [MISSING] * 4))
            continue
        t["holm"] = adj[i]
        diff, ours, theirs = cells
        lines.append(row(name + [signed(diff), count(ours), count(theirs), p_tex(adj[i])]))
    lines.append("\\bottomrule")
    return tabular("@{}lllrrrl@{}", lines)



def table_seeds(d: Data) -> str:
    """The two main BIRD rows over the training seeds (tab:seeds): EX of FedAvg SFT and of the method
    after ROUNDS rounds, the difference, and the questions that only one of them answers correctly,
    with the mean and the sample standard deviation over the seeds. No p: the tests are in tab_tests."""
    lines = ["\\toprule",
             row(["", "", "", "", "\\multicolumn{2}{c}{Correct only with}"]),
             "\\cmidrule(lr){5-6}",
             row(["Training seed", "FedAvg SFT", "\\method", "$\\Delta$", "\\method", "FedAvg SFT"]),
             "\\midrule"]
    st = seed_stats(d, "Table S (seeds)")
    if st is None:
        return tabular("@{}lrrrrr@{}", lines + [row([MISSING] * 6), "\\bottomrule"])
    for s_, (a, b, t) in zip(SEEDS, st["rows"]):
        lines.append(row([str(s_), f2(a), f2(b), signed(t["d"]), count(t["fixed"]), count(t["broke"])]))
    lines.append("\\midrule")
    lines.append(row(["Mean $\\pm$ s.d.", f"{st['a_mean']:.2f} $\\pm$ {st['a_sd']:.2f}",
                      f"{st['b_mean']:.2f} $\\pm$ {st['b_sd']:.2f}",
                      f"{signed(st['d_mean'])} $\\pm$ {st['d_sd']:.2f}", "", ""]))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrr@{}", lines)


def seed_stats(d: Data, where: str) -> dict | None:
    """EX of FedAvg SFT and the method on BIRD dev after ROUNDS rounds for each training seed, their
    tests, and the mean and sample standard deviation over the seeds; None while a row waits."""
    import statistics as st_
    rows = []
    for s_ in SEEDS:
        a, b = key("bird", "fedavg", ROUNDS, seed=s_), key("bird", "k2", ROUNDS, seed=s_)
        xa, xb = d.run(a, where), d.run(b, where)
        t = d.test(a, b, where)
        if xa is None or xb is None or t is None:
            return None
        rows.append((xa["ex"], xb["ex"], t))
    av, bv, dv = [r_[0] for r_ in rows], [r_[1] for r_ in rows], [r_[2]["d"] for r_ in rows]
    return {"rows": rows, "a_mean": st_.mean(av), "a_sd": st_.stdev(av), "b_mean": st_.mean(bv),
            "b_sd": st_.stdev(bv), "d_mean": st_.mean(dv), "d_sd": st_.stdev(dv), "d_min": min(dv), "d_max": max(dv)}


def seed_facts(d: Data) -> dict:
    """Macros of the training seeds (`seeds.*`): the number of seeds, the mean and standard deviation of
    each row and of the gain, the smallest and largest gain, and the largest Holm-adjusted p of the
    seed comparisons in tab_tests (run after table_tests)."""
    st = seed_stats(d, "text")
    if st is None:
        return {}
    src = "committed evaluations of seeds " + ", ".join(map(str, SEEDS)) + " (BIRD dev, round 4)"
    f = {"seeds.n": (len(SEEDS), src), "seeds.extra": (" and ".join(map(str, SEEDS[1:])), src),
         "seeds.fedavg.mean": (f2(st["a_mean"]), src), "seeds.fedavg.sd": (f2(st["a_sd"]), src),
         "seeds.k2.mean": (f2(st["b_mean"]), src), "seeds.k2.sd": (f2(st["b_sd"]), src),
         "seeds.gap.mean": (f2(st["d_mean"]), src), "seeds.gap.sd": (f2(st["d_sd"]), src),
         "seeds.gap.min": (f2(st["d_min"]), src), "seeds.gap.max": (f2(st["d_max"]), src)}
    holm_ps = [r_[2].get("holm") for r_ in st["rows"]]
    if all(p_ is not None for p_ in holm_ps):
        f["seeds.p_max"] = (p_tex(max(holm_ps)), "tab_tests, Holm-adjusted exact McNemar")
    return f


# ---------------------------------------------------------------- execution filter at inference
# FedAvg SFT and the method after ROUNDS rounds, seed 0, with a filter at inference
# (scripts of the code repository, experiments/exec_filter): a greedy prediction that fails when it
# is run on its own (an execution error or an output cut at the token limit) is replaced by the first
# of the samples of the question, in the order drawn, whose SQL runs; no gold SQL enters the choice.
# (set, line, round) -> the stem of its files under FILTER_DIR. A row that is not committed prints
# MISSING and enters missing.txt as the line "<line>+filter".
FILTER_DIR = "experiments/exec_filter/results"
FILTER_RUNS = {
    ("bird", "fedavg", ROUNDS): "fedavg_bird_ddl_a01_r4_execfilter_bird",
    ("bird", "k2", ROUNDS): "fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird",
    ("spider", "fedavg", ROUNDS): "fedavg_ddl_rows_a01_r4_execfilter_spider_test",
    ("spider", "k2", ROUNDS): "fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test",
}
FILTER_SET = {"bird": "bird", "spider": "spider_test"}  # `identity.set` of the filter records


def filter_key(ds: str, line: str, r: int) -> tuple:
    """The key under which a filter row that is not committed enters missing.txt."""
    return key(ds, f"{line}+filter", r)


def load_filter(d: Data) -> dict:
    """(set, line, round) -> the filter row: EX, execution errors (an execution error or an output
    cut at the token limit, as `err` of a greedy row) and incorrect results after the filter, the
    correctness of each question after it, the number of samples per question, their temperature and
    the commit of the record. Every row is checked against its greedy row: the record names the
    committed greedy predictions (by file and hash), its questions and their greedy correctness are
    those of that row, and the counts of the record equal those recounted from its predictions."""
    import hashlib
    out = {}
    for (ds, line, r), stem in FILTER_RUNS.items():
        base = CODE / FILTER_DIR
        record = base / f"{stem}.json"
        if not record.is_file():
            continue
        rec = json.loads(record.read_text(encoding="utf-8"))
        greedy = key(ds, line, r)
        idn = rec["identity"]
        if idn["set"] != FILTER_SET[ds] or ov.ARMS.get(rec["greedy_arm"].removesuffix("_vllm_inproc")) != (line, r):
            raise SystemExit(f"{stem}: the record is not the filter of {ds} {line} round {r}")
        if hashlib.sha256((CODE / rec["greedy_predictions"]).read_bytes()).hexdigest() != idn["greedy_predictions_sha256"]:
            raise SystemExit(f"{stem}: the greedy predictions differ from those the filter read")
        if greedy not in d.rows_of:
            raise SystemExit(f"{stem}: its greedy row {greedy} is not committed")
        g = d.rows_of[greedy]
        with open(base / f"{stem}_audit.csv", encoding="utf-8", newline="") as h:
            audit = {x["row_id"]: x for x in csv.DictReader(h)}
        with open(base / f"{stem}.csv", encoding="utf-8", newline="") as h:
            rows = {x["row_id"]: x for x in csv.DictReader(h)}
        if set(audit) != set(g) or set(rows) != set(g):
            raise SystemExit(f"{stem}: the questions differ from those of the greedy row")
        if any(int(audit[i]["ex_before"]) != int(g[i]["ex"]) or int(audit[i]["ex_after"]) != int(rows[i]["ex"])
               for i in g):
            raise SystemExit(f"{stem}: the audit disagrees with the greedy row or with the filtered predictions")
        kinds = [ov.failure(x) for x in rows.values()]
        n = len(rows)
        x = {"n": n, "ex": round(100 * sum(int(y["ex"]) for y in rows.values()) / n, 2),
             "err": sum(k_ in ("exec_error", "cut") for k_ in kinds), "wr": sum(k_ == "wrong_result" for k_ in kinds),
             "right": {i: int(y["ex"]) for i, y in rows.items()}, "k": idn["sampling"]["k"],
             "temperature": idn["sampling"]["temperature"], "sha": ov.commit_of(record), "file": f"{FILTER_DIR}/{stem}.json"}
        after, before = rec["result"]["after"], rec["result"]["before"]
        if (after["rows"], after["ex"], after["exec_error"], after["wrong_result"]) != (n, x["ex"], x["err"], x["wr"]):
            raise SystemExit(f"{stem}: the counts of the record differ from those of its predictions")
        if (before["ex"], before["exec_error"]) != (d.runs[greedy]["ex"], d.runs[greedy]["err"]):
            raise SystemExit(f"{stem}: the greedy counts of the record differ from the greedy row")
        out[(ds, line, r)] = x
    if len({(x["k"], x["temperature"]) for x in out.values()}) > 1:
        raise SystemExit("the filter rows differ in the number or the temperature of their samples")
    return out


def filter_test(filt: dict, ds: str) -> dict | None:
    """The method against FedAvg SFT, both with the filter, after ROUNDS rounds: the difference in EX
    points, the questions only the method answers correctly (`fixed`) and only FedAvg SFT (`broke`),
    and the exact McNemar p, not adjusted; None while a row waits."""
    a, b = filt.get((ds, "fedavg", ROUNDS)), filt.get((ds, "k2", ROUNDS))
    if a is None or b is None:
        return None
    fixed = sum(1 for i in a["right"] if not a["right"][i] and b["right"][i])
    broke = sum(1 for i in a["right"] if a["right"][i] and not b["right"][i])
    t = {"d": round(b["ex"] - a["ex"], 2), "fixed": fixed, "broke": broke, "pexact": ov.mcnemar(fixed, broke)}
    if abs(100 * (fixed - broke) / a["n"] - t["d"]) > 0.01 + 1e-9:
        raise SystemExit(f"{ds}, filter: the counts do not give the difference {t['d']}")
    return t


def table_filter(d: Data, filt: dict) -> str:
    """The execution filter at inference (tab:filter): FedAvg SFT and the method after ROUNDS rounds,
    one block per benchmark, EX and execution errors with greedy decoding (the rows of Table 3) and
    with the filter, and the difference of the method from FedAvg SFT in EX under each decoding; no
    test (the exact McNemar p of the filtered pair is a fact, `filter.<set>.p`)."""
    where = "Table of the execution filter"
    lines = ["\\toprule",
             row(["", "\\multicolumn{2}{c}{EX}", "\\multicolumn{2}{c}{Execution errors}"]),
             "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
             row(["", "Greedy", "Filtered", "Greedy", "Filtered"]), "\\midrule"]
    for i, ds in enumerate(("bird", "spider")):
        if i:
            lines.append("\\addlinespace")
        lines.append(row([f"\\multicolumn{{5}}{{@{{}}l}}{{\\textit{{{SET_NAME[ds]}}}}}"]))
        for name, line in (("FedAvg SFT", "fedavg"), ("\\method", "k2")):
            x = d.run(key(ds, line, ROUNDS), f"{where}, {SET_NAME[ds]}")
            f = filt.get((ds, line, ROUNDS))
            if f is None:
                d.missing.setdefault(filter_key(ds, line, ROUNDS), []).append(f"{where}, {SET_NAME[ds]}")
            lines.append(row([name, MISSING if x is None else f2(x["ex"]), MISSING if f is None else f2(f["ex"]),
                              MISSING if x is None else count(x["err"]), MISSING if f is None else count(f["err"])]))
        t = filter_test(filt, ds)
        lines.append(row(["$\\Delta$ against FedAvg SFT",
                          diff_cell(d, key(ds, "fedavg", ROUNDS), key(ds, "k2", ROUNDS), f"{where}, {SET_NAME[ds]}"),
                          MISSING if t is None else signed(t["d"]), "", ""]))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrr@{}", lines)


def filter_facts(filt: dict) -> dict:
    """Macros of the filter (`filter.*`): EX and execution errors of each filtered row, the number of
    samples per question and their temperature, and for the method against FedAvg SFT with the filter
    on both the difference (`gain` signed, `gap` its size), the questions only the method answers
    correctly (`nfix`) and only FedAvg SFT (`nbrk`), and the exact McNemar p, not adjusted (`p`)."""
    facts = {}
    for (ds, line, r), x in filt.items():
        src = f"{x['file']}, committed {x['sha']}"
        facts[f"filter.{ds}.{line}.ex"] = (f2(x["ex"]), src)
        facts[f"filter.{ds}.{line}.err"] = (x["err"], src)
    if filt:
        x = next(iter(filt.values()))
        facts["filter.samples"] = (x["k"], f"{FILTER_DIR}, identity.sampling.k")
        facts["filter.temperature"] = (f"{x['temperature']:g}", f"{FILTER_DIR}, identity.sampling.temperature")
    for ds in ("bird", "spider"):
        t = filter_test(filt, ds)
        if t is None:
            continue
        src = (f"{filt[(ds, 'fedavg', ROUNDS)]['file']} and {filt[(ds, 'k2', ROUNDS)]['file']}, "
               "filtered predictions paired by question")
        facts[f"filter.{ds}.gain"] = (signed(t["d"]), src)
        facts[f"filter.{ds}.gap"] = (f2(abs(t["d"])), src)
        facts[f"filter.{ds}.nfix"] = (t["fixed"], src)
        facts[f"filter.{ds}.nbrk"] = (t["broke"], src)
        facts[f"filter.{ds}.p"] = (p_tex(t["pexact"]), src + ", exact McNemar, not adjusted")
    return facts

# ---------------------------------------------------------------- cost (Table 6 and tab_cost_rounds)
FED_RUN = {"bird": "federated__fedavg__s0__7ecd649662f3__5e43d16b", "spider": "federated__fedavg__s0__2dd4b43f7431__74de6d4f"}
PREF_AUDIT = {"bird": "fedpref_bird_sftr2_p2_ddl_alpha01_s0", "spider": "fedpref_sftr2_ddlrows_alpha01_s0"}
PREF_TIMES = {"spider": "dpo_k2"}  # rounds timed from the queue logs (scripts/log_times.py)


def cost_facts() -> dict:
    """Seconds of a round on one RTX A5000, the five clients one after another, and the bytes
    a client sends: from the round records, or from the queue logs where a record has no timing."""
    out = {}
    for ds in ("bird", "spider"):
        sft = []
        for r in range(1, ROUNDS + 1):
            m = json.loads((CODE / "experiments/federated/results" / f"{FED_RUN[ds]}__r{r}" / "metrics.json").read_text())
            if m["resource_measurement"]["paper_timing_eligible"] and all(
                    (c["resource_measurement"].get("calls") or 1) == 1 for c in m["client_training"]):
                sft.append((r, sum(c["elapsed_seconds"] for c in m["client_training"])))
        if not sft:
            raise SystemExit(f"{ds}: no FedAvg SFT round with a clean timing")
        out[f"cost.{ds}.sft.train"] = sum(s for _, s in sft) / len(sft)
        out[f"cost.{ds}.sft.rounds"] = ", ".join(str(r) for r, _ in sft)
        for r in range(1, ROUNDS - WARMUP + 1):
            rec = json.loads((CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / "dpo" / f"round_{r}" / "round.json").read_text())
            if "communication_bytes" in rec:
                out[f"cost.{ds}.adapter_bytes"] = rec["communication_bytes"]["global_adapter"]
            t = rec.get("timing")
            if t:
                if not (t["sampling"]["complete"] and t["training"]["complete"]) or t["sampling"]["interrupted_calls"]:
                    raise SystemExit(f"{ds} preference round {r}: timing not complete")
                gen, lab = t["sampling"]["seconds"]["generate"], t["sampling"]["seconds"]["label"]
                train = t["training"]["reference_seconds"] + t["training"]["update_seconds"]
            else:
                log = json.loads((CODE / "audits/protocol_v2/run_times" / PREF_TIMES[ds] / f"round_{r}.json").read_text())
                if not log["finished"]:
                    raise SystemExit(f"{ds} preference round {r}: log not finished")
                steps = [s for inv in log["invocations"] for s in inv["steps"]]
                gen = sum(s["seconds"] for s in steps if s["step"] == "generate")
                lab = sum(s["seconds"] for s in steps if s["step"] == "label")
                train = sum(s["seconds"] for s in steps if s["step"] == "train")
                if sorted(s["client"] for s in steps if s["step"] == "train") != [1, 2, 3, 4, 5]:
                    raise SystemExit(f"{ds} preference round {r}: a client trained in more than one call")
            out[f"cost.{ds}.pref{r}.sample"], out[f"cost.{ds}.pref{r}.label"], out[f"cost.{ds}.pref{r}.train"] = gen, lab, train
            stats = [c["pair_stats"] for c in rec["clients"].values()]
            if out.setdefault(f"cost.{ds}.clients", len(stats)) != len(stats):
                raise SystemExit(f"{ds}: the preference rounds differ in their number of clients")
            out[f"cost.{ds}.pref{r}.pairs"] = sum(s["pairs"] for s in stats)
            out[f"cost.{ds}.pref{r}.questions"] = sum(s["questions"] for s in stats)
            # a question with correct and incorrect samples yields pairs unless its database holds no rows
            no_rows = sum(s.get("questions_empty_database_by_kind", {}).get("mixed", 0) for s in stats)
            out[f"cost.{ds}.pref{r}.paired"] = sum(s["questions_mixed"] for s in stats) - no_rows
            # the same holds for a question whose samples are all correct: on a database without rows
            # every sample that executes returns the empty result of the gold SQL query
            no_rows = sum(s.get("questions_empty_database_by_kind", {}).get("all_correct", 0) for s in stats)
            out[f"cost.{ds}.pref{r}.all_correct"] = sum(s["questions_all_correct"] for s in stats) - no_rows
    if "cost.spider.adapter_bytes" not in out:  # same model and LoRA shape: one adapter size
        out["cost.spider.adapter_bytes"] = out["cost.bird.adapter_bytes"]
    return out


NO_ROWS_AUDIT = "audits/protocol_v2/db_fuzz_probe/empty_vs_suite_gold/summary.json"
LABEL_PROBE = "audits/protocol_v2/label_budget_probe/fedpref_bird_sftr2_p2_ddl_alpha01_s0_r1_fa758a98597fb45c_b{b}"


def table_labels() -> str:
    """Table S7 of the Supplementary Materials: the samples of each preference round of the main
    rows by label (correct, incorrect result, execution error, no label), the samples without a
    label cut at the token limit, and the training questions by what their samples allow: pairs,
    only correct samples, no correct sample, a database without rows, a gold SQL query that fails
    or exceeds the time limit. The run stops when the parts do not add up."""
    spec = ("@{}l>{\\centering\\arraybackslash}p{4.6em}r*{2}{>{\\raggedleft\\arraybackslash}p{4.4em}}rr"
            "*{3}{>{\\raggedleft\\arraybackslash}p{3em}}r>{\\raggedleft\\arraybackslash}p{3em}@{}")
    lines = ["\\setlength{\\tabcolsep}{2pt}%", f"\\begin{{tabular}}{{{spec}}}", "\\toprule",
             row(["", "", "\\multicolumn{5}{c}{Samples}", "\\multicolumn{5}{c}{Questions}"]),
             "\\cmidrule(lr){3-7}\\cmidrule(lr){8-12}",
             row(["Benchmark", "Preference round", "Correct", "Incorrect result", "Execution error", "No label", "Truncated",
                  "Yield pairs", "Only correct", "No correct", "No rows", "Gold fails"]),
             "\\midrule"]
    for ds in ("bird", "spider"):
        for r in range(1, ROUNDS - WARMUP + 1):
            rec = json.loads((CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / "dpo" / f"round_{r}" / "round.json").read_text())
            st = [c["pair_stats"] for c in rec["clients"].values()]
            tot = lambda k: sum(x.get(k, 0) for x in st)  # noqa: E731
            nr = lambda k: sum(x.get("questions_empty_database_by_kind", {}).get(k, 0) for x in st)  # noqa: E731
            labeled = tot("samples_correct") + tot("samples_wrong_result") + tot("samples_exec_error") + tot("samples_empty")
            q = {"paired": tot("questions_mixed") - nr("mixed"), "all_correct": tot("questions_all_correct") - nr("all_correct"),
                 "no_correct": tot("questions_all_wrong") - nr("all_wrong"), "no_rows": tot("questions_empty_database"),
                 "gold": tot("questions_gold_error") - nr("gold_error")}
            if sum(q.values()) != tot("questions") or labeled > tot("samples"):
                raise SystemExit(f"{ds} preference round {r}: the labels or the kinds of question do not add up")
            lines.append(row([TRAIN_NAME[ds] if r == 1 else "", str(r),
                              count(tot("samples_correct")), count(tot("samples_wrong_result")),
                              count(tot("samples_exec_error") + tot("samples_empty")), count(tot("samples") - labeled),
                              count(tot("samples_truncated")), count(q["paired"]), count(q["all_correct"]),
                              count(q["no_correct"]), count(q["no_rows"]), count(q["gold"])]))
    return "\n".join(lines + ["\\bottomrule", "\\end{tabular}"]) + "\n"


def train_facts() -> dict:
    """Training questions for which no preference pair is constructed in any round, from the
    records of the preference rounds of the main rows: those on a database without rows and
    those whose gold SQL query fails to execute. A gold SQL query that exceeds the time limit
    is counted per round, since that count depends on the run."""
    facts, src = {}, "round record, pair_stats"
    for ds in ("bird", "spider"):
        per_round = []
        for r in range(1, ROUNDS - WARMUP + 1):
            rec = json.loads((CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / "dpo" / f"round_{r}" / "round.json").read_text())
            stats = [c["pair_stats"] for c in rec["clients"].values()]
            late = sum(s.get("questions_gold_timeout", 0) for s in stats)
            per_round.append((sum(s["questions_empty_database"] for s in stats),
                              sum(s["questions_gold_error"] for s in stats) - late, late))
            facts[f"train.{ds}.truncated.pref{r}"] = (sum(s["samples_truncated"] for s in stats), src)
            facts[f"train.{ds}.samples.pref{r}"] = (sum(s["samples"] for s in stats), src)
        if len({x[:2] for x in per_round}) != 1:
            raise SystemExit(f"{ds}: the questions without rows or with a failing gold SQL query differ between rounds: {per_round}")
        facts[f"train.{ds}.no_rows"] = (per_round[0][0], src)
        asked = sum(c["pair_stats"]["questions"] for c in rec["clients"].values())
        facts[f"train.{ds}.with_rows"] = (asked - per_round[0][0], src)
        facts[f"train.{ds}.gold_error"] = (per_round[0][1], src)
        for r, x in enumerate(per_round, 1):
            facts[f"train.{ds}.gold_timeout.pref{r}"] = (x[2], src)
    audit = json.loads((CODE / NO_ROWS_AUDIT).read_text())["per_database"]
    if sum(x["questions"] for x in audit.values()) != facts["train.spider.no_rows"][0]:
        raise SystemExit("Spider: the questions on databases without rows differ between the round records and " + NO_ROWS_AUDIT)
    facts["train.spider.no_rows.databases"] = (len(audit), NO_ROWS_AUDIT)
    return facts


SUITE_BIRD = "audits/protocol_v2/test_suite/qwen15b_bird_dev/summary.json"
SUITE_SPIDER = "audits/protocol_v2/test_suite/qwen15b_spider_test/summary.json"
SUITE_CALIBRATION = "audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json"


def suite_facts() -> dict:
    """The generated test suite of BIRD dev (CLAIMS.md, C4): its size, the questions with a
    variant that counts, and its agreement with the official suite of Spider dev at the same
    number of variants, over the committed predictions on Spider dev."""
    bird = json.loads((CODE / SUITE_BIRD).read_text())
    cal = json.loads((CODE / SUITE_CALIBRATION).read_text())
    n = bird["suite"]["n_variants"]
    if cal["chosen_n_by_rule"] != n:
        raise SystemExit(f"the suite of BIRD dev has {n} variants, the calibration on Spider dev chose {cal['chosen_n_by_rule']}")
    at_n, cover = cal["curve"][f"n{n}"], bird["coverage"]["overall"]
    spider = json.loads((CODE / SUITE_SPIDER).read_text())
    if spider["suite"]["n_variants"] != n or spider["suite"]["count_rule_text"] != bird["suite"]["count_rule_text"]:
        raise SystemExit("the suites of BIRD dev and Spider test differ in their variants or in the rule that counts a variant")
    cover_s = spider["coverage"]["overall"]
    return {
        "suite.spider.databases": (len(spider["suite"]["databases"]), SUITE_SPIDER),
        "suite.spider.counted": (cover_s["one_or_more"], SUITE_SPIDER),
        "suite.spider.none": (cover_s["none"], SUITE_SPIDER),
        "suite.variants": (n, SUITE_BIRD),
        "suite.bird.databases": (len(bird["suite"]["databases"]), SUITE_BIRD),
        "suite.bird.counted": (cover["one_or_more"], SUITE_BIRD),
        "suite.bird.none": (cover["none"], SUITE_BIRD),
        "suite.calib.candidates": (", ".join(str(c) for c in cal["candidates"][:-1]) + f" and {cal['candidates'][-1]}", SUITE_CALIBRATION),
        "suite.calib.files": (len(cal["sources"]), SUITE_CALIBRATION),
        "suite.calib.rows": (at_n["rows"], SUITE_CALIBRATION),
        "suite.calib.agreement": (f2(at_n["agreement"]), SUITE_CALIBRATION),
        "suite.calib.official_rejected": (at_n["lucky"], SUITE_CALIBRATION),
        "suite.calib.recall": (f2(at_n["recall"]), SUITE_CALIBRATION),
        "suite.calib.ours_only": (at_n["false_rejections"], SUITE_CALIBRATION),
        "suite.calib.official_accepted": (at_n["official_accepted"], SUITE_CALIBRATION),
        "suite.calib.ex_correct": (at_n["lucky"] + at_n["official_accepted"], SUITE_CALIBRATION),
        "suite.calib.agreement_ex_correct": (f2(at_n["agreement_ex_correct"]), SUITE_CALIBRATION),
    }


def pair_facts() -> dict:
    """The preference pairs of each preference round of the main rows by the kind of their
    incorrect sample: an execution error or an incorrect result. From the round records."""
    facts, src = {}, "round record, pair_stats"
    for ds in ("bird", "spider"):
        for r in range(1, ROUNDS - WARMUP + 1):
            rec = json.loads((CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / "dpo" / f"round_{r}" / "round.json").read_text())
            stats = [c["pair_stats"] for c in rec["clients"].values()]
            pairs = sum(s["pairs"] for s in stats)
            err = sum(s["pairs_rejected_exec_error"] for s in stats)
            wrong = sum(s["pairs_rejected_wrong_result"] for s in stats)
            if err + wrong != pairs:
                raise SystemExit(f"{ds} preference round {r}: the kinds of the incorrect samples do not add up to the pairs")
            facts[f"pairs.{ds}.pref{r}.neg_error"] = (err, src)
            facts[f"pairs.{ds}.pref{r}.neg_wrong"] = (wrong, src)
            facts[f"pairs.{ds}.pref{r}.neg_error_pct"] = (f"{100 * err / pairs:.0f}", src)
    return facts


# The samples of the labeling step at each client, on its own training questions (owner,
# 2026-11-28: the per-client result of Section 5.2 and Table S8). "start": dpo/round_1, drawn from
# the FedAvg SFT model after the warm-up rounds; "pref": dpo/round_2, drawn from the global model
# after one preference round; "rft": rft/round_2, drawn from the global model after one round
# without the preference term (committed on BIRD only; a missing record leaves its cells out).
CLIENT_STATS = {"start": ("dpo", 1), "pref": ("dpo", 2), "rft": ("rft", 2)}


def client_stats() -> dict:
    """The per-client pair statistics of CLIENT_STATS, keyed (set, when, client)."""
    out = {}
    for ds in ("bird", "spider"):
        for when, (arm, r) in CLIENT_STATS.items():
            folder = CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / arm / f"round_{r}"
            files = sorted(folder.glob("client_*_pairs_stats.json"))
            if not files:
                continue
            if [int(f.name.split("_")[1]) for f in files] != list(range(1, len(files) + 1)):
                raise SystemExit(f"{folder}: the clients are not numbered 1 to {len(files)}")
            for f in files:
                out[(ds, when, int(f.name.split("_")[1]))] = json.loads(f.read_text())
    return out


def share(s: dict, key_: str) -> str:
    """A share of the samples in percent, one decimal: correct (`samples_correct`) or execution
    errors (`samples_exec_error`, the samples that fail to execute or reach the time limit)."""
    return f"{100 * s[key_] / s['samples']:.1f}"


def client_facts(stats: dict) -> dict:
    """The ranges over clients of the change that one round brings to the share of correct samples
    and of execution errors, from the shares as Table S8 prints them. The sentence of Section 5.2
    says that the change has the same sign at every client, and on BIRD that it is larger with the
    preference term at every client: the run stops if the records say otherwise."""
    facts = {}
    for ds in ("bird", "spider"):
        clients = sorted(c for d_, w, c in stats if d_ == ds and w == "start")
        src = f"client pairs_stats of {PREF_AUDIT[ds]}, dpo/round_1, dpo/round_2, rft/round_2"
        change = {}
        for when in ("pref", "rft"):
            if not all((ds, when, c) in stats for c in clients):
                continue
            gain = [float(share(stats[(ds, when, c)], "samples_correct")) - float(share(stats[(ds, "start", c)], "samples_correct"))
                    for c in clients]
            fall = [float(share(stats[(ds, "start", c)], "samples_exec_error")) - float(share(stats[(ds, when, c)], "samples_exec_error"))
                    for c in clients]
            if min(gain) <= 0 or min(fall) <= 0:
                raise SystemExit(f"{ds} {when}: the share of correct samples does not rise, or that of execution errors does not fall, at every client")
            change[when] = (gain, fall)
            name = "" if when == "pref" else ".rft"
            for k_, v in (("correct_gain", gain), ("error_fall", fall)):
                facts[f"clients.{ds}{name}.{k_}_min"] = (f"{min(v):.1f}", src)
                facts[f"clients.{ds}{name}.{k_}_max"] = (f"{max(v):.1f}", src)
        if "rft" in change and not all(p > q for p, q in zip(change["pref"][0] + change["pref"][1], change["rft"][0] + change["rft"][1])):
            raise SystemExit(f"{ds}: a client gains less with the preference term than without it")
        facts[f"clients.{ds}.n"] = (len(clients), src)
        # What execution can label differs by client (owner, 2026-11-28): the training questions on
        # a database without rows, where every query that executes returns the empty result of the
        # gold SQL query, and those of them with correct and incorrect samples, which give no pair.
        # From the samples of the first preference round.
        src1 = f"client pairs_stats of {PREF_AUDIT[ds]}, dpo/round_1"
        none = 0
        for c in clients:
            s = stats[(ds, "start", c)]
            no_rows = s["questions_empty_database"]
            mixed_no_rows = s.get("questions_empty_database_by_kind", {}).get("mixed", 0)
            for k_, v in (("questions", s["questions"]), ("no_rows", no_rows), ("mixed", s["questions_mixed"]),
                          ("mixed_no_rows", mixed_no_rows), ("paired", s["questions_mixed"] - mixed_no_rows)):
                facts[f"clients.{ds}.{c}.{k_}"] = (count(v), src1)
            none += no_rows == 0
        facts[f"clients.{ds}.no_rows_none"] = (none, src1)
        if ds == "bird" and none != len(clients):
            raise SystemExit("BIRD: a client has training questions on a database without rows; Section 5.2 says none has")
    return facts


def table_clients(stats: dict) -> str:
    """Table S8 of the Supplementary Materials: at each client, its training questions, the
    questions that yield pairs and the pairs of each preference round, and the shares of correct
    samples and of execution errors among the samples of the labeling step, drawn from the model
    at the start of the preference rounds, after one preference round and, on BIRD, after one round
    without the preference term. A record that is not committed leaves its cell blank. No test."""
    lines = ["\\toprule",
             row(["", "", "\\multicolumn{2}{c}{Preference round 1}", "\\multicolumn{2}{c}{Preference round 2}",
                  "\\multicolumn{3}{c}{Correct (\\%)}", "\\multicolumn{3}{c}{Execution errors (\\%)}"]),
             "\\cmidrule(lr){3-4}\\cmidrule(lr){5-6}\\cmidrule(lr){7-9}\\cmidrule(lr){10-12}",
             row(["Client", "Questions", "Yield pairs", "Pairs", "Yield pairs", "Pairs",
                  "Start", "After", "No pref.", "Start", "After", "No pref."])]
    for ds in ("bird", "spider"):
        lines += ["\\midrule", f"\\multicolumn{{12}}{{@{{}}l}}{{{TRAIN_NAME[ds]} train}} \\\\"]
        clients = sorted(c for d_, w, c in stats if d_ == ds and w == "start")
        for c in clients:
            s1, s2 = stats[(ds, "start", c)], stats[(ds, "pref", c)]
            if s1["questions"] != s2["questions"]:
                raise SystemExit(f"{ds} client {c}: the training questions differ between the preference rounds")
            paired = [s["questions_mixed"] - s.get("questions_empty_database_by_kind", {}).get("mixed", 0) for s in (s1, s2)]
            rft = stats.get((ds, "rft", c))
            lines.append(row([str(c), count(s1["questions"]), count(paired[0]), count(s1["pairs"]),
                              count(paired[1]), count(s2["pairs"]),
                              share(s1, "samples_correct"), share(s2, "samples_correct"),
                              share(rft, "samples_correct") if rft else "",
                              share(s1, "samples_exec_error"), share(s2, "samples_exec_error"),
                              share(rft, "samples_exec_error") if rft else ""]))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrrrrrrrr@{}", lines)


def table_clients_main(stats: dict, d: Data) -> str:
    """tab_clients_main, no longer printed (the extended results print tab_clients): at each client
    of the main BIRD and Spider partitions, its training questions, the EX of its local SFT model
    after EPOCHS epochs (on BIRD dev for a BIRD client, on Spider test for a Spider client) and, for
    the sampling step of each preference round, the pairs and the shares of correct samples and of
    execution errors on its own training questions. The step of
    the first preference round (round WARMUP + 1) samples from FedAvg SFT after the warm-up rounds
    (dpo/round_1); that of the second (round WARMUP + 2) from the global model after the first
    preference round (dpo/round_2). The rounds are counted as in the paper, warm-up included. The
    run stops if a client's share of correct samples does not rise, or its share of execution
    errors does not fall, from the first step to the second. No test."""
    r1, r2 = WARMUP + 1, WARMUP + 2
    lines = ["\\toprule",
             row(["", "", "Local SFT", "\\multicolumn{2}{c}{Pairs}", "\\multicolumn{2}{c}{Correct (\\%)}",
                  "\\multicolumn{2}{c}{Execution errors (\\%)}"]),
             "\\cmidrule(lr){3-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}\\cmidrule(lr){8-9}",
             row(["Client", "Questions", "EX"] + [f"Round {r1}", f"Round {r2}"] * 3)]
    for ds in ("bird", "spider"):
        lines += ["\\midrule", f"\\multicolumn{{9}}{{@{{}}l}}{{{TRAIN_NAME[ds]} train}} \\\\"]
        clients = sorted(c for d_, w, c in stats if d_ == ds and w == "start")
        if len(clients) != len(LOCAL):
            raise SystemExit(f"{ds}: {len(clients)} clients against {len(LOCAL)} local SFT lines")
        for c in clients:
            local = d.runs.get(key(ds, f"local{c}", EPOCHS))  # none on Spider (owner, 2026-12-11)
            s1, s2 = stats[(ds, "start", c)], stats[(ds, "pref", c)]
            if s1["questions"] != s2["questions"]:
                raise SystemExit(f"{ds} client {c}: the training questions differ between the preference rounds")
            ok1, ok2 = share(s1, "samples_correct"), share(s2, "samples_correct")
            er1, er2 = share(s1, "samples_exec_error"), share(s2, "samples_exec_error")
            if not (float(ok2) > float(ok1) and float(er2) < float(er1)):
                raise SystemExit(f"{ds} client {c}: the share of correct samples does not rise, or that of "
                                 "execution errors does not fall, from the first preference round to the second")
            lines.append(row([str(c), count(s1["questions"]), f2(local["ex"]) if local else MISSING,
                              count(s1["pairs"]), count(s2["pairs"]), ok1, ok2, er1, er2]))
    lines.append("\\bottomrule")
    return tabular("@{}lrrrrrrrr@{}", lines)


# The records of the adapters of the first preference round averaged again (rows reaggq, reagge)
REAGG_AUDIT = {"bird": "reagg_bird_sftr2_p2_ddl_alpha01_s0", "spider": "reagg_sftr2_ddlrows_alpha01_s0"}


def weight_facts() -> dict:
    """How far the weights of the server average move in the rows that average the adapters of
    the first preference round again: the largest change of one client's weight, in percentage
    points, from the weights by pair counts to those by question counts and to equal weights."""
    facts = {}
    for ds, run in REAGG_AUDIT.items():
        folder = CODE / "audits/protocol_v2" / run / "r1"
        norm = {w: json.loads((folder / f"{w}.json").read_text())["normalised_weights"]
                for w in ("pairs", "questions", "equal")}
        for w in ("questions", "equal"):
            shift = max(abs(a - b) for a, b in zip(norm["pairs"], norm[w], strict=True))
            facts[f"weights.{ds}.{w}.max_shift"] = (f"{100 * shift:.1f}", f"records of {run}, normalised_weights")
    return facts


# The run of the method with 0, 2 and 3 warm-up rounds; a run without a committed record is left out
WARMUP_AUDIT = {
    "bird": {0: "fedpref_bird_base_p2_ddl_alpha01_ev3_s0", 2: PREF_AUDIT["bird"]},
    "spider": {0: "fedpref_base_p2_ddlrows_alpha01_s0", 2: PREF_AUDIT["spider"], 3: "fedpref_sft_ddlrows_alpha01_s0"},
}


def warmup_facts() -> dict:
    """Training questions none of whose samples is labeled correct at the first preference round,
    by the number of warm-up rounds before it: from the record of that round. Questions on a
    database without rows are left out, as in the counts of tab_labels, so that the questions that
    yield pairs, those with only correct samples, those without a correct sample, those on a
    database without rows and those whose gold SQL query fails add up to the training set."""
    facts = {}
    for ds, runs in WARMUP_AUDIT.items():
        for w, run in runs.items():
            path = CODE / "audits/protocol_v2" / run / "dpo" / "round_1" / "round.json"
            if not path.exists():
                continue
            stats = [c["pair_stats"] for c in json.loads(path.read_text())["clients"].values()]
            no_rows = sum(s.get("questions_empty_database_by_kind", {}).get("all_wrong", 0) for s in stats)
            src = f"round record of {run}, pair_stats"
            empty = {k: sum(s.get("questions_empty_database_by_kind", {}).get(k, 0) for s in stats)
                     for k in ("mixed", "all_correct", "gold_error")}
            n = {"no_correct": sum(s["questions_all_wrong"] for s in stats) - no_rows,
                 "paired": sum(s["questions_mixed"] for s in stats) - empty["mixed"],
                 "all_correct": sum(s["questions_all_correct"] for s in stats) - empty["all_correct"],
                 "no_label": sum(s["questions_gold_error"] for s in stats) - empty["gold_error"]}
            with_rows = sum(s["questions"] - s["questions_empty_database"] for s in stats)
            if sum(n.values()) != with_rows:
                raise SystemExit(f"{run}: the kinds of question {n} do not add up to the {with_rows} questions on databases with rows")
            for k, v in n.items():
                facts[f"warmup.{ds}.k{w}.{k}"] = (v, src)
            facts[f"warmup.{ds}.k{w}.truncated"] = (sum(s["samples_truncated"] for s in stats), src)
            facts[f"warmup.{ds}.k{w}.samples"] = (sum(s["samples"] for s in stats), src)
    return facts


PROMPT_ROW = {"bird": "202", "spider": "1847"}  # the evaluation questions whose prompt Appendix A prints


def prompt_files(d: Data) -> dict:
    """The prompt of one question of BIRD dev and of one of Spider test, as the committed predictions
    hold it (the user message), each cut in two: the first table of the schema, and the lines after
    the schema. Appendix A prints the two parts and marks the tables left out between them."""
    out = {}
    for ds, first_line in (("bird", "-- External Knowledge:"), ("spider", "-- Using valid SQLite")):
        text = d.rows_of[key(ds, "k2", ROUNDS)][PROMPT_ROW[ds]]["full_prompt"]
        schema, found, rest = text.partition(first_line)
        if not found or schema.count("CREATE TABLE") < 2 or "CREATE TABLE" in rest:
            raise SystemExit(f"{ds}: the prompt of row {PROMPT_ROW[ds]} does not have the expected layout")
        out[f"prompt_{ds}_schema.txt"] = schema[:schema.index("CREATE TABLE", 1)].rstrip("\n") + "\n"
        out[f"prompt_{ds}_rest.txt"] = found + rest.rstrip("\n") + "\n"
    return out


def minutes(s: float) -> str:
    return f"{s / 60:.0f}"


def minutes_of_steps(steps: list[float]) -> list[str]:
    """The steps of a round in whole minutes that add up to the rounded total of the round
    (largest remainders), so that a reader who adds the columns of tab_cost_rounds gets its total."""
    exact = [x / 60 for x in steps]
    whole = [int(x) for x in exact]
    left = round(sum(exact)) - sum(whole)
    for i in sorted(range(len(exact)), key=lambda i: exact[i] - whole[i], reverse=True)[:left]:
        whole[i] += 1
    return [str(x) for x in whole]


def cost_clients(c: dict, ds: str) -> int:
    """The clients of the main setup of `ds`, whose times the cost tables average."""
    return c[f"cost.{ds}.clients"]


def client_minutes(seconds: float, clients: int) -> float:
    """Mean minutes of one client, to one decimal: the seconds summed over the clients of a
    round (they ran one after another on one card), over the number of clients."""
    return round(seconds / 60 / clients, 1)


def cost_rows(c: dict, ds: str) -> dict:
    """The times of the cost tables for `ds`, in mean minutes of one client. A total is the sum
    of the cells printed beside it, so that a reader who adds them gets it."""
    k = cost_clients(c, ds)
    sft = client_minutes(c[f"cost.{ds}.sft.train"], k)
    rounds = []
    for r in range(1, ROUNDS - WARMUP + 1):
        s, la, tr = (client_minutes(c[f"cost.{ds}.pref{r}.{k_}"], k) for k_ in ("sample", "label", "train"))
        rounds.append({"sample": s, "train": tr, "gpu": round(s + tr, 1), "label": la})
    return {"sft": sft, "rounds": rounds,
            "fedavg_gpu": round(ROUNDS * sft, 1),
            "method_gpu": round(WARMUP * sft + sum(x["gpu"] for x in rounds), 1),
            "method_label": round(sum(x["label"] for x in rounds), 1)}


def table_cost(c: dict) -> str:
    """The cost by round (Supplementary Materials): what the clients train on in a round
    (questions; in a preference round the questions that yield pairs, and the pairs; all clients
    together) and its time by step, in mean minutes of one client (owner, 2026-12-08: a
    federation runs its clients in parallel, so the unit is a client, not the sum over the
    clients that ran one after another on one card). Sampling and training run on the GPU and
    have a total; the labels are SQL executed on the CPU and stand apart (owner, 2026-11-27).
    The label time is the elapsed time of that step, run on the threads of
    `\\setting{pref.label_threads}`, not CPU time."""
    if c["cost.bird.adapter_bytes"] != c["cost.spider.adapter_bytes"]:
        raise SystemExit("the adapters of the two setups differ in size; the text states one")
    lines = ["\\toprule",
             row(["", "", "\\multicolumn{2}{c}{Trained on}", "\\multicolumn{3}{c}{GPU minutes per client}",
                  "Labeling"]),
             "\\cmidrule(lr){3-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-8}",
             row(["Client data", "Round", "Questions", "Pairs", "Sampling", "Training", "Total", "Minutes per client"]),
             "\\midrule"]
    f1 = lambda v: f"{v:.1f}"  # noqa: E731
    for i, ds in enumerate(("bird", "spider")):
        t = cost_rows(c, ds)
        lines.append(row([TRAIN_NAME[ds] + " train", "FedAvg SFT round", count(c[f"cost.{ds}.pref1.questions"]), "",
                          "", f1(t["sft"]), f1(t["sft"]), ""]))
        for r, x in enumerate(t["rounds"], 1):
            lines.append(row(["", f"Preference round {r}", count(c[f"cost.{ds}.pref{r}.paired"]),
                              count(c[f"cost.{ds}.pref{r}.pairs"]), f1(x["sample"]), f1(x["train"]), f1(x["gpu"]),
                              f1(x["label"])]))
        lines += ["\\addlinespace",
                  row(["", f"{ROUNDS} rounds, FedAvg SFT", "", "", "", "", f1(t["fedavg_gpu"]), ""]),
                  row(["", f"{ROUNDS} rounds, \\method", "", "", "", "", f1(t["method_gpu"]), f1(t["method_label"])])]
        if i == 0:
            lines.append("\\midrule")
    lines.append("\\bottomrule")
    return tabular("@{}llrrrrrr@{}", lines, sep="2.5pt", size="\\small")


def gpu_extra_pct(t: dict) -> str:
    """What the method adds to the GPU minutes of FedAvg SFT over ROUNDS rounds, in percent of the
    per-client minutes Table 6 prints."""
    return f"{100 * (t['method_gpu'] / t['fedavg_gpu'] - 1):.0f}"


def peak_vram(c: dict) -> dict:
    """Peak reserved GPU memory in training, GiB, over every client and every round of a line (the
    PyTorch allocator of the training process; vLLM sampling runs in its own process and is not in
    it): FedAvg SFT over its rounds 1 to ROUNDS, the method over the warm-up rounds it shares with
    FedAvg SFT and its preference rounds. A FedAvg SFT record gives the peak over all calls of a
    client (`gpu_peak_reserved_mb_all_calls`, bytes / 1e6) or, in records without it, the peak of a
    client trained in one fresh call; a preference record gives `peak_reserved_gib` (bytes / 2^30),
    the peak over the calls of a client."""
    out = {}
    for ds in ("bird", "spider"):
        sft = {}
        for r in range(1, ROUNDS + 1):
            m = json.loads((CODE / "experiments/federated/results" / f"{FED_RUN[ds]}__r{r}" / "metrics.json").read_text())
            peaks = []
            for cl in m["client_training"]:
                rm = cl["resource_measurement"]
                if rm.get("gpu_peak_reserved_mb_all_calls") is not None:
                    peaks.append(rm["gpu_peak_reserved_mb_all_calls"])
                elif rm.get("run_state") == "fresh" and not cl.get("resumed_from"):
                    peaks.append(rm["gpu_peak_reserved_mb"])
                else:
                    raise SystemExit(f"{ds} FedAvg SFT round {r}: a client has no peak over all its calls")
            sft[r] = max(peaks) * 1e6 / 2**30
        pref = []
        for r in range(1, ROUNDS - WARMUP + 1):
            files = sorted((CODE / "audits/protocol_v2" / PREF_AUDIT[ds] / "dpo" / f"round_{r}").glob("client_*_train.json"))
            if len(files) != c[f"cost.{ds}.clients"]:
                raise SystemExit(f"{ds} preference round {r}: {len(files)} training records")
            pref += [json.loads(f.read_text())["peak_reserved_gib"] for f in files]
        out[ds] = {"fedavg": max(sft.values()), "k2": max([sft[r] for r in range(1, WARMUP + 1)] + pref)}
    return out


def peak_facts(peak: dict) -> dict:
    src = ("round records: gpu_peak_reserved_mb_all_calls of the FedAvg SFT rounds, peak_reserved_gib of "
           "client_*_train.json of the preference rounds")
    return {f"cost.{ds}.{line}.peak_gib": (f"{v:.1f}", src) for ds, x in peak.items() for line, v in x.items()}


# The figure of the extended results (fig:cost-budget): EX by the GPU minutes of one client summed over
# the rounds so far (mean minutes of one client, as Table 6), FedAvg SFT to this round and the method
# from FedAvg SFT after WARMUP rounds
COST_CURVE_ROUNDS = ROUNDS + 1


def cost_curve(d: Data, c: dict) -> dict:
    """(set) -> {"fedavg": [{"r", "gpu", "ex"}], "k2": [...]}: FedAvg SFT from round 0 to
    COST_CURVE_ROUNDS, each round at the mean minutes of a FedAvg SFT round, and the method from its
    warm-up start through its preference rounds, each at the sampling and training minutes of that
    round. The last points are the totals Table 6 prints; the run stops otherwise."""
    out = {}
    for ds in ("bird", "spider"):
        t = cost_rows(c, ds)
        where = f"Figure of EX by GPU minutes (extended results), {SET_NAME[ds]}"
        pts = []
        for r in range(0, COST_CURVE_ROUNDS + 1):
            x = d.run(key(ds, "base" if r == 0 else "fedavg", r), where)
            if x is None:
                raise SystemExit(f"Fig. 4: no row for {ds} FedAvg SFT round {r}")
            pts.append({"r": r, "gpu": round(r * t["sft"], 1), "ex": x["ex"]})
        method = [p for p in pts if p["r"] == WARMUP]
        gpu = method[0]["gpu"]
        for r, step in enumerate(t["rounds"], WARMUP + 1):
            x = d.run(key(ds, "k2", r), where)
            if x is None:
                raise SystemExit(f"Fig. 4: no row for {ds} method round {r}")
            gpu = round(gpu + step["gpu"], 1)
            method.append({"r": r, "gpu": gpu, "ex": x["ex"]})
        if pts[ROUNDS]["gpu"] != t["fedavg_gpu"] or method[-1]["gpu"] != t["method_gpu"]:
            raise SystemExit(f"Fig. 4, {ds}: the last points differ from the totals of Table 7")
        out[ds] = {"fedavg": pts, "k2": method}
    return out


def table_cost_totals(c: dict, peak: dict, d: Data) -> str:
    """Table 6: what a client uploads in a round, the LoRA adapter (FedAvg SFT and the method send the
    same one) against the full model, by parameters, size and share of the full model; then the GPU
    minutes of the whole training (sampling and training) for FedAvg SFT at ROUNDS and at ROUNDS + 1
    rounds and for the method at ROUNDS rounds, with what the method adds in percent at equal rounds,
    the minutes of the labeling step, which runs on the CPU and stands apart, in mean minutes of one
    client, the peak reserved GPU memory in training, and the EX of the global model after those
    rounds, so that the table carries the comparison at a near-equal GPU budget (the plot of EX
    against GPU minutes is in the extended results). The rows by round, with what the clients train
    on, are `table_cost` in the extended results (owner, 2026-12-08)."""
    if c["cost.bird.adapter_bytes"] != c["cost.spider.adapter_bytes"]:
        raise SystemExit("the adapters of the two setups differ in size; the table prints one")
    f = size_facts(c)
    where = "Table 6"

    def ex(ds: str, line: str, rounds: int) -> str:
        got = d.run(key(ds, line, rounds), where)
        return f2(got["ex"]) if got else MISSING

    lines = ["\\toprule",
             row(["\\multicolumn{3}{@{}l}{Upload of a client in a round}", "Parameters", "Size (MB)",
                  "Share (\\%)", ""]),
             "\\midrule",
             row(["\\multicolumn{3}{@{}l}{LoRA adapter}", f["cost.adapter_params"][0], f["cost.adapter_mb"][0],
                  f["cost.adapter_pct"][0], ""]),
             row(["\\multicolumn{3}{@{}l}{Full model}", f["cost.model_params"][0], f["cost.model_mb"][0], "", ""]),
             "\\midrule",
             row(["Client data", "Method", "Rounds", "GPU minutes", "Labeling minutes", "Peak VRAM (GiB)",
                  "EX (\\%)"]),
             "\\midrule"]
    for i, ds in enumerate(("bird", "spider")):
        t = cost_rows(c, ds)
        lines += [row([TRAIN_NAME[ds] + " train", "FedAvg SFT", str(ROUNDS), f"{t['fedavg_gpu']:.1f}", "",
                       f"{peak[ds]['fedavg']:.1f}", ex(ds, "fedavg", ROUNDS)]),
                  row(["", "FedAvg SFT", str(ROUNDS + 1), f"{(ROUNDS + 1) * t['sft']:.1f}", "", "",
                       ex(ds, "fedavg", ROUNDS + 1)]),
                  row(["", "\\method", str(ROUNDS), f"{t['method_gpu']:.1f} (+{gpu_extra_pct(t)}\\%)",
                       f"{t['method_label']:.1f}", f"{peak[ds]['k2']:.1f}", ex(ds, "k2", ROUNDS)])]
        if i == 0:
            lines.append("\\addlinespace")
    lines.append("\\bottomrule")
    return tabular("@{}lllrrrr@{}", lines)


# ---------------------------------------------------------------- macros
ACCESSORS = r"""%% Written by tools/paper_numbers.py from the committed evaluations. Do not edit.
\makeatletter
\newcommand{\pn@def}[2]{\expandafter\gdef\csname pn@\detokenize{#1}\endcsname{#2}}
\newcommand{\pn@get}[1]{\ifcsname pn@\detokenize{#1}\endcsname\csname pn@\detokenize{#1}\endcsname\else
  \textbf{??}\@latex@warning{No committed number for \detokenize{#1}}\fi}
%% a run: \ex[model]{set}{line}{round}; the model is the main model unless given
\newcommand{\ex}[4][qwen15]{\pn@get{ex/#1/#2/#3/#4}}
\newcommand{\lvl}[5][qwen15]{\pn@get{lvl/#1/#2/#3/#4/#5}}
\newcommand{\nerr}[4][qwen15]{\pn@get{err/#1/#2/#3/#4}}
\newcommand{\nwr}[4][qwen15]{\pn@get{wr/#1/#2/#3/#4}}
\newcommand{\ts}[4][qwen15]{\pn@get{ts/#1/#2/#3/#4}}
%% a comparison: \gain[model]{set}{line a}{round a}{line b}{round b}, b against a. No macro
%% prints a p: only the table of tests (tab_tests) prints one.
\newcommand{\gain}[6][qwen15]{\pn@get{gain/#1/#2/#3/#4/#5/#6}}
\newcommand{\gap}[6][qwen15]{\pn@get{gap/#1/#2/#3/#4/#5/#6}}
\newcommand{\nfix}[6][qwen15]{\pn@get{nfix/#1/#2/#3/#4/#5/#6}}
\newcommand{\nbrk}[6][qwen15]{\pn@get{nbrk/#1/#2/#3/#4/#5/#6}}
\newcommand{\tsgain}[6][qwen15]{\pn@get{tsgain/#1/#2/#3/#4/#5/#6}}
\newcommand{\tsgap}[6][qwen15]{\pn@get{tsgap/#1/#2/#3/#4/#5/#6}}
%% a count or a cost: \fact{name}
\newcommand{\fact}[1]{\pn@get{fact/#1}}
%% a table cell whose row is not committed (MISSING of tools/paper_numbers.py)
\newcommand{\pending}{\textbf{??}\@latex@warning{No committed number for a table cell}}
"""


def run_id(k: tuple) -> str:
    return k[1] if k[2] == 0 else f"{k[1]}:s{k[2]}"


def macros(d: Data, facts: dict) -> tuple[str, str]:
    tex, md = [ACCESSORS], ["# Numbers of the paper", "",
                            "Written by `tools/paper_numbers.py`. Each macro with its value and the result commit of its row.", ""]

    def put(name: str, value: str, call: str, shown: str, sha: str = "") -> None:
        tex.append(f"\\pn@def{{{name}}}{{{value}}}")
        md.append(f"| `{call}` | {shown} | {sha} |")

    md += ["## Rows", "", "| Macro | Value | Result |", "|---|---|---|"]
    for k in sorted(d.used_runs):
        ds, _, _, line, r = k
        x, rid = d.runs[k], run_id(k)
        opt = "" if rid == MAIN else f"[{rid}]"
        arg = f"{{{ds}}}{{{line}}}{{{r}}}"
        put(f"ex/{rid}/{ds}/{line}/{r}", f2(x["ex"]), f"\\ex{opt}{arg}", f2(x["ex"]), x["sha"])
        for name, kk in LEVELS.get(ds, SPIDER_LEVELS):
            if x.get(kk) is not None:
                put(f"lvl/{rid}/{ds}/{line}/{r}/{name}", f2(x[kk]), f"\\lvl{opt}{arg}{{{name}}}", f2(x[kk]), x["sha"])
        put(f"err/{rid}/{ds}/{line}/{r}", count(x["err"]), f"\\nerr{opt}{arg}", str(x["err"]), x["sha"])
        put(f"wr/{rid}/{ds}/{line}/{r}", count(x["wr"]), f"\\nwr{opt}{arg}", str(x["wr"]), x["sha"])
        if x.get("ts") is not None:
            put(f"ts/{rid}/{ds}/{line}/{r}", f2(x["ts"]), f"\\ts{opt}{arg}", f2(x["ts"]), x["sha"])
    def pair(a: tuple, b: tuple) -> tuple[str, str, str]:
        rid = run_id(a)
        opt = "" if rid == MAIN else f"[{rid}]"
        return (opt, f"{{{a[0]}}}{{{a[3]}}}{{{a[4]}}}{{{b[3]}}}{{{b[4]}}}", f"{rid}/{a[0]}/{a[3]}/{a[4]}/{b[3]}/{b[4]}")

    md += ["", "## Comparisons (b against a)", "",
           "A difference in points and the questions that only one row answers correctly (`\\nfix`: only b, "
           "`\\nbrk`: only a). The tests of the pairs are in the next section, with no macro.", "",
           "| Macro | Value | Used in |", "|---|---|---|"]
    for (a, b) in sorted(d.used_tests):
        t = d._tests[(a, b)]
        opt, arg, tail = pair(a, b)
        where = "; ".join(sorted(set(d.used_tests[(a, b)])))
        put(f"gain/{tail}", signed(t["d"]), f"\\gain{opt}{arg}", f"{t['d']:+.2f}", where)
        put(f"gap/{tail}", f2(abs(t["d"])), f"\\gap{opt}{arg}", f2(abs(t["d"])), where)
        put(f"nfix/{tail}", count(t["fixed"]), f"\\nfix{opt}{arg}", str(t["fixed"]), where)
        put(f"nbrk/{tail}", count(t["broke"]), f"\\nbrk{opt}{arg}", str(t["broke"]), where)
        if "dts" in t:
            put(f"tsgain/{tail}", signed(t["dts"]), f"\\tsgain{opt}{arg}", f"{t['dts']:+.2f}", where)
            put(f"tsgap/{tail}", f2(abs(t["dts"])), f"\\tsgap{opt}{arg}", f2(abs(t["dts"])), where)
    # The exact McNemar test of every pair: a record for the notes, ready if a reviewer asks for a test.
    # No macro and no table prints these, except the Holm-adjusted p of the table of tests.
    family = sum(1 for t in d._tests.values() if "holm" in t)
    md += ["", "## Exact McNemar tests (b against a)", "",
           "Two-sided binomial test on the questions that only one row answers correctly, under EX and, where both "
           f"rows have test-suite scores, under TS. Holm: one family, the {family} committed rows of the table of "
           "tests (tab_tests), the only table that prints a p.", "",
           "| Pair | Only b | Only a | p | TS only b | TS only a | TS p | Holm p (tab_tests) |",
           "|---|---|---|---|---|---|---|---|"]
    for (a, b) in sorted(d.used_tests):
        t = d._tests[(a, b)]
        opt, arg, _ = pair(a, b)
        ts = [str(t["tsfixed"]), str(t["tsbroke"]), p_shown(t["tspexact"])] if "tspexact" in t else ["", "", ""]
        md.append(f"| `{opt}{arg}` | {t['fixed']} | {t['broke']} | {p_shown(t['pexact'])} | " + " | ".join(ts)
                  + f" | {p_shown(t['holm']) if 'holm' in t else ''} |")
    md += ["", "## Counts and costs", "", "| Macro | Value | Source |", "|---|---|---|"]
    for name in sorted(facts):
        v, src = facts[name]
        shown = count(v) if isinstance(v, int) else v
        put(f"fact/{name}", shown, f"\\fact{{{name}}}", str(v) if isinstance(v, int) else v, src)
    tex.append("\\makeatother")
    return "\n".join(tex) + "\n", "\n".join(md) + "\n"


def size_facts(cost: dict) -> dict:
    """The adapter a client uploads beside the full model (E1, Table 6): parameters, size and share."""
    facts = {}
    # the full model beside the adapter (E1): its parameters and its size in bfloat16, counted on the server
    size = json.loads((CODE / "audits/protocol_v2/model_size/Qwen2.5-Coder-1.5B-Instruct.json").read_text())
    src = "audits/protocol_v2/model_size (scripts/model_size.py)"
    facts["cost.model_mb"] = (f"{size['mb']:,.1f}".replace(",", "{,}"), src)
    facts["cost.model_params"] = (f"{size['parameters'] / 1e9:.2f} billion", src)
    facts["cost.model_dtype"] = ({"bfloat16": "bfloat16"}[size["dtype"]], src)
    # The adapter file stores its weights in 32-bit floats: its size is 4 bytes per LoRA parameter
    # (rank 16 on the seven projections of the 28 layers of Qwen2.5-Coder-1.5B) plus the file header.
    hidden, kv, inter, layers, rank = 1536, 256, 8960, 28, 16
    shapes = [(hidden, hidden), (hidden, kv), (hidden, kv), (hidden, hidden),
              (hidden, inter), (hidden, inter), (inter, hidden)]
    lora_params = layers * sum(rank * (a + b) for a, b in shapes)
    header = cost["cost.bird.adapter_bytes"] - 4 * lora_params
    if not 0 <= header < 200_000:
        raise SystemExit(f"adapter: {cost['cost.bird.adapter_bytes']} bytes is not 4 bytes per LoRA parameter "
                         f"({lora_params}) plus a header")
    facts["cost.adapter_dtype"] = ("32-bit floating point", f"round record, communication_bytes = 4 x {lora_params} LoRA parameters + {header} bytes of header")
    facts["cost.adapter_params"] = (f"{lora_params / 1e6:.1f} million", "LoRA shape of the round records")
    adapter_mb = cost["cost.bird.adapter_bytes"] / 1e6
    facts["cost.adapter_mb"] = (f"{adapter_mb:.1f}", "round record, communication_bytes")
    facts["cost.adapter_pct"] = (f"{100 * float(f'{adapter_mb:.1f}') / size['mb']:.1f}",
                                 src + "; round record, communication_bytes")
    return facts


def all_facts(d: Data, splits: dict, cost: dict) -> dict:
    facts = {}
    for ds, name in SET_NAME.items():
        n = {x["n"] for k, x in d.runs.items() if k[0] == ds}
        if len(n) != 1:
            raise SystemExit(f"{ds}: evaluations of different sizes {n}")
        facts[f"questions.{ds}"] = (n.pop(), f"rows of the {name} evaluations")
    facts["test.alpha"] = (f"{ALPHA:g}", "tools/paper_numbers.py, ALPHA: the level of the tests of the table of tests")
    for ds in ("bird", "spider"):  # local SFT: mean, lowest and highest client, once the five rows are in
        got = [d.runs.get(key(ds, line, EPOCHS)) for line in LOCAL]
        if all(got):
            ex = [x["ex"] for x in got]
            for name, v in (("mean", sum(ex) / len(ex)), ("min", min(ex)), ("max", max(ex))):
                facts[f"local.{ds}.{name}"] = (f2(v), f"the local SFT rows of {SET_NAME[ds]}")
        # each client alone, the two preference rounds from its local SFT (Table 7), once the five rows are in
        got = [d.runs.get(key(ds, line, ROUNDS)) for line in LOCAL_K2]
        if all(got):
            ex = [x["ex"] for x in got]
            for name, v in (("mean", sum(ex) / len(ex)), ("min", min(ex)), ("max", max(ex))):
                facts[f"localk2.{ds}.{name}"] = (f2(v), f"the rows of each client alone on {SET_NAME[ds]}")
    for k_, v in splits.items():
        if k_.endswith((".hard_min", ".hard_max")):
            v = f"{v:.0f}"
        facts[k_] = (v, "split files (clients.csv, meta.json)")
    # A preference round against a FedAvg SFT round in GPU minutes: sampling and training. The label
    # step is SQL executed on the CPU and is printed apart (owner, 2026-11-27); no fact adds the two.
    for ds in ("bird", "spider"):
        for r in range(1, ROUNDS - WARMUP + 1):
            gpu = sum(cost[f"cost.{ds}.pref{r}.{step}"] for step in ("sample", "train"))
            facts[f"cost.{ds}.pref{r}.gpu_min"] = (minutes(gpu), "round records and queue logs")
            facts[f"cost.{ds}.pref{r}.gpu_ratio"] = (f"{gpu / cost[f'cost.{ds}.sft.train']:.1f}", "round records and queue logs")
            # the questions that yield pairs as a share of the questions asked (on Spider these include
            # the questions on databases without rows, which yield none)
            share = 100 * cost[f"cost.{ds}.pref{r}.paired"] / cost[f"cost.{ds}.pref{r}.questions"]
            facts[f"cost.{ds}.pref{r}.paired_pct"] = (f"{share:.1f}", "round record, pair_stats")
    # GPU minutes over all rounds of a line: sums of the whole minutes tab_cost_rounds prints, so that a
    # reader who adds its cells gets the same figure. A FedAvg SFT round counts with its mean.
    for ds, sft_rounds in (("bird", (ROUNDS, ROUNDS + 1)), ("spider", (ROUNDS, ROUNDS + 1))):
        sft = int(minutes(cost[f"cost.{ds}.sft.train"]))
        pref = sum(int(facts[f"cost.{ds}.pref{r}.gpu_min"][0]) for r in range(1, ROUNDS - WARMUP + 1))
        facts[f"cost.{ds}.k2.gpu_total"] = (WARMUP * sft + pref, "sum of the GPU minutes of tab_cost_rounds")
        for n in sft_rounds:
            facts[f"cost.{ds}.fedavg{n}.gpu_total"] = (n * sft, "sum of the GPU minutes of tab_cost_rounds")
        # what the method adds to the GPU time of FedAvg SFT over the same rounds, in percent
        extra = 100 * ((WARMUP * sft + pref) / (ROUNDS * sft) - 1)
        facts[f"cost.{ds}.k2.gpu_extra_pct"] = (f"{extra:.0f}", "the GPU totals of tab_cost_rounds")
        # the same per client, as the cost tables print them (mean minutes of one client)
        t = cost_rows(cost, ds)
        src_client = "the cost tables: mean minutes of one client"
        facts[f"cost.{ds}.fedavg{ROUNDS}.gpu_client"] = (f"{t['fedavg_gpu']:.1f}", src_client)
        # FedAvg SFT with a fifth round (Table 6): one more mean round of one client
        facts[f"cost.{ds}.fedavg{ROUNDS + 1}.gpu_client"] = (f"{(ROUNDS + 1) * t['sft']:.1f}", src_client)
        if gpu_extra_pct(t) != facts[f"cost.{ds}.k2.gpu_extra_pct"][0]:
            raise SystemExit(f"{ds}: the percentage Table 7 prints differs from that of the GPU totals")
        facts[f"cost.{ds}.k2.gpu_client"] = (f"{t['method_gpu']:.1f}", src_client)
        facts[f"cost.{ds}.k2.label_client"] = (f"{t['method_label']:.1f}", src_client)
        for r, x in enumerate(t["rounds"], 1):
            facts[f"cost.{ds}.pref{r}.label_client"] = (f"{x['label']:.1f}", src_client)
        if abs(100 * (t["method_gpu"] / t["fedavg_gpu"] - 1) - extra) > 0.5:
            raise SystemExit(f"{ds}: the per-client GPU minutes do not give the printed percentage")
        # labeling minutes over the preference rounds, the sum of tab_cost_rounds; never added to GPU minutes
        facts[f"cost.{ds}.k2.label_total"] = (
            sum(int(minutes(cost[f"cost.{ds}.pref{r}.label"])) for r in range(1, ROUNDS - WARMUP + 1)),
            "sum of the labeling minutes of tab_cost_rounds")
    # The label step of the first preference round on BIRD, run again on the stored samples with the
    # budget of the evaluation and with a shorter one (scripts/label_budget_probe.py): where the
    # labeling time sits, and what the budget costs. Mean minutes of one client, as the cost tables.
    probe = {b: json.loads((CODE / LABEL_PROBE.format(b=b) / "summary.json").read_text()) for b in (30, 5)}
    full, short = probe[30], probe[5]
    if full["all"]["question_kinds_stored"]["mixed"] != cost["cost.bird.pref1.paired"]:
        raise SystemExit("the label budget probe does not read the samples of the first BIRD preference round")
    if not (full["all"]["wall_complete"] and short["all"]["wall_complete"]):
        raise SystemExit("a label budget probe has a call without its elapsed time")
    k = cost_clients(cost, "bird")
    by_client = sorted((c["wall_seconds"] for c in full["clients"].values()), reverse=True)
    if len(by_client) != k:
        raise SystemExit("the label budget probe does not cover every BIRD client")
    src = "label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s)"
    for b, s in probe.items():
        facts[f"probe.bird.b{b}.budget"] = (f"{s['budget_seconds']:g}", src)
        facts[f"probe.bird.b{b}.label_client"] = (f"{client_minutes(s['all']['wall_seconds'], k):.1f}", src)
        facts[f"probe.bird.b{b}.paired"] = (count(s["all"]["question_kinds_probe"]["mixed"]), src)
        facts[f"probe.bird.b{b}.met_budget"] = (count(s["all"]["pool_counts"]["met_budget"]), src)
    facts["probe.bird.top2_time_pct"] = (f"{100 * sum(by_client[:2]) / sum(by_client):.0f}", src)
    facts["probe.bird.b5.time_pct"] = (f"{100 * short['all']['wall_seconds'] / full['all']['wall_seconds']:.0f}", src)
    facts["probe.bird.b5.paired_pct"] = (
        f"{100 * short['all']['question_kinds_probe']['mixed'] / full['all']['question_kinds_probe']['mixed']:.0f}", src)
    facts["probe.bird.b30.changed_pct"] = (
        f"{100 * full['all']['samples_label_changed'] / full['all']['samples']:.2f}", src)
    for k_, v in cost.items():
        if k_.endswith(".rounds") or k_.endswith(".clients"):
            continue
        if k_.endswith("adapter_bytes"):
            facts[k_.replace("adapter_bytes", "adapter_mb")] = (f"{v / 1e6:.1f}", "round record, communication_bytes")
        elif k_.rsplit(".", 1)[1] in ("pairs", "questions", "paired", "all_correct"):
            facts[k_] = (v, "round record, pair_stats")
        else:
            src = "round records and queue logs" if ".pref" in k_ else f"FedAvg SFT rounds {cost[k_.rsplit('.', 1)[0] + '.rounds']}"
            facts[k_ + "_min"] = (minutes(v), src)
    facts.update(size_facts(cost))
    for ds in ("bird", "spider"):  # the steps of a preference round, as tab_cost_rounds prints them
        for r in range(1, ROUNDS - WARMUP + 1):
            steps = ("sample", "train")  # the two GPU steps add up to the GPU total; the labels are rounded alone
            for step, v in zip(steps, minutes_of_steps([cost[f"cost.{ds}.pref{r}.{k_}"] for k_ in steps])):
                facts[f"cost.{ds}.pref{r}.{step}_min"] = (v, "round records and queue logs")
    for m, name in MODEL_NAME.items():  # the names of the models, as Table 3 prints them
        facts[f"model.{m}"] = (name, "tools/paper_numbers.py, MODEL_NAME")
    # how far the weights of the server average move EX after one preference round: the largest
    # difference of the adapters averaged by questions or equally from the method (the cells of
    # tab_weights in the Supplementary Materials)
    for ds in ("bird", "spider"):
        me = d.run(key(ds, "k2", WARMUP + 1), "text")
        other = [d.run(key(ds, line, WARMUP + 1), "text") for line in ("reaggq", "reagge")]
        if me and all(other):
            facts[f"weights.{ds}.ex_max"] = (f2(max(abs(x["ex"] - me["ex"]) for x in other)),
                                             "the rows reaggq and reagge against k2 after one preference round")
    return facts


# ---------------------------------------------------------------- the form of the answers
# Rows whose predictions are split by form: does a prediction read the tables and the
# table.column names of the gold SQL, or others (CLAIMS.md, C3).
FORM = [("bird", "base", 0), ("bird", "fedavg", 2), ("bird", "fedavg", 3), ("bird", "fedavg", 4), ("bird", "k2", 3),
        ("bird", "k2", 4), ("bird", "k0", 3), ("bird", "k0", 4), ("spider", "base", 0), ("spider", "fedavg", 4),
        ("spider", "k2", 4), ("spider", "k0", 4)]


def prompt_schema(prompt: str) -> dict:
    """Table -> columns of a database, from the CREATE TABLE statements of the prompt the model saw."""
    import sqlglot
    from sqlglot import exp

    out = {}
    for m in re.finditer(r"CREATE TABLE.*?\);", prompt, flags=re.S):
        table = sqlglot.parse_one(m.group(0), read="sqlite").this
        out[table.this.name] = [c.this.name for c in table.expressions if isinstance(c, exp.ColumnDef)]
    if not out:
        raise SystemExit("no CREATE TABLE statement in a prompt")
    return out


def form_facts(d: Data) -> dict:
    """Predictions of each row of FORM that read the gold SQL's tables and columns, and the others,
    with the right answers of each group. The names a query reads come from the parser of the
    preference rounds (`gold_tables_columns`, sqlglot, per query scope); a prediction that does
    not parse counts with the others. Where the row has test-suite scores, the right answers of
    each group that are also correct under the test suite (`_right_ts`) and the share of the right
    answers that the suite rejects (`_ts_fail_pct`). Needs sqlglot (the environment of the code
    repository)."""
    sys.path.insert(0, str(CODE))
    from fedls_sql.preference.hints import gold_tables_columns

    facts, schemas, gold = {}, {}, {}
    src = "committed predictions; tables and columns read by gold_tables_columns"
    for ds, line, r in FORM:
        k = key(ds, line, r)
        if d.run(k, "Section 5.2, form of the answers") is None:
            continue
        n = {"gold": 0, "gold_right": 0, "other": 0, "other_right": 0, "unparsed": 0}
        ts = d.ts_of.get(k)
        if ts is not None:
            n.update(gold_right_ts=0, other_right_ts=0)
        for row_id, x in d.rows_of[k].items():
            if (ds, x["db_id"]) not in schemas:
                schemas[(ds, x["db_id"])] = prompt_schema(x["full_prompt"])
            schema = schemas[(ds, x["db_id"])]
            if (ds, row_id) not in gold:
                gold[(ds, row_id)] = gold_tables_columns(x["gold"], schema)
            g = gold[(ds, row_id)]
            p = gold_tables_columns(x["predicted"], schema) if x["predicted"].strip() else None
            same = g is not None and p is not None and set(g[0]) == set(p[0]) and set(g[1]) == set(p[1])
            group = "gold" if same else "other"
            n["unparsed"] += p is None  # a prediction without text or that the parser cannot read
            n[group] += 1
            n[group + "_right"] += x["ex"] == "1"
            if ts is not None:
                if ts[row_id] and x["ex"] != "1":
                    raise SystemExit(f"{k}, row {row_id}: correct under the test suite and not under EX")
                n[group + "_right_ts"] += ts[row_id]
        for name, v in n.items():
            facts[f"form.{ds}.{line}.{r}.{name}"] = (v, src + ("; test-suite scores" if name.endswith("_ts") else ""))
        if ts is not None:
            facts[f"ts.{ds}.{line}.{r}.rejected"] = (
                sum(n[g + "_right"] - n[g + "_right_ts"] for g in ("gold", "other")),
                "committed predictions correct under EX and not under the test suite")
            for group in ("gold", "other"):
                right = n[group + "_right"]
                facts[f"form.{ds}.{line}.{r}.{group}_ts_fail_pct"] = (
                    f"{100 * (right - n[group + '_right_ts']) / right:.1f}", src + "; test-suite scores")
    return facts


# ---------------------------------------------------------------- where the predictions move
def rejected_share(d: Data, k: tuple) -> tuple | None:
    """(rejected, correct under EX, share in %) of a row: its predictions correct under EX that the
    test suite rejects; None for a row without test-suite scores."""
    ts, rows = d.ts_of.get(k), d.rows_of.get(k)
    if ts is None or rows is None:
        return None
    right = [row_id for row_id, x in rows.items() if x["ex"] == "1"]
    n = sum(1 for row_id in right if not ts[row_id])
    return n, len(right), 100 * n / len(right)


def rejected_facts(d: Data) -> dict:
    """Predictions correct under EX that the test suite rejects, for every row of the main model
    that has test-suite scores: their number (`ts.<set>.<line>.<round>.rejected`) and their share
    of the predictions correct under EX (`.rejected_pct`)."""
    facts = {}
    src = "committed predictions correct under EX and not under the test suite"
    for k in d.ts_of:
        ds, model, seed, line, r = k
        if model != MAIN or seed != 0 or k not in d.rows_of:
            continue
        n, right, share = rejected_share(d, k)
        facts[f"ts.{ds}.{line}.{r}.rejected"] = (n, src)
        facts[f"ts.{ds}.{line}.{r}.rejected_pct"] = (f"{share:.1f}", src + f", of {right} correct under EX")
    return facts


# The audit of the predictions that are correct on the Spider dev database and that the official
# suite rejects, by the kind of their difference from the gold SQL (scripts/lucky_sql.py of the
# code repository). Its labels name the round of a line, not the total number of rounds.
LUCKY_AUDIT = "audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv"
LUCKY_ROWS = {"base": ("base", 0), "fedavg_r4": ("fedavg", ROUNDS), "k0_r4": ("k0", ROUNDS), "k2_r2": ("k2", ROUNDS)}
LUCKY_SETS = {"dev": "spiderdev", "syn": "syn", "realistic": "realistic"}


def lucky_facts(d: Data) -> dict:
    """Of the predictions the official suite rejects, how many write a join of the gold SQL as a
    subquery (`lucky.<set>.<line>.<round>.subquery`), with the number audited (`.all`), which must
    equal the count of rejected predictions of that row."""
    import csv as _csv
    facts, n = {}, {}
    with open(CODE / LUCKY_AUDIT, encoding="utf-8", newline="") as h:
        for x in _csv.DictReader(h):
            if x["model"] != "1.5B" or x["label"] not in LUCKY_ROWS or x["set"] not in LUCKY_SETS:
                continue
            k = (LUCKY_SETS[x["set"]], *LUCKY_ROWS[x["label"]])
            c = n.setdefault(k, {"all": 0, "subquery": 0})
            c["all"] += 1
            c["subquery"] += x["primary"] == "tables_joins" and x["primary_detail"] == "join_vs_subquery"
    src = f"{LUCKY_AUDIT} (structural comparison with the gold SQL)"
    for (ds, line, r), c in n.items():
        ts, rows = d.ts_of.get(key(ds, line, r)), d.rows_of.get(key(ds, line, r))
        if ts is not None and rows is not None:
            rejected = sum(1 for row_id, x in rows.items() if x["ex"] == "1" and not ts[row_id])
            if rejected != c["all"]:
                raise SystemExit(f"lucky audit, {ds} {line} {r}: {c['all']} rows against {rejected} rejected predictions")
        for name, v in c.items():
            facts[f"lucky.{ds}.{line}.{r}.{name}"] = (v, src)
    return facts


def timeout_facts(d: Data) -> dict:
    """Predictions that reach the time limit of the evaluation (their execution error is the
    message of a run that met its budget), for FedAvg SFT and the method after the last round."""
    facts = {}
    for ds in ("bird", "spider"):
        for line in ("fedavg", "k2"):
            k = key(ds, line, ROUNDS)
            if k not in d.rows_of:
                continue
            n = sum(1 for row in d.rows_of[k].values() if str(row.get("exec_error") or "").startswith("timeout after"))
            facts[f"timeouts.{ds}.{line}.{ROUNDS}"] = (n, "committed predictions after the last round, exec_error")
    return facts


def moved_facts(d: Data) -> dict:
    """The questions of an evaluation set by their outcome with FedAvg SFT and with the method,
    both after the last round: correct, execution error (`error`) or incorrect result (`wrong`).
    `moved.<set>.<with FedAvg SFT>.<with the method>`. The questions correct with one row only
    are those of `\nfix` and `\nbrk`."""
    facts = {}
    names = ("correct", "error", "wrong")

    def outcome(row: dict) -> str:
        if row["ex"] == "1":
            return "correct"
        return "error" if ov.failure(row) in ("exec_error", "cut") else "wrong"

    for ds in ("bird", "spider"):
        a, b = key(ds, "fedavg", ROUNDS), key(ds, "k2", ROUNDS)
        if a not in d.rows_of or b not in d.rows_of:
            continue
        ra, rb = d.rows_of[a], d.rows_of[b]
        n = {(x, y): 0 for x in names for y in names}
        for i in ra:
            n[(outcome(ra[i]), outcome(rb[i]))] += 1
        for x in ("error", "wrong"):  # the counts agree with the rows of Fig. 4
            if sum(n[(x, y)] for y in names) != d.runs[a]["err" if x == "error" else "wr"]:
                raise SystemExit(f"{ds}: the outcomes of FedAvg SFT do not add up to its {x} count")
            if sum(n[(y, x)] for y in names) != d.runs[b]["err" if x == "error" else "wr"]:
                raise SystemExit(f"{ds}: the outcomes of the method do not add up to its {x} count")
        for (x, y), v in n.items():
            facts[f"moved.{ds}.{x}.{y}"] = (v, "committed predictions of FedAvg SFT and the method after the last round")
    return facts


def em_facts(d: Data) -> dict:
    """Exact set match of the Spider evaluation script (column `em` of the committed predictions)
    on Spider test after the last round, for the rows the Supplementary Materials name:
    `em.spider.<line>`. Not computed for BIRD dev, whose queries the Spider parser does not read."""
    facts = {}
    for line in ("fedavg", "k2", "k0"):
        rows = d.rows_of.get(key("spider", line, ROUNDS))
        if not rows:
            continue
        v = 100 * sum(int(r["em"]) for r in rows.values()) / len(rows)
        facts[f"em.spider.{line}"] = (f"{v:.2f}", "committed predictions on Spider test after the last round, column em")
    return facts


BOOTSTRAP = 10_000  # draws of the interval over databases


def require_same_questions(d: Data, a: tuple, b: tuple) -> None:
    ra, rb = d.rows_of[a], d.rows_of[b]
    if ra.keys() != rb.keys():
        raise SystemExit(f"{a} and {b} were not evaluated on the same question IDs")
    for i, prediction in ra.items():
        if any(prediction[field] != rb[i][field] for field in ("db_id", "question", "gold")):
            raise SystemExit(f"{a} and {b} disagree on the database, question or gold SQL of row {i}")


def database_counts(d: Data, a: tuple, b: tuple) -> dict[str, list[int]]:
    """Questions, correct under a, and correct under b for each evaluation database."""
    require_same_questions(d, a, b)
    per = {}
    for i, prediction in d.rows_of[a].items():
        counts = per.setdefault(prediction["db_id"], [0, 0, 0])
        counts[0] += 1
        counts[1] += int(prediction["ex"])
        counts[2] += int(d.rows_of[b][i]["ex"])
    total, correct_a, correct_b = (sum(s[j] for s in per.values()) for j in range(3))
    for run, correct in ((a, correct_a), (b, correct_b)):
        if total != d.runs[run]["n"] or f2(100 * correct / total) != f2(d.runs[run]["ex"]):
            raise SystemExit(f"{run}: the databases do not add up to the question count and EX")
    return per


def database_outcomes(per: dict[str, list[int]]) -> tuple[int, int, int]:
    """Number of databases where b has higher, equal, or lower EX than a."""
    return (sum(cb > ca for _, ca, cb in per.values()),
            sum(cb == ca for _, ca, cb in per.values()),
            sum(cb < ca for _, ca, cb in per.values()))


def bird_database_table(d: Data) -> tuple[str, dict]:
    """Per-database EX for FedAvg SFT and the method at each BIRD training seed."""
    counts_by_seed, outcomes, sources, facts = {}, {}, {}, {}
    reference = None
    for seed in SEEDS:
        a = key("bird", "fedavg", ROUNDS, seed=seed)
        b = key("bird", "k2", ROUNDS, seed=seed)
        runs = [d.run(k, "Table of EX by database, BIRD dev") for k in (a, b)]
        if any(x is None for x in runs):
            continue
        if reference is not None:
            require_same_questions(d, reference, a)
        else:
            reference = a
        per = database_counts(d, a, b)
        counts_by_seed[seed] = per
        outcomes[seed] = database_outcomes(per)
        sources[seed] = (f"seed {seed}, BIRD dev round {ROUNDS}, FedAvg SFT {runs[0]['sha']} "
                         f"and FedExec-SQL {runs[1]['sha']}")
        for name, value in zip(("win", "tie", "loss"), outcomes[seed]):
            facts[f"bydb.bird.s{seed}.{name}"] = (value, sources[seed])
    if len(outcomes) == len(SEEDS) and len(set(outcomes.values())) == 1:
        for name, value in zip(("win", "tie", "loss"), outcomes[SEEDS[0]]):
            facts[f"bydb.bird.all.{name}"] = (value, "; ".join(sources.values()))

    lines = ["\\toprule",
             row(["", ""] + [f"\\multicolumn{{2}}{{c}}{{Seed {seed}}}" for seed in SEEDS]),
             "".join(f"\\cmidrule(lr){{{i}-{i + 1}}}" for i in range(3, 3 + 2 * len(SEEDS), 2)),
             row(["Database", "Questions"] + ["FedAvg SFT", "\\method"] * len(SEEDS)), "\\midrule"]
    database_rows = next(iter(counts_by_seed.values()), {})
    for db, (n, _, _) in sorted(database_rows.items()):
        cells = [db.replace("_", r"\_"), count(n)]
        for seed in SEEDS:
            if seed in counts_by_seed:
                _, ca, cb = counts_by_seed[seed][db]
                cells += [f2(100 * ca / n), f2(100 * cb / n)]
            else:
                cells += [MISSING, MISSING]
        lines.append(row(cells))
    summary = ["Wins / ties / losses", ""]
    for seed in SEEDS:
        value = " / ".join(str(n) for n in outcomes[seed]) if seed in outcomes else MISSING
        summary.append(f"\\multicolumn{{2}}{{c}}{{{value}}}")
    lines += ["\\midrule", row(summary), "\\bottomrule"]
    return tabular("@{}l" + "r" * (1 + 2 * len(SEEDS)) + "@{}", lines), facts


def database_facts(d: Data) -> dict:
    """The difference in EX between the method and FedAvg SFT, both after the last round, by
    database of the evaluation set: `bydb.<set>.databases`, the databases on which the method
    has the higher (`gain`) and the lower (`loss`, "none" for 0) EX, and the lowest and highest
    difference over the whole set with one database left out (`loo_min`, `loo_max`)."""
    facts = {}
    src = "committed predictions of FedAvg SFT and the method after the last round, grouped by database"
    for ds in ("bird", "spider"):
        a, b = key(ds, "fedavg", ROUNDS), key(ds, "k2", ROUNDS)
        if a not in d.rows_of or b not in d.rows_of:
            continue
        per = database_counts(d, a, b)
        n, ca, cb = (sum(s[j] for s in per.values()) for j in range(3))
        if f2(100 * (cb - ca) / n) != f2(d.runs[b]["ex"] - d.runs[a]["ex"]):
            raise SystemExit(f"{ds}: the databases do not add up to the difference in EX of the two rows")
        win, _, loss = database_outcomes(per)
        loo = [100 * ((cb - s[2]) - (ca - s[1])) / (n - s[0]) for s in per.values()]
        facts[f"bydb.{ds}.databases"] = (len(per), src)
        facts[f"bydb.{ds}.gain"] = (win, src)
        facts[f"bydb.{ds}.loss"] = (loss or "none", src)
        facts[f"bydb.{ds}.loo_min"] = (f2(min(loo)), src)
        facts[f"bydb.{ds}.loo_max"] = (f2(max(loo)), src)
        # 95% interval of the difference in EX that resamples whole databases (10,000 draws,
        # seed 0), so that the questions of one database move together
        rng, dbs, draws = random.Random(0), list(per.values()), []
        for _ in range(BOOTSTRAP):
            pick = [dbs[rng.randrange(len(dbs))] for _ in dbs]
            draws.append(100 * sum(x[2] - x[1] for x in pick) / sum(x[0] for x in pick))
        draws.sort()
        facts[f"bydb.{ds}.ci_low"] = (f2(draws[int(0.025 * BOOTSTRAP)]), src + ", bootstrap over databases")
        facts[f"bydb.{ds}.ci_high"] = (f2(draws[int(0.975 * BOOTSTRAP) - 1]), src + ", bootstrap over databases")
    facts["bydb.bootstrap"] = (count(BOOTSTRAP), "number of bootstrap draws over databases")
    facts["bydb.ci_level"] = (95, "level of the interval: the 2.5th and 97.5th percentiles of the draws")
    return facts


# ---------------------------------------------------------------- curves, for charts.py
# ---------------------------------------------------------------- causes of the execution errors
# The execution errors of six rows after the last round, by the error the database returns
# (LAB_LOG.md, 2026-12-09; first read with notes/tools/error_causes/report.py): FedAvg SFT, the
# method without the preference term, and the two-by-two of the NLL term and the renewal of pairs
# and reference (FedDPO has neither, `fixed` the NLL term alone, `nonll` the renewal alone, the
# method both).
CAUSE_LINES = (("fedavg", "FedAvg SFT"), ("rft", "No pref.\\ term"), ("feddpo", "FedDPO"),
               ("fixed", "Fixed pairs"), ("nonll", "No NLL term"), ("k2", "\\method"))
CAUSES = (("bind", "Schema column on the wrong table or alias"),
          ("nocol", "Column not in the schema"),
          ("notable", "Table not in the schema"),
          ("syntax", "Syntax error"),
          ("ambig", "Ambiguous column"),
          ("cut", "Output cut at the token limit"),
          ("other", "Other"))


def schema_columns(prompt: str) -> set:
    """The column names of the CREATE TABLE statements of a prompt, in lower case."""
    cols = set()
    for chunk in re.split(r"(?i)CREATE TABLE\s+(?:IF NOT EXISTS\s+)?", prompt)[1:]:
        i = chunk.find("(")
        if i < 0:
            continue
        depth, piece, pieces = 0, "", []
        for ch in chunk[i:]:
            if ch == "(":
                depth += 1
                if depth == 1:
                    continue
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    pieces.append(piece)
                    break
            if ch == "," and depth == 1:
                pieces.append(piece)
                piece = ""
                continue
            piece += ch
        for s in pieces:
            s = s.strip()
            if not s:
                continue
            q = re.match(r"[`\"\[]([^`\"\]]+)[`\"\]]", s)
            name = q.group(1) if q else s.split()[0]
            if name.lower() not in ("primary", "foreign", "constraint", "unique", "check", "key"):
                cols.add(name.lower())
    return cols


def cause(row: dict) -> str | None:
    """The cause of the execution error of an evaluation row, None for a row without one."""
    kind = ov.failure(row)
    if kind not in ("exec_error", "cut"):
        return None
    if kind == "cut":
        return "cut"
    error = row["exec_error"].strip()
    low = error.lower()
    if not row["predicted"].strip() or "timeout" in low:
        return "other"
    if "no such column" in low:
        name = error.split("no such column:", 1)[1].strip().split(".")[-1].strip("`\"[] ").lower()
        return "bind" if name in schema_columns(row["full_prompt"]) else "nocol"
    if "no such table" in low:
        return "notable"
    if "ambiguous column" in low:
        return "ambig"
    if "syntax error" in low or "incomplete input" in low or "unrecognized token" in low:
        return "syntax"
    return "other"


def cause_counts(d: Data) -> dict:
    """(set, line) -> {cause: count} for the rows of CAUSE_LINES after the last round."""
    out = {}
    for ds in ("bird", "spider"):
        for line, _ in CAUSE_LINES:
            k = key(ds, line, ROUNDS)
            x = d.run(k, "tab_causes")
            if x is None or k not in d.rows_of:
                continue
            n = {c: 0 for c, _ in CAUSES}
            for r in d.rows_of[k].values():
                c = cause(r)
                if c:
                    n[c] += 1
            if sum(n.values()) != x["err"]:
                raise SystemExit(f"{ds} {line}: the causes add up to {sum(n.values())}, not to the {x['err']} execution errors")
            out[(ds, line)] = n
    return out


def cause_facts(counts: dict) -> dict:
    src = "committed predictions after the last round, by the error message of the database"
    return {f"causes.{ds}.{line}.{c}": (v, src) for (ds, line), n in counts.items() for c, v in n.items()}


def table_causes(counts: dict) -> str:
    """One block of rows per benchmark, the six rows of CAUSE_LINES as columns."""
    n = len(CAUSE_LINES)
    lines = ["\\toprule", row(["Cause"] + [name for _, name in CAUSE_LINES]), "\\midrule"]
    for i, ds in enumerate(("bird", "spider")):
        if i:
            lines.append("\\addlinespace")
        lines.append(row([f"\\multicolumn{{{1 + n}}}{{@{{}}l}}{{\\textit{{{SET_NAME[ds]}}}}}"]))
        for c, name in CAUSES:
            lines.append(row([name] + [count(counts[(ds, line)][c]) if (ds, line) in counts else MISSING
                                       for line, _ in CAUSE_LINES]))
        lines.append(row(["All execution errors"] + [count(sum(counts[(ds, line)].values())) if (ds, line) in counts
                                                     else MISSING for line, _ in CAUSE_LINES]))
    lines.append("\\bottomrule")
    return tabular("@{}l" + "r" * n + "@{}", lines)


# ---------------------------------------------------------------- agreement between client updates
# The mean pairwise cosine between the client updates of a round (`delta_stats` of the round record:
# the flattened LoRA factors of a client less those of the round's global adapter). LAB_LOG.md,
# 2026-12-09; first read with notes/tools/client_agreement.py.
AGREE_DPO = {"bird": ("fedpref_bird_sftr2_p2_feddpo_ddl_alpha01_s0", "fedpref_bird_sftr2_p2_feddpo_ddl_alpha01_s0"),
             "spider": ("fedpref_sftr2_nonll_ddlrows_alpha01_s0", "fedpref_sftr2_feddpo_ddlrows_alpha01_s0")}
AGREE_SFTP = {"bird": r"fedavg_bird_prefset_\w+_r(\d+)_s0$", "spider": r"fedavg_prefset_\w+_r(\d+)_s0$"}
AGREE_FIRST = ("fedpref_bird_sftr2_p2_ddl_alpha01_s0", "fedpref_bird_sftr2_p2_ddl_alpha01_s1",
               "fedpref_bird_sftr2_p2_ddl_alpha01_s2", "fedpref_bird_sftr2_p2_ddl_alpha05_s0",
               "fedpref_bird_sftr2_p2_ddl_iid_s0", "fedpref_bird_sftr2_p2_ddl_alpha05k10_s0",
               "fedpref_sftr2_ddlrows_alpha01_s0", "fedpref_deepseek13b_sftr2_p2_ddlrows_alpha01_s0",
               "fedpref_qwen05b_sftr2_p2_ddlrows_alpha01_s0")
AGREE_ROWS = (("sft", "FedAvg SFT"), ("sftp", "FedAvg SFT, preference-round settings"),
              ("nll", "No preference term"), ("dpo", "FedDPO"), ("k2", "\\method"))


def mean_cosine(path: Path) -> float | None:
    """The mean pairwise cosine of the client updates in a round record, None without the record."""
    if not path.is_file():
        return None

    def find(x):
        if isinstance(x, dict):
            if "pairwise_cosine" in x:
                yield x["pairwise_cosine"]
            for v in x.values():
                yield from find(v)
        elif isinstance(x, list):
            for v in x:
                yield from find(v)

    cos = next(find(json.loads(path.read_text(encoding="utf-8"))), None)
    return None if not cos else sum(cos.values()) / len(cos)


def agreement() -> dict:
    """(set, row, round) -> mean cosine; the round is the round of training (1 to ROUNDS). And
    ("first", folder) -> the first preference round of each setup of AGREE_FIRST."""
    audits, out = CODE / "audits/protocol_v2", {}
    stages = {}
    for m in sorted((CODE / "experiments/federated/results").glob("*/metrics.json")):
        stage = str(json.loads(m.read_text(encoding="utf-8")).get("stage"))
        for ds, pattern in AGREE_SFTP.items():
            hit = re.search(pattern, stage)
            if hit:
                stages[(ds, int(hit.group(1)))] = m
    for ds in ("bird", "spider"):
        for r in range(1, ROUNDS + 1):
            out[(ds, "sft", r)] = mean_cosine(CODE / "experiments/federated/results" / f"{FED_RUN[ds]}__r{r}" / "metrics.json")
        for r in range(1, ROUNDS - WARMUP + 1):
            out[(ds, "k2", WARMUP + r)] = mean_cosine(audits / PREF_AUDIT[ds] / "dpo" / f"round_{r}" / "round.json")
            out[(ds, "nll", WARMUP + r)] = mean_cosine(audits / PREF_AUDIT[ds] / "rft" / f"round_{r}" / "round.json")
            out[(ds, "dpo", WARMUP + r)] = mean_cosine(audits / AGREE_DPO[ds][r - 1] / "dpo" / f"round_{r}" / "round.json")
            out[(ds, "sftp", WARMUP + r)] = mean_cosine(stages[(ds, WARMUP + r)]) if (ds, WARMUP + r) in stages else None
    for folder in AGREE_FIRST:
        out[("first", folder)] = mean_cosine(audits / folder / "dpo" / "round_1" / "round.json")
    return out


def cos2(v: float) -> str:
    s = f"{v:.2f}"
    return "0.00" if s == "-0.00" else s


def agreement_facts(a: dict) -> dict:
    src = "round records, delta_stats: mean pairwise cosine between the client updates"
    facts = {f"agree.{k[0]}.{k[1]}.r{k[2]}": (cos2(v), src) for k, v in a.items() if k[0] != "first" and v is not None}
    first = [v for k, v in a.items() if k[0] == "first" and v is not None]
    if len(first) != len(AGREE_FIRST):
        raise SystemExit("agreement: a first preference round of AGREE_FIRST has no round record")
    facts["agree.first.min"] = (cos2(min(first)), src + ", first preference round of every setup")
    facts["agree.first.max"] = (cos2(max(first)), src + ", first preference round of every setup")
    facts["agree.first.setups"] = (len(first), "tools/paper_numbers.py, AGREE_FIRST")
    return facts


def table_agreement(a: dict) -> str:
    sets = ("bird", "spider")
    rounds = range(1, ROUNDS + 1)
    lines = ["\\toprule",
             " & " + " & ".join(f"\\multicolumn{{{ROUNDS}}}{{c}}{{{TRAIN_NAME[ds]} train, round}}" for ds in sets) + " \\\\",
             "".join(f"\\cmidrule(lr){{{2 + i * ROUNDS}-{1 + (i + 1) * ROUNDS}}}" for i in range(len(sets))),
             row(["Clients train with"] + [str(r) for _ in sets for r in rounds]), "\\midrule"]
    for name, label in AGREE_ROWS:
        cells = [cos2(a[(ds, name, r)]) if a.get((ds, name, r)) is not None else "" for ds in sets for r in rounds]
        lines.append(row([label] + cells))
        if name == "sft":
            lines.append("\\midrule")
    lines.append("\\bottomrule")
    return tabular("@{}l" + "r" * (len(sets) * ROUNDS) + "@{}", lines)


# The rows of Table 5 (owner, 2026-12-11, outline 4.6.2.4): FedAvg SFT continued in the same rounds,
# FedAvg SFT at the preference-round settings, the NLL term alone on the correct samples, and the
# method, all from FedAvg SFT after the warm-up rounds.
AGREE_MAIN = (("sft", "FedAvg SFT"), ("sftp", "FedAvg SFT, preference-round settings"),
              ("nll", "No preference term"), ("k2", "\\method"))


def table_agreement_main(a: dict) -> str:
    """Table 5: the mean cosine between client updates of the rows of AGREE_MAIN in the preference
    rounds (WARMUP + 1 to ROUNDS, counted as in the paper). The run stops if, in the first preference
    round of a set, the client updates of the method agree less than those of any other row, as the
    table prints them."""
    sets = ("bird", "spider")
    rounds = range(WARMUP + 1, ROUNDS + 1)
    n = len(rounds)
    for ds in sets:
        k2 = a.get((ds, "k2", WARMUP + 1))
        for other, _ in AGREE_MAIN[:-1]:
            x = a.get((ds, other, WARMUP + 1))
            if x is None or k2 is None or not float(cos2(k2)) > float(cos2(x)):
                raise SystemExit(f"agreement, {ds}: in the first preference round the method does not agree more "
                                 f"than the row {other}")
    lines = ["\\toprule",
             " & " + " & ".join(f"\\multicolumn{{{n}}}{{c}}{{{TRAIN_NAME[ds]} train}}" for ds in sets) + " \\\\",
             "".join(f"\\cmidrule(lr){{{2 + i * n}-{1 + (i + 1) * n}}}" for i in range(len(sets))),
             row(["Clients train with"] + [f"Round {r}" for _ in sets for r in rounds]), "\\midrule"]
    for name, label in AGREE_MAIN:
        lines.append(row([label] + [cos2(a[(ds, name, r)]) if a.get((ds, name, r)) is not None else ""
                                    for ds in sets for r in rounds]))
    lines.append("\\bottomrule")
    return tabular("@{}l" + "r" * (len(sets) * n) + "@{}", lines)



def curves(d: Data | None = None) -> dict:
    """EX, execution errors and wrong results by round of the lines Fig. 3 and Fig. S2 draw."""
    d = d or Data()
    out = {}
    for ds, lines in CURVES.items():
        out[ds] = {"n": None}
        for line, rounds in lines.items():
            pts = []
            for r in rounds:
                x = d.run(key(ds, "base" if r == 0 else line, r), f"Fig. 3, {SET_NAME[ds]}")
                if x is None:
                    raise SystemExit(f"Fig. 3: no row for {ds} {line} round {r}")
                pts.append({"r": r, "ex": x["ex"], "err": x["err"], "wr": x["wr"]})
                out[ds]["n"] = x["n"]
            out[ds][line] = pts
        start = d.run(key(ds, "fedavg", WARMUP), f"Fig. 3, {SET_NAME[ds]}")
        for line in CONTINUE:
            out[ds][line].insert(0, {"r": WARMUP, "ex": start["ex"], "err": start["err"], "wr": start["wr"]})
        central = d.run(key(ds, "central", EPOCHS), f"Fig. 3, {SET_NAME[ds]}")
        out[ds]["central"] = central["ex"] if central else None
    return out


# ---------------------------------------------------------------- check against the page
def check_page(d: Data) -> None:
    page = ov.PAGE.read_text(encoding="utf-8")
    m = re.search(r"/\* RESULTS:BEGIN[^\n]*\*/\nvar DATA = (.*?);\n/\* RESULTS:END \*/", page, flags=re.S)
    if not m:
        raise SystemExit("no data block in overview.html")
    data = json.loads(m.group(1))
    on_page = {(x["ds"], x["model"], x["seed"], x["line"], x["r"]): x for x in data["runs"]}
    tests = {((t["ds"], t["model"], t["seed"], t["a"], t["ra"]), (t["ds"], t["model"], t["seed"], t["b"], t["rb"])): t
             for t in data["tests"]}
    bad, n_runs, n_tests, only_here = [], 0, 0, 0
    for k in d.used_runs:
        if k not in on_page:
            bad.append(f"row not on the page: {k}")
        elif on_page[k] != d.runs[k]:
            bad.append(f"row differs from the page: {k}")
        else:
            n_runs += 1
    for (a, b) in d.used_tests:
        t = d._tests[(a, b)]
        if (a, b) not in tests:
            only_here += 1
            continue
        p = tests[(a, b)]
        if (p["fixed"], p["broke"], p["p"]) != (t["fixed"], t["broke"], t["p"]) or p.get("tsp") != t.get("tsp"):
            bad.append(f"test differs from the page: {a} -> {b}")
        else:
            n_tests += 1
    if bad:
        raise SystemExit("STOP: the paper and overview.html disagree\n  " + "\n  ".join(bad))
    print(f"check: {n_runs} rows and {n_tests} tests equal the data block of overview.html; "
          f"{only_here} tests are computed here from rows of the page and are not listed on it")


# ---------------------------------------------------------------- main
def missing_text(d: Data) -> str:
    by_table: dict = {}
    for k, where in d.missing.items():
        ds, model, seed, line, r = k
        label = f"{SET_NAME.get(ds, ds)} | {MODEL_NAME[model]}{'' if seed == 0 else f', seed {seed}'} | {line} | round {r}"
        for w in sorted(set(where)):
            by_table.setdefault(w, set()).add(label)
    out = ["# Rows the tables need that are not committed (written by tools/paper_numbers.py)",
           "# table | set | model | line (ARMS name) | round or epoch", ""]
    for w in sorted(by_table):
        out += [f"{w} | {x}" for x in sorted(by_table[w])] + [""]
    if not by_table:
        out.append("none")
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="compare every cell with the data block of overview.html")
    args = ap.parse_args()
    d = Data()
    setups_tex, splits = table_setups()
    bydb_tex, bydb_facts = bird_database_table(d)
    cost = cost_facts()
    peak = peak_vram(cost)
    tables = {
        "tab_setups": setups_tex,
        "tab_main": table_main(d),
        "tab_models": table_models(d),
        "tab_federated": table_federated(d),
        "tab_robust": table_robust(d),
        "tab_cost": table_cost_totals(cost, peak, d),
        "tab_cost_rounds": table_cost(cost),
        "tab_ablation": table_ablation_main(d),
        "tab_ablation_earlier": table_ablation(d, ABLATION[1:]),
        "tab_rounds": table_rounds(d),
        "tab_schedules": table_schedules(d),
        "tab_weights": table_weights(d),
        "tab_tests": table_tests(d),
        "tab_seeds": table_seeds(d),
        "tab_bydb": bydb_tex,
    }
    filt = load_filter(d)
    tables["tab_filter"] = table_filter(d, filt)
    for ds, model, la, ra, lb, rb in TEXT_DIFFS:
        a, b = (ds, model, 0, la, ra), (ds, model, 0, lb, rb)
        d.run(a, "text"), d.run(b, "text")
        d.test(a, b, "text")
    curves(d)
    form = form_facts(d)
    per_client = client_stats()
    tables["tab_clients"] = table_clients(per_client)
    tables["tab_clients_main"] = table_clients_main(per_client, d)
    tables["tab_labels"] = table_labels()
    causes = cause_counts(d)
    tables["tab_causes"] = table_causes(causes)
    agree = agreement()
    tables["tab_agreement"] = table_agreement(agree)
    tables["tab_agreement_main"] = table_agreement_main(agree)
    GEN.mkdir(exist_ok=True)
    for name, text in tables.items():
        (GEN / f"{name}.tex").write_text("%% Written by tools/paper_numbers.py. Do not edit.\n" + text, encoding="utf-8")
    cost_curve(d, cost)
    facts = {**all_facts(d, splits, cost), **peak_facts(peak), **rejected_facts(d), **form, **lucky_facts(d), **moved_facts(d), **em_facts(d), **database_facts(d), **bydb_facts, **timeout_facts(d), **train_facts(), **warmup_facts(), **weight_facts(), **pair_facts(), **suite_facts(), **client_facts(per_client), **cause_facts(causes), **agreement_facts(agree), **seed_facts(d), **filter_facts(filt)}
    tex, md = macros(d, facts)
    (GEN / "numbers.tex").write_text(tex, encoding="utf-8")
    (GEN / "numbers.md").write_text(md, encoding="utf-8")
    (GEN / "missing.txt").write_text(missing_text(d), encoding="utf-8")
    for name, text in prompt_files(d).items():
        (GEN / name).write_text(text, encoding="utf-8")
    family = sum(1 for t in d._tests.values() if "holm" in t)
    print(f"{len(d.used_runs)} rows, {len(d.used_tests)} comparisons ({family} tests in the table of tests), "
          f"{len(d.missing)} rows missing -> {GEN.relative_to(ROOT)}")
    # every committed result in one file for reading (after the macros: its extra tests add none)
    results_book.write(d, facts, per_client, GEN / "results.md", GEN / "settings.md", filt,
                       {ds: filter_test(filt, ds) for ds in ("bird", "spider")})
    if args.check:
        check_page(d)


if __name__ == "__main__":
    main()
