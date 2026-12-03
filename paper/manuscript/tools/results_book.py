"""Write generated/results.md: every committed result of the study in one file, for reading
and for writing the paper.

Called by tools/paper_numbers.py at the end of its run (`make numbers`), with the data it has
loaded and the facts it has computed, so a value here and the same value in the paper are one
value. It reads the evaluations through overview_results.load() like the paper, and adds
nothing of its own: rows, differences, exact McNemar tests, the counts and costs of the facts
and the settings of generated/settings.md.
"""
from __future__ import annotations

from pathlib import Path

import overview_results as ov

# line -> (group, description). Order is the order of the tables.
LINES = {
    "base": ("Baseline", "Pretrained model, không train"),
    "local1": ("Baseline", "Local SFT ở client 1, không federated (epoch)"),
    "local2": ("Baseline", "Local SFT ở client 2 (epoch)"),
    "local3": ("Baseline", "Local SFT ở client 3 (epoch)"),
    "local4": ("Baseline", "Local SFT ở client 4 (epoch)"),
    "local5": ("Baseline", "Local SFT ở client 5 (epoch)"),
    "central": ("Baseline", "Centralized SFT trên dữ liệu gộp của các client (epoch)"),
    "fedavg": ("Baseline", "FedAvg SFT"),
    "fedprox": ("Baseline", "FedProx SFT, mu 0.01"),
    "feddpo": ("Baseline", "FedDPO: DPO term, không NLL term, pair và reference của preference round đầu giữ cố định. "
               "Round 3 của nó cũng là method không có NLL term sau một preference round"),
    "k2": ("Method", "FedExec-SQL: 2 warm-up round (FedAvg SFT), rồi preference round"),
    "k0": ("Component", "Method không warm-up round: mọi round là preference round, từ pretrained model"),
    "k1": ("Component", "Method với 1 warm-up round"),
    "k3": ("Component", "Method với 3 warm-up round"),
    "fixed": ("Component", "Method với pair và reference của preference round đầu giữ cố định"),
    "nonll": ("Component", "Method không có NLL term, pair và reference làm mới mỗi round"),
    "rft": ("Component", "Method không có preference term: chỉ NLL trên sample correct"),
    "fedavgp": ("Component", "FedAvg SFT round 3, 4 với training setting của preference round (control)"),
    "pooled": ("Component", "Preference round của method ở một site (5 client gộp, không aggregation)"),
    "reaggq": ("Component", "Adapter của preference round đầu average lại theo số câu hỏi"),
    "reagge": ("Component", "Adapter của preference round đầu average lại với trọng số bằng nhau"),
    "fedavg_iid": ("Partition", "FedAvg SFT, partition IID theo database"),
    "k2_iid": ("Partition", "Method, partition IID"),
    "fedavg_a05": ("Partition", "FedAvg SFT, alpha 0.5, 5 client"),
    "k2_a05": ("Partition", "Method, alpha 0.5, 5 client"),
    "fedavg_a05k10": ("Partition", "FedAvg SFT, alpha 0.5, 10 client"),
    "k2_a05k10": ("Partition", "Method, alpha 0.5, 10 client"),
    "k4": ("Thăm dò", "Một preference round từ FedAvg SFT round 4"),
    "k6": ("Thăm dò", "Một preference round từ FedAvg SFT round 6"),
    "k0gold": ("Thăm dò", "k0 với gold SQL làm chosen cho câu hỏi không có sample correct, và trên database không có row"),
    "k0goldnll": ("Thăm dò", "k0 round 2 với NLL trên gold SQL của câu hỏi không có sample correct"),
    "k0fixed": ("Thăm dò", "k0 round 2 trên pair và reference của round 1"),
    "nearest": ("Thăm dò", "Pair ghép sample incorrect với sample correct gần nhất"),
    "goldchosen": ("Thăm dò", "Gold SQL làm chosen cho câu hỏi không có sample correct"),
    "wrfirst": ("Thăm dò", "Rejected side ưu tiên incorrect result trước execution error"),
    "strict": ("Thăm dò", "Label nghiêm hơn trên 10 biến thể database, chỉ database có row"),
    "strictd": ("Thăm dò", "Như strict, thêm database không có row với rule differs"),
    **{f"localk2{c}": ("Thăm dò", f"Method chạy riêng ở client {c}, từ local SFT epoch 2") for c in range(1, 6)},
}
ORDER = {line: i for i, line in enumerate(LINES)}
SET_NAME = {"bird": "BIRD dev", "spider": "Spider test", "spiderdev": "Spider dev", "syn": "Spider-Syn",
            "realistic": "Spider-Realistic", "dk": "Spider-DK"}
SET_ORDER = list(SET_NAME)
LEVELS = {"bird": (("Simple", "s"), ("Moderate", "mo"), ("Challenging", "c"))}
SPIDER_LEVELS = (("Easy", "e"), ("Medium", "m"), ("Hard", "h"), ("Extra", "x"))
MODEL_NAME = {"qwen15": "Qwen2.5-Coder-1.5B", "qwen05": "Qwen2.5-Coder-0.5B", "dsc13": "DeepSeek-Coder-1.3B"}
FACT_GROUPS = {
    "questions": "Số câu hỏi của mỗi evaluation set",
    "split": "Client split (federated setup)",
    "local": "Local SFT: trung bình, client thấp nhất và cao nhất",
    "warmup": "Vì sao cần warm-up round: câu hỏi có hoặc không có sample correct, từ pretrained model và sau warm-up",
    "train": "Label của training question (gold SQL lỗi, timeout)",
    "pairs": "Thành phần của pair (loại của rejected side) theo preference round",
    "clients": "Label và pair ở từng client",
    "weights": "Trọng số của server average: EX dịch tối đa bao nhiêu",
    "cost": "Chi phí: GPU phút, phút label trên CPU, số pair, kích thước adapter",
    "moved": "Prediction đổi loại từ FedAvg SFT sang method (sau round cuối)",
    "timeouts": "Prediction quá time limit",
    "bydb": "Gain theo database của evaluation set",
    "ts": "Prediction correct dưới EX nhưng sai dưới test suite",
    "suite": "Test suite: phạm vi và calibration",
    "lucky": "Prediction correct dưới EX khác cấu trúc với gold SQL",
    "form": "Prediction đọc đúng bảng và cột của gold SQL hay không",
}


def f2(v) -> str:
    return "--" if v is None else f"{v:.2f}"


def sgn(v) -> str:
    return "--" if v is None else f"{v:+.2f}"


def plain(v) -> str:
    return str(v).replace("{,}", ",").replace("$-$", "-").replace("\\%", "%")


def table(head: list[str], rows: list[list], align: str | None = None) -> list[str]:
    align = align or "l" + "r" * (len(head) - 1)
    sep = ["---:" if a == "r" else "---" for a in align]
    out = ["| " + " | ".join(head) + " |", "| " + " | ".join(sep) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out + [""]


def line_name(line: str, r: int) -> str:
    return f"{line} {r}"


class Book:
    def __init__(self, d, main: str = "qwen15") -> None:
        self.d, self.main = d, main
        self.md: list[str] = []

    # ---------------------------------------------------------------- helpers
    def run(self, ds, line, r, model=None, seed=0):
        return self.d.runs.get((ds, model or self.main, seed, line, r))

    def test(self, a: tuple, b: tuple):
        if a not in self.d.runs or b not in self.d.runs:
            return None
        return self.d.test(a, b, "results.md")

    def k(self, ds, line, r, model=None, seed=0) -> tuple:
        return (ds, model or self.main, seed, line, r)

    def shown(self, key_: tuple) -> bool:
        """A row is shown when it is committed, when a table of the paper waits for it, or when
        its line has another round committed; a line never run for that set is left out."""
        return (key_ in self.d.runs or key_ in self.d.missing
                or any(k_[:4] == key_[:4] for k_ in self.d.runs))

    def cmp_cells(self, a: tuple, b: tuple, ts: bool = False) -> list[str]:
        """Δ (b less a), only b, only a, p; with TS Δ and TS p when asked."""
        t = self.test(a, b)
        if t is None:
            return ["--"] * (6 if ts else 4)
        out = [sgn(t["d"]), t["fixed"], t["broke"], ov.p_text(t["pexact"])]
        if ts:
            out += [sgn(t.get("dts")), ov.p_text(t["tspexact"]) if "tspexact" in t else "--"]
        return out

    def levels(self, ds):
        return LEVELS.get(ds, SPIDER_LEVELS)

    def h(self, text: str, level: int = 2) -> None:
        self.md += ["#" * level + " " + text, ""]

    def p(self, text: str) -> None:
        self.md += [text, ""]

    # ---------------------------------------------------------------- sections
    def head(self) -> None:
        self.md += [
            "# Kết quả nghiên cứu FedExec-SQL", "",
            "Sinh bởi `tools/results_book.py` khi chạy `make numbers`, từ các evaluation và audit đã commit "
            "trong `fedicl-sql/`. Không sửa tay. Số giống hệt số của bài (cùng hàm nạp dữ liệu); result commit "
            "của từng row ở `generated/numbers.md` và ở mục 12.", "",
            "Mặc định, trừ khi bảng ghi khác: model Qwen2.5-Coder-1.5B-Instruct, training seed 0, partition "
            "Dirichlet alpha 0.1 với 5 client, greedy decoding. Round là tổng số round (warm-up cộng preference); "
            "centralized và local SFT tính theo epoch. BIRD là BIRD dev (1,534 câu hỏi), Spider là Spider test "
            "(2,147).", "",
            "Cột: EX và các mức độ khó (%); TS là test-suite accuracy (chỉ khi đã chấm: suite chính thức trên Spider dev, "
            "Spider-Syn, Spider-Realistic; suite sinh riêng, chỉ để trong notes, trên BIRD dev và Spider test); Err là execution error "
            "(gồm output bị cắt); Wrong là incorrect result; Δ là chênh lệch EX theo điểm; Chỉ b, Chỉ a là số câu "
            "chỉ một trong hai dòng đúng; p là exact McNemar hai phía, chưa hiệu chỉnh Holm (bài chỉ in p ở "
            "Table S5). `--` là chưa có.", "",
            "Mục lục: 1 Các line; 2 Setup; 3 Kết quả chính; 4 Theo round; 5 Component; 6 Partition; 7 Model; "
            "8 Spider dev và biến thể; 9 Training seed; 10 Label và pair theo client; 11 Số đếm và chi phí; "
            "12 Mọi row đầy đủ; 13 Mọi so sánh đã test.", "",
        ]

    def lines(self) -> None:
        self.h("1. Các line")
        seen: dict = {}
        for (ds, model, seed, line, r) in self.d.runs:
            seen.setdefault(line, set()).add(SET_NAME[ds] if model == self.main else f"{SET_NAME[ds]} ({MODEL_NAME.get(model, model)})")
        rows = []
        for line in sorted(seen, key=lambda x: (ORDER.get(x, 999), x)):
            group, desc = LINES.get(line, ("Khác", ""))
            rows.append([f"`{line}`", group, desc, "; ".join(sorted(seen[line]))])
        self.md += table(["Line", "Nhóm", "Là gì", "Đã evaluate trên"], rows, "llll")

    def setup(self, facts: dict, settings: Path) -> None:
        self.h("2. Setup")
        self.h("2.1 Client split", 3)
        splits: dict = {}
        for name, (v, _) in facts.items():
            if name.startswith("split."):
                tag, key_ = name[len("split."):].rsplit(".", 1)
                splits.setdefault(tag, {})[key_] = plain(v)
        cols = sorted({c for s in splits.values() for c in s})
        self.md += table(["Split"] + cols, [[t] + [s.get(c, "") for c in cols] for t, s in sorted(splits.items())])
        self.h("2.2 Setting", 3)
        if settings.exists():
            body = [ln for ln in settings.read_text(encoding="utf-8").splitlines() if ln.startswith("|")][2:]
            rows = []
            for ln in body:
                cells = [c.strip() for c in ln.strip("|").split("|")]
                if len(cells) >= 5:
                    rows.append([cells[0], cells[1], cells[3], cells[4]])
            self.md += table(["Nhóm", "Setting", "Giá trị", "Nguồn"], rows, "llll")
        else:
            self.p("`generated/settings.md` chưa có: chạy `make numbers`.")

    def main_rows(self) -> None:
        self.h("3. Kết quả chính sau 4 round")
        self.p("Δ, Chỉ b, Chỉ a và p so với FedAvg SFT sau 4 round.")
        for ds in ("bird", "spider"):
            self.h(SET_NAME[ds], 3)
            fed = self.k(ds, "fedavg", 4)
            rows_ = [("No training", "base", 0)] + [(f"Local SFT, client {c}", f"local{c}", 3) for c in range(1, 6)] + [
                ("Centralized SFT", "central", 3), ("FedAvg SFT", "fedavg", 4), ("FedProx SFT", "fedprox", 4),
                ("FedDPO", "feddpo", 4), ("FedExec-SQL", "k2", 4)]
            lv = self.levels(ds)
            head = ["Row", "EX"] + [n for n, _ in lv] + ["TS", "Err", "Wrong", "Δ", "Chỉ b", "Chỉ a", "p"]
            out = []
            for name, line, r in rows_:
                x = self.run(ds, line, r)
                if not self.shown(self.k(ds, line, r)):
                    continue
                if x is None:
                    out.append([name] + ["--"] * (len(head) - 1))
                    continue
                cmp = ["", "", "", ""] if line == "fedavg" else self.cmp_cells(fed, self.k(ds, line, r))
                out.append([name, f2(x["ex"])] + [f2(x.get(k_)) for _, k_ in lv] + [f2(x.get("ts")), x["err"], x["wr"]] + cmp)
            self.md += table(head, out)

    def by_round(self) -> None:
        self.h("4. Theo round")
        self.p("EX của mọi line theo round, cho từng evaluation set, model và training seed.")
        combos = sorted({(ds, m, s) for (ds, m, s, _, _) in self.d.runs},
                        key=lambda c: (c[1] != self.main, SET_ORDER.index(c[0]), c[1], c[2]))
        for ds, m, s in combos:
            got = {(line, r): x for (ds_, m_, s_, line, r), x in self.d.runs.items() if (ds_, m_, s_) == (ds, m, s)}
            rounds = sorted({r for _, r in got})
            lines_ = sorted({line for line, _ in got}, key=lambda x: (ORDER.get(x, 999), x))
            title = SET_NAME[ds] + ("" if m == self.main else f", {MODEL_NAME.get(m, m)}") + ("" if s == 0 else f", seed {s}")
            self.h(title, 3)
            self.md += table(["Line"] + [str(r) for r in rounds],
                             [[f"`{line}`"] + [f2(got[(line, r)]["ex"]) if (line, r) in got else "" for r in rounds]
                              for line in lines_])

    def components(self) -> None:
        self.h("5. Component (ablation)")
        self.p("Mỗi dòng bỏ hoặc thay một phần của method, so ở cùng tổng số round. Δ, Chỉ b, Chỉ a, p: dòng đó so với "
               "method (Δ âm là thấp hơn method).")
        groups = {4: ["fedavg", "fedavgp", "feddpo", "fixed", "nonll", "rft", "pooled", "k0", "k3"],
                  3: ["fedavg", "fedavgp", "feddpo", "rft", "k0", "k1", "fixed", "pooled", "reaggq", "reagge",
                      "nearest", "goldchosen", "wrfirst", "strict", "strictd"]}
        for ds in ("bird", "spider"):
            for r, lines_ in groups.items():
                me = self.k(ds, "k2", r)
                if me not in self.d.runs:
                    continue
                self.h(f"{SET_NAME[ds]}, sau {r} round", 3)
                x = self.d.runs[me]
                out = [["`k2` (method)", f2(x["ex"]), f2(x.get("ts")), x["err"], x["wr"], "", "", "", ""]]
                for line in lines_:
                    y = self.run(ds, line, r)
                    if y is None:
                        if self.k(ds, line, r) in self.d.missing:
                            out.append([f"`{line}`"] + ["--"] * 8)
                        continue
                    out.append([f"`{line}`", f2(y["ex"]), f2(y.get("ts")), y["err"], y["wr"]]
                               + self.cmp_cells(me, self.k(ds, line, r)))
                self.md += table(["Line", "EX", "TS", "Err", "Wrong", "Δ", "Chỉ b", "Chỉ a", "p"], out)

    def partitions(self) -> None:
        self.h("6. Partition khác")
        self.p("FedAvg SFT và method sau 4 round trên từng partition của train set; Δ là method trừ FedAvg SFT.")
        names = [("", "alpha 0.1, 5 client"), ("_iid", "IID, 5 client"), ("_a05", "alpha 0.5, 5 client"),
                 ("_a05k10", "alpha 0.5, 10 client")]
        out = []
        for ds in ("bird", "spider"):
            for suf, name in names:
                a, b = self.k(ds, "fedavg" + suf, 4), self.k(ds, "k2" + suf, 4)
                if not (self.shown(a) or self.shown(b)):
                    continue
                xa, xb = self.d.runs.get(a), self.d.runs.get(b)
                out.append([SET_NAME[ds], name, f2(xa and xa["ex"]), f2(xb and xb["ex"])] + self.cmp_cells(a, b))
        self.md += table(["Evaluated on", "Partition", "FedAvg SFT", "Method", "Δ", "Chỉ b", "Chỉ a", "p"], out, "llrrrrrr")

    def models(self) -> None:
        self.h("7. Model khác")
        self.p("Spider test, sau 4 round; Δ là method trừ FedAvg SFT.")
        out = []
        for m, name in MODEL_NAME.items():
            xs = [self.run("spider", line, r, model=m) for line, r in (("base", 0), ("fedavg", 4), ("k2", 4))]
            out.append([name] + [f2(x and x["ex"]) for x in xs]
                       + self.cmp_cells(self.k("spider", "fedavg", 4, m), self.k("spider", "k2", 4, m)))
        self.md += table(["Model", "No training", "FedAvg SFT", "Method", "Δ", "Chỉ b", "Chỉ a", "p"], out)

    def variants(self) -> None:
        self.h("8. Spider dev và biến thể, EX và TS")
        self.p("Model train trên Spider, sau 4 round. Δ là method trừ FedAvg SFT; TS: suite sinh riêng trên Spider test (notes), "
               "suite chính thức trên các set còn lại; Spider-DK chưa có suite.")
        out = []
        for ds in ("spider", "spiderdev", "syn", "realistic", "dk"):
            a, b = self.k(ds, "fedavg", 4), self.k(ds, "k2", 4)
            xa, xb, xk0 = self.d.runs.get(a), self.d.runs.get(b), self.run(ds, "k0", 4)
            t = self.cmp_cells(a, b, ts=True)
            out.append([SET_NAME[ds], f2(xa and xa["ex"]), f2(xb and xb["ex"]), t[0], t[3],
                        f2(xa and xa.get("ts")), f2(xb and xb.get("ts")), t[4], t[5],
                        f2(xk0 and xk0["ex"]), f2(xk0 and xk0.get("ts"))])
        self.md += table(["Set", "EX FedAvg SFT", "EX method", "Δ EX", "p EX", "TS FedAvg SFT", "TS method", "Δ TS",
                          "p TS", "EX k0", "TS k0"], out)

    def seeds(self) -> None:
        self.h("9. Training seed")
        self.p("BIRD dev, sau 4 round; Δ là method trừ FedAvg SFT của cùng seed.")
        out = []
        for s in sorted({k_[2] for k_ in self.d.runs if k_[0] == "bird" and k_[1] == self.main}):
            a, b = self.k("bird", "fedavg", 4, seed=s), self.k("bird", "k2", 4, seed=s)
            xa, xb = self.d.runs.get(a), self.d.runs.get(b)
            out.append([str(s), f2(xa and xa["ex"]), f2(xb and xb["ex"])] + self.cmp_cells(a, b))
        self.md += table(["Seed", "FedAvg SFT", "Method", "Δ", "Chỉ b", "Chỉ a", "p"], out)

    def clients(self, stats: dict) -> None:
        self.h("10. Label và pair theo client")
        self.p("Sample của labeling step: từ model lúc bắt đầu preference round (Start), sau một preference round (After) "
               "và, trên BIRD, sau một round không có preference term (No pref.). Yield pairs: câu hỏi có cả sample "
               "correct và incorrect, trừ câu hỏi trên database không có row.")

        def share(s, k_):
            return f"{100 * s[k_] / s['samples']:.1f}" if s else ""
        for ds, name in (("bird", "BIRD train"), ("spider", "Spider train")):
            cl = sorted(c for d_, w, c in stats if d_ == ds and w == "start")
            if not cl:
                continue
            self.h(name, 3)
            out = []
            for c in cl:
                s1, s2, s3 = stats[(ds, "start", c)], stats.get((ds, "pref", c)), stats.get((ds, "rft", c))

                def paired(s):
                    return s["questions_mixed"] - s.get("questions_empty_database_by_kind", {}).get("mixed", 0)
                out.append([str(c), f"{s1['questions']:,}", f"{s1['questions_empty_database']:,}",
                            f"{paired(s1):,}", f"{s1['pairs']:,}",
                            f"{paired(s2):,}" if s2 else "", f"{s2['pairs']:,}" if s2 else "",
                            share(s1, "samples_correct"), share(s2, "samples_correct"), share(s3, "samples_correct"),
                            share(s1, "samples_exec_error"), share(s2, "samples_exec_error"), share(s3, "samples_exec_error")])
            self.md += table(["Client", "Questions", "Không có row", "Yield pairs 1", "Pairs 1", "Yield pairs 2", "Pairs 2",
                              "Correct % Start", "After", "No pref.", "Err % Start", "After", "No pref."], out)

    def facts(self, facts: dict) -> None:
        self.h("11. Số đếm và chi phí")
        self.p("Mọi `\\fact` của bài, theo nhóm; tên là tên macro. Client split ở mục 2.1.")
        groups: dict = {}
        for name, (v, src) in facts.items():
            g = name.split(".", 1)[0]
            if g in ("split", "model", "test"):
                continue
            groups.setdefault(g, []).append((name, plain(v), src))
        for g in sorted(groups, key=lambda x: (list(FACT_GROUPS).index(x) if x in FACT_GROUPS else 99, x)):
            self.h(f"{g}: {FACT_GROUPS.get(g, '')}".rstrip(": "), 3)
            self.md += table(["Tên", "Giá trị", "Nguồn"], [[f"`{n}`", v, src] for n, v, src in sorted(groups[g])], "lrl")

    def catalog(self) -> None:
        self.h("12. Mọi row đầy đủ")
        combos = sorted({(ds, m, s) for (ds, m, s, _, _) in self.d.runs},
                        key=lambda c: (c[1] != self.main, SET_ORDER.index(c[0]), c[1], c[2]))
        for ds, m, s in combos:
            keys = sorted((k_ for k_ in self.d.runs if k_[:3] == (ds, m, s)), key=lambda k_: (ORDER.get(k_[3], 999), k_[3], k_[4]))
            title = SET_NAME[ds] + ("" if m == self.main else f", {MODEL_NAME.get(m, m)}") + ("" if s == 0 else f", seed {s}")
            self.h(title, 3)
            lv = self.levels(ds)
            out = []
            for k_ in keys:
                x = self.d.runs[k_]
                out.append([f"`{k_[3]}`", k_[4], f2(x["ex"])] + [f2(x.get(c)) for _, c in lv]
                           + [f2(x.get("ts")), x["err"], x["cut"], x["wr"], x["sha"]])
            self.md += table(["Line", "Round", "EX"] + [n for n, _ in lv] + ["TS", "Err", "Bị cắt", "Wrong", "Result"], out,
                             "lr" + "r" * (len(lv) + 5) + "l")

    def all_tests(self) -> None:
        self.h("13. Mọi so sánh đã test")
        self.p("b so với a, cùng set, model và seed. Gồm: mọi line so với FedAvg SFT ở cùng round, các cặp của bài, và các "
               "cặp của `overview_results.TESTS`.")
        for (ds, m, s, line, r) in list(self.d.runs):
            if line not in ("fedavg", "base", "central") and not line.startswith("local"):
                self.test((ds, m, s, "fedavg", r), (ds, m, s, line, r))
        combos = {(ds, m, s) for (ds, m, s, _, _) in self.d.runs}
        for ds, la, ra, lb, rb in ov.TESTS:
            for d_, m, s in combos:
                if d_ == ds:
                    self.test((ds, m, s, la, ra), (ds, m, s, lb, rb))
        pairs = sorted(self.d._tests, key=lambda p: (SET_ORDER.index(p[0][0]), p[0][1] != self.main, p[0][1], p[0][2],
                                                     ORDER.get(p[1][3], 999), p[1][4], ORDER.get(p[0][3], 999), p[0][4]))
        for ds in SET_ORDER:
            sub = [p for p in pairs if p[0][0] == ds]
            if not sub:
                continue
            self.h(SET_NAME[ds], 3)
            out = []
            for a, b in sub:
                t = self.d._tests[(a, b)]
                ms = ("" if a[1] == self.main else MODEL_NAME.get(a[1], a[1])) + ("" if a[2] == 0 else f" seed {a[2]}")
                out.append([ms.strip(), line_name(a[3], a[4]), line_name(b[3], b[4]), sgn(t["d"]), t["fixed"], t["broke"],
                            ov.p_text(t["pexact"]), sgn(t.get("dts")) if "dts" in t else "",
                            ov.p_text(t["tspexact"]) if "tspexact" in t else ""])
            self.md += table(["Model, seed", "a", "b", "Δ EX", "Chỉ b", "Chỉ a", "p", "Δ TS", "p TS"], out, "lllrrrrrr")


def write(d, facts: dict, client_stats: dict, out: Path, settings: Path) -> None:
    b = Book(d)
    b.head()
    b.lines()
    b.setup(facts, settings)
    b.main_rows()
    b.by_round()
    b.components()
    b.partitions()
    b.models()
    b.variants()
    b.seeds()
    b.clients(client_stats)
    b.facts(facts)
    b.catalog()
    b.all_tests()
    out.write_text("\n".join(b.md).rstrip() + "\n", encoding="utf-8")
