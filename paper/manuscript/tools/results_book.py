"""Write generated/results.md: the results of the paper in one file, for reading and for
writing the paper.

Called by tools/paper_numbers.py at the end of its run (`make numbers`), with the data it has
loaded and the facts it has computed, so a value here and the same value in the paper are one
value. It holds what the paper uses, in the main text or the Supplementary Materials: the rows
its tables, figures and text read (and those they wait for), the comparisons they quote, the
counts and costs of its \\fact macros and the settings of generated/settings.md. Pilot rows that
the paper does not use stay in LAB_LOG.md and overview.html.
"""
from __future__ import annotations

from pathlib import Path

import overview_results as ov

# line -> (group, description), for the lines the paper uses. Order is the order of the tables.
LINES = {
    "base": ("Baseline", "Pretrained model, không train"),
    **{f"local{c}": ("Baseline", f"Local SFT ở client {c}, không federated (epoch)") for c in range(1, 6)},
    "central": ("Baseline", "Centralized SFT trên dữ liệu gộp của các client (epoch)"),
    "fedavg": ("Baseline", "FedAvg SFT"),
    "fedprox": ("Baseline", "FedProx SFT, mu 0.01"),
    "feddpo": ("Baseline", "FedDPO: DPO term, không NLL term, pair và reference của preference round đầu giữ cố định. "
               "Round 3 của nó cũng là method không có NLL term sau một preference round"),
    "k2": ("Method", "FedExec-SQL: 2 warm-up round (FedAvg SFT), rồi preference round"),
    "k0": ("Component", "Method không warm-up round: mọi round là preference round, từ pretrained model"),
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


def where_text(places) -> str:
    return "; ".join(sorted(set(places)))


class Book:
    def __init__(self, d, main: str = "qwen15") -> None:
        self.d, self.main = d, main
        # what the paper uses, taken before this file computes anything of its own
        self.where = {k_: list(v) for k_, v in d.used_runs.items()}
        for k_, v in d.missing.items():
            self.where.setdefault(k_, []).extend(v)
        self.rows = {k_: d.runs[k_] for k_ in self.where if k_ in d.runs}
        self.tests = {p: list(v) for p, v in d.used_tests.items()}
        self.md: list[str] = []

    # ---------------------------------------------------------------- helpers
    def k(self, ds, line, r, model=None, seed=0) -> tuple:
        return (ds, model or self.main, seed, line, r)

    def used(self, key_: tuple) -> bool:
        return key_ in self.where

    def run(self, key_: tuple):
        return self.rows.get(key_)

    def cmp_cells(self, a: tuple, b: tuple, ts: bool = False) -> list[str]:
        """Δ (b less a), only b, only a, p; with TS Δ and TS p when asked."""
        t = self.d.test(a, b, "results.md") if a in self.d.runs and b in self.d.runs else None
        if t is None:
            return ["--"] * (6 if ts else 4)
        out = [sgn(t["d"]), t["fixed"], t["broke"], ov.p_text(t["pexact"])]
        if ts:
            out += [sgn(t.get("dts")), ov.p_text(t["tspexact"]) if "tspexact" in t else "--"]
        return out

    def levels(self, ds):
        return LEVELS.get(ds, SPIDER_LEVELS)

    def combos(self) -> list[tuple]:
        return sorted({k_[:3] for k_ in self.where},
                      key=lambda c: (c[1] != self.main, SET_ORDER.index(c[0]), c[1], c[2]))

    def title(self, ds, m, s) -> str:
        return SET_NAME[ds] + ("" if m == self.main else f", {MODEL_NAME.get(m, m)}") + ("" if s == 0 else f", seed {s}")

    def h(self, text: str, level: int = 2) -> None:
        self.md += ["#" * level + " " + text, ""]

    def p(self, text: str) -> None:
        self.md += [text, ""]


    # ---------------------------------------------------------------- summary
    def summary(self, facts: dict, settings: Path) -> None:
        """Section 0: the method in a few lines and the main findings, each sentence a template
        whose values come from the data, with its claim ids (CLAIMS.md) and the section of this
        file that holds the detail. A finding whose row is not committed prints --."""
        runs = self.d.runs
        st = {}
        if settings.exists():
            for ln in settings.read_text(encoding="utf-8").splitlines()[4:]:
                c = [x.strip() for x in ln.strip("|").split("|")]
                if len(c) >= 4:
                    st[c[1]] = c[3]

        def x(ds, line, r, m=None, field="ex"):
            v = runs.get(self.k(ds, line, r, m))
            return None if v is None else v.get(field)

        def v2(ds, line, r, m=None, field="ex"):
            return f2(x(ds, line, r, m, field))

        def dd(ds, la, ra, lb, rb, m=None, field="ex"):
            a, b = x(ds, la, ra, m, field), x(ds, lb, rb, m, field)
            return "--" if a is None or b is None else f"{b - a:+.2f}"

        def fa(name):
            v = facts.get(name)
            return "--" if v is None else f"{v[0]:,}" if isinstance(v[0], int) else plain(v[0])

        def rng(vals):
            vals = [v for v in vals if v is not None]
            return "--" if not vals else f"{min(vals):+.2f} đến {max(vals):+.2f}"
        out = []

        def say(text, refs):
            out.append(f"- {text} ({refs}).")

        # method
        self.h("0. Tóm tắt")
        self.h("Method", 3)
        self.md += [
            f"- Warm-up round ({st.get('Warm-up rounds', '--')}): FedAvg SFT, mỗi client train NLL trên gold SQL, server "
            "average adapter theo số câu hỏi.",
            f"- Preference round ({st.get('Preference rounds', '--')}): mỗi client sample {st.get('Samples per question', '--')} "
            f"query cho mỗi câu hỏi từ global model của round (temperature {st.get('Temperature', '--')}), execute sample và "
            "gold SQL trên database của mình. Sample cùng kết quả với gold SQL là correct; còn lại là incorrect "
            "(execution error hoặc incorrect result).",
            f"- Câu hỏi có cả sample correct và incorrect cho {st.get('Pairs per question', '--')} pair. Loss local: DPO term "
            f"(beta {st.get('beta of the preference term', '--')}, reference là global model của round) cộng NLL term trên "
            f"sample correct (lambda {st.get('Weight lambda of the NLL term', '--')}).",
            "- Server average adapter theo số pair. Client chỉ upload adapter và số pair, như FedAvg SFT; sample, label và "
            "pair ở lại client.",
            f"- Setup mặc định: {st.get('Model', '--')}, LoRA rank {st.get('Rank', '--')}, 5 client non-IID (alpha 0.1), "
            f"{st.get('Total rounds', '--')} round. So sánh luôn ở cùng tổng số round.",
            ""]

        # findings
        self.h("Phát hiện chính", 3)
        self.p("Mỗi dòng: kết quả, claim id trong `CLAIMS.md` (nơi ghi giới hạn của claim), mục có số chi tiết. Δ tính "
               "theo điểm EX.")
        say(f"Method cao hơn FedAvg SFT sau cùng 4 round: BIRD dev {v2('bird', 'k2', 4)} so với {v2('bird', 'fedavg', 4)} "
            f"({dd('bird', 'fedavg', 4, 'k2', 4)}), Spider test {v2('spider', 'k2', 4)} so với {v2('spider', 'fedavg', 4)} "
            f"({dd('spider', 'fedavg', 4, 'k2', 4)})", "A1; mục 3")
        local = [x("bird", f"local{c}", 3) for c in range(1, 6)]
        local_max = f2(max(v for v in local if v is not None)) if any(v is not None for v in local) else "--"
        say(f"Method cũng cao hơn centralized SFT trên dữ liệu gộp ({dd('bird', 'central', 3, 'k2', 4)} BIRD, "
            f"{dd('spider', 'central', 3, 'k2', 4)} Spider), FedDPO ({dd('bird', 'feddpo', 4, 'k2', 4)}, "
            f"{dd('spider', 'feddpo', 4, 'k2', 4)}) và FedProx SFT trên BIRD ({dd('bird', 'fedprox', 4, 'k2', 4)}). Không "
            f"client nào tự train (local SFT) đạt FedAvg SFT: cao nhất {local_max} so với {v2('bird', 'fedavg', 4)}",
            "A5, A6, A7; mục 3")
        lv_txt = []
        for ds in ("bird", "spider"):
            gains = [(name, x(ds, "k2", 4, field=k_), x(ds, "fedavg", 4, field=k_)) for name, k_ in self.levels(ds)]
            gains = [(name, b - a) for name, b, a in gains if a is not None and b is not None]
            if gains:
                allp = all(g > 0 for _, g in gains)
                top = max(gains, key=lambda g: g[1])
                lv_txt.append(f"{SET_NAME[ds]} {'ở mọi mức' if allp else 'không ở mọi mức'} "
                              f"({', '.join(f'{n} {g:+.2f}' for n, g in gains)}; lớn nhất ở {top[0]})")
        say("Gain theo mức độ khó: " + "; ".join(lv_txt), "A3; mục 3")
        rnd = []
        for ds in ("bird", "spider"):
            fr = sorted((r, v["ex"]) for (d_, m, s, line, r), v in runs.items()
                        if (d_, m, s, line) == (ds, self.main, 0, "fedavg"))
            if fr:
                best_r, best = max(fr, key=lambda t: (t[1], -t[0]))
                later = [v for r, v in fr if r > best_r]
                flat = all(v <= best for v in later)
                rnd.append(f"{SET_NAME[ds]}: FedAvg SFT cao nhất {best:.2f} ở round {best_r}"
                           + (f" và không tăng ở các round sau (tới round {fr[-1][0]})" if later and flat else "")
                           + f"; một preference round từ FedAvg SFT round 2 thêm {dd(ds, 'fedavg', 2, 'k2', 3)}, một SFT "
                           f"round nữa thêm {dd(ds, 'fedavg', 2, 'fedavg', 3)}")
        say("Thêm round SFT không bắt kịp. " + ". ".join(rnd), "A2, A4; mục 4")
        say(f"Execution error sau 4 round, FedAvg SFT so với method: BIRD {v2('bird', 'fedavg', 4, field='err')[:-3]} so với "
            f"{v2('bird', 'k2', 4, field='err')[:-3]}, Spider {v2('spider', 'fedavg', 4, field='err')[:-3]} so với "
            f"{v2('spider', 'k2', 4, field='err')[:-3]}. Incorrect result: BIRD {v2('bird', 'fedavg', 4, field='wr')[:-3]} "
            f"so với {v2('bird', 'k2', 4, field='wr')[:-3]}, Spider {v2('spider', 'fedavg', 4, field='wr')[:-3]} so với "
            f"{v2('spider', 'k2', 4, field='wr')[:-3]}. Trong các execution error của FedAvg SFT trên BIRD, method trả "
            f"correct {fa('moved.bird.error.correct')}, incorrect result {fa('moved.bird.error.wrong')}, còn lỗi "
            f"{fa('moved.bird.error.error')}", "C1, C2, C5; mục 3, mục 11 `moved`")
        say(f"Label ở client tốt lên giữa hai preference round, ở mọi client: tỷ lệ sample correct tăng "
            f"{fa('clients.bird.correct_gain_min')} đến {fa('clients.bird.correct_gain_max')} điểm (BIRD), "
            f"{fa('clients.spider.correct_gain_min')} đến {fa('clients.spider.correct_gain_max')} (Spider); tỷ lệ execution "
            f"error giảm {fa('clients.bird.error_fall_min')} đến {fa('clients.bird.error_fall_max')} và "
            f"{fa('clients.spider.error_fall_min')} đến {fa('clients.spider.error_fall_max')}", "C6; mục 10")
        say(f"Training setting của preference round không giải thích gain: so với FedAvg SFT train với setting đó, method "
            f"vẫn {dd('bird', 'fedavgp', 4, 'k2', 4)} (BIRD) và {dd('spider', 'fedavgp', 4, 'k2', 4)} (Spider) sau 4 round",
            "B9; mục 5")
        say(f"Warm-up round: sample từ pretrained model để {fa('warmup.bird.k0.no_correct')} câu hỏi BIRD không có sample "
            f"correct nào (không ghép được pair), sau 2 warm-up round còn {fa('warmup.bird.k2.no_correct')}. Bỏ warm-up "
            f"round: BIRD dev {dd('bird', 'k2', 4, 'k0', 4)}; Spider test EX {v2('spider', 'k0', 4)} so với "
            f"{v2('spider', 'k2', 4)}, TS trên Spider dev {dd('spiderdev', 'k2', 4, 'k0', 4, field='ts')}",
            "B5; mục 5, mục 8")
        start_below = (x("spider", "feddpo", 3) is not None and x("spider", "fedavg", 2) is not None
                       and x("spider", "feddpo", 3) < x("spider", "fedavg", 2))
        say(f"Hai term của loss. Bỏ preference term (chỉ NLL trên sample correct): BIRD {dd('bird', 'k2', 4, 'rft', 4)}, "
            f"execution error {v2('bird', 'rft', 4, field='err')[:-3]} so với {v2('bird', 'k2', 4, field='err')[:-3]}. Bỏ "
            f"NLL term, sau một preference round: Spider {v2('spider', 'feddpo', 3)} so với {v2('spider', 'k2', 3)}"
            + (f", dưới điểm xuất phát FedAvg SFT round 2 ({v2('spider', 'fedavg', 2)})" if start_below else "")
            + f"; BIRD {dd('bird', 'k2', 3, 'feddpo', 3)}. Bản không NLL term sau 4 round: BIRD "
            f"{v2('bird', 'nonll', 4)}, Spider {v2('spider', 'nonll', 4)}", "B3, B4; mục 5")
        say(f"Làm mới pair và reference mỗi round: giữ pair và reference của preference round đầu thì BIRD "
            f"{dd('bird', 'k2', 4, 'fixed', 4)}, Spider {dd('spider', 'k2', 4, 'fixed', 4)}. Preference round thứ hai thêm "
            f"{dd('bird', 'k2', 3, 'k2', 4)} (BIRD) và {dd('spider', 'k2', 3, 'k2', 4)} (Spider)", "B1, B2; mục 4, mục 5")
        say(f"Aggregation: đổi trọng số average sang theo số câu hỏi hoặc bằng nhau dịch EX tối đa "
            f"{fa('weights.bird.ex_max')} (BIRD) và {fa('weights.spider.ex_max')} (Spider). Preference round ở một site "
            f"(không aggregation): Spider {v2('spider', 'pooled', 4)} so với {v2('spider', 'k2', 4)} federated, BIRD "
            f"{v2('bird', 'pooled', 4)} so với {v2('bird', 'k2', 4)}",
            "B6, B7, C7; mục 5, mục 10")
        parts = []
        for suf, name in (("_iid", "IID"), ("_a05", "alpha 0.5, 5 client"), ("_a05k10", "alpha 0.5, 10 client")):
            parts.append(f"{name} {dd('bird', 'fedavg' + suf, 4, 'k2' + suf, 4)}")
        say("Gain so với FedAvg SFT trên partition khác của BIRD: " + ", ".join(parts), "D3; mục 6")
        say(f"Gain trên model khác (Spider test): Qwen2.5-Coder-0.5B {dd('spider', 'fedavg', 4, 'k2', 4, m='qwen05')}, "
            f"DeepSeek-Coder-1.3B {dd('spider', 'fedavg', 4, 'k2', 4, m='dsc13')}", "D1, D2; mục 7")
        exg = [None if x(ds, "k2", 4) is None or x(ds, "fedavg", 4) is None else x(ds, "k2", 4) - x(ds, "fedavg", 4)
               for ds in ("spiderdev", "syn", "realistic", "dk")]
        tsg = [None if x(ds, "k2", 4, field="ts") is None or x(ds, "fedavg", 4, field="ts") is None
               else x(ds, "k2", 4, field="ts") - x(ds, "fedavg", 4, field="ts") for ds in ("spiderdev", "syn", "realistic")]
        say(f"Gain trên Spider dev và ba biến thể: EX {rng(exg)} trên cả bốn set, TS {rng(tsg)} trên ba set có suite",
            "D4; mục 8")
        say(f"Chi phí: communication không đổi, cùng một adapter {fa('cost.bird.adapter_mb')} MB mỗi client mỗi round ở cả "
            f"hai loại round. GPU time của 4 round: {fa('cost.bird.k2.gpu_total')} so với {fa('cost.bird.fedavg4.gpu_total')} "
            f"phút trên BIRD (+{fa('cost.bird.k2.gpu_extra_pct')}%), {fa('cost.spider.k2.gpu_total')} so với "
            f"{fa('cost.spider.fedavg4.gpu_total')} trên Spider (+{fa('cost.spider.k2.gpu_extra_pct')}%); thời gian label "
            "trên CPU báo riêng", "E1, E2; mục 11 `cost`")
        self.md += out + [""]

        # waiting rows
        self.h("Còn chờ", 3)
        wait: dict = {}
        for k_ in self.where:
            if k_ not in runs:
                ds, m, s, line, r = k_
                wait.setdefault((line, r, m, s), []).append(SET_NAME[ds])
        for s_ in (1, 2):
            for line in ("fedavg", "k2"):
                if self.k("bird", line, 4, seed=s_) not in runs:
                    wait.setdefault((line, 4, self.main, s_), []).append("BIRD dev")
        if wait:
            self.md += [f"- `{line}` sau {r} round" + ("" if m == self.main else f", {MODEL_NAME.get(m, m)}")
                        + ("" if s == 0 else f", seed {s}") + f": {', '.join(sorted(set(v)))}"
                        for (line, r, m, s), v in sorted(wait.items(), key=lambda t: (t[0][3], ORDER.get(t[0][0], 999), t[0][1]))]
            self.md += ["", "Khi một row về: `make numbers` (file này và tab Kết quả tự cập nhật), rồi đọc lại claim của nó "
                        "trong `CLAIMS.md`.", ""]
        else:
            self.p("Không có row nào chờ.")

    # ---------------------------------------------------------------- sections
    def head(self) -> None:
        self.md += [
            "# Kết quả của bài FedExec-SQL", "",
            "Sinh bởi `tools/results_book.py` khi chạy `make numbers`, từ các evaluation và audit đã commit "
            "trong `fedicl-sql/`. Không sửa tay. Số giống hệt số của bài (cùng hàm nạp dữ liệu).", "",
            "Phạm vi: những gì bài dùng, ở main text hoặc Supplementary: row mà bảng, hình và văn đọc (kể cả row "
            "còn chờ), so sánh bài nêu, số đếm và chi phí của các `\\fact`, setting. Pilot không vào bài nằm ở "
            "`paper/notes/LAB_LOG.md` và `overview.html`.", "",
            "Mặc định, trừ khi bảng ghi khác: model Qwen2.5-Coder-1.5B-Instruct, training seed 0, partition "
            "Dirichlet alpha 0.1 với 5 client, greedy decoding. Round là tổng số round (warm-up cộng preference); "
            "centralized và local SFT tính theo epoch. BIRD là BIRD dev (1,534 câu hỏi), Spider là Spider test "
            "(2,147).", "",
            "Cột: EX và các mức độ khó (%); TS là test-suite accuracy (suite chính thức trên Spider dev, "
            "Spider-Syn, Spider-Realistic; suite sinh riêng, chỉ để trong notes, trên BIRD dev và Spider test); "
            "Err là execution error (gồm output bị cắt); Wrong là incorrect result; Δ là chênh lệch EX theo điểm; "
            "Chỉ b, Chỉ a là số câu chỉ một trong hai dòng đúng; p là exact McNemar hai phía, chưa hiệu chỉnh Holm "
            "(bài chỉ in p ở bảng test của Supplementary). `--` là row bài cần nhưng chưa commit.", "",
            "Mục lục: 0 Tóm tắt; 1 Các line; 2 Setup; 3 Kết quả chính; 4 Theo round; 5 Component; 6 Partition; 7 Model; "
            "8 Spider dev và biến thể; 9 Training seed; 10 Label và pair theo client; 11 Số đếm và chi phí; "
            "12 Mọi row bài dùng; 13 Mọi so sánh bài dùng; 14 Execution filter lúc inference.", "",
        ]

    def lines(self) -> None:
        self.h("1. Các line")
        seen: dict = {}
        for (ds, model, seed, line, r) in self.where:
            seen.setdefault(line, set()).add(SET_NAME[ds] if model == self.main else f"{SET_NAME[ds]} ({MODEL_NAME.get(model, model)})")
        rows = []
        for line in sorted(seen, key=lambda x: (ORDER.get(x, 999), x)):
            group, desc = LINES.get(line, ("Khác", ""))
            rows.append([f"`{line}`", group, desc, "; ".join(sorted(seen[line]))])
        self.md += table(["Line", "Nhóm", "Là gì", "Bài dùng trên"], rows, "llll")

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
                key_ = self.k(ds, line, r)
                if not self.used(key_):
                    continue
                x = self.run(key_)
                if x is None:
                    out.append([name] + ["--"] * (len(head) - 1))
                    continue
                cmp = ["", "", "", ""] if line == "fedavg" else self.cmp_cells(fed, key_)
                out.append([name, f2(x["ex"])] + [f2(x.get(k_)) for _, k_ in lv] + [f2(x.get("ts")), x["err"], x["wr"]] + cmp)
            self.md += table(head, out)

    def by_round(self) -> None:
        self.h("4. Theo round")
        self.p("EX theo round của các row bài dùng, cho từng evaluation set, model và training seed.")
        for ds, m, s in self.combos():
            keys = [k_ for k_ in self.where if k_[:3] == (ds, m, s)]
            rounds = sorted({k_[4] for k_ in keys})
            lines_ = sorted({k_[3] for k_ in keys}, key=lambda x: (ORDER.get(x, 999), x))
            self.h(self.title(ds, m, s), 3)

            def cell(line, r):
                key_ = (ds, m, s, line, r)
                if key_ not in self.where:
                    return ""
                x = self.run(key_)
                return f2(x["ex"]) if x else "--"
            self.md += table(["Line"] + [str(r) for r in rounds],
                             [[f"`{line}`"] + [cell(line, r) for r in rounds] for line in lines_])

    def components(self) -> None:
        self.h("5. Component (ablation)")
        self.p("Mỗi dòng bỏ hoặc thay một phần của method, so ở cùng tổng số round. Δ, Chỉ b, Chỉ a, p: dòng đó so với "
               "method (Δ âm là thấp hơn method).")
        lines_ = ["fedavg", "fedavgp", "feddpo", "fixed", "nonll", "rft", "pooled", "k0", "k3", "reaggq", "reagge"]
        for ds in ("bird", "spider"):
            for r in (4, 3):
                me = self.k(ds, "k2", r)
                if me not in self.rows:
                    continue
                out = []
                for line in lines_:
                    key_ = self.k(ds, line, r)
                    if not self.used(key_):
                        continue
                    y = self.run(key_)
                    if y is None:
                        out.append([f"`{line}`"] + ["--"] * 8)
                        continue
                    out.append([f"`{line}`", f2(y["ex"]), f2(y.get("ts")), y["err"], y["wr"]] + self.cmp_cells(me, key_))
                if not out:
                    continue
                self.h(f"{SET_NAME[ds]}, sau {r} round", 3)
                x = self.rows[me]
                out.insert(0, ["`k2` (method)", f2(x["ex"]), f2(x.get("ts")), x["err"], x["wr"], "", "", "", ""])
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
                if not (self.used(a) and self.used(b)):
                    continue
                xa, xb = self.run(a), self.run(b)
                out.append([SET_NAME[ds], name, f2(xa and xa["ex"]), f2(xb and xb["ex"])] + self.cmp_cells(a, b))
        self.md += table(["Evaluated on", "Partition", "FedAvg SFT", "Method", "Δ", "Chỉ b", "Chỉ a", "p"], out, "llrrrrrr")

    def models(self) -> None:
        self.h("7. Model khác")
        self.p("Spider test, sau 4 round; Δ là method trừ FedAvg SFT.")
        out = []
        for m, name in MODEL_NAME.items():
            ks = [self.k("spider", line, r, model=m) for line, r in (("base", 0), ("fedavg", 4), ("k2", 4))]
            xs = [self.run(k_) for k_ in ks]
            out.append([name] + [f2(x and x["ex"]) for x in xs] + self.cmp_cells(ks[1], ks[2]))
        self.md += table(["Model", "No training", "FedAvg SFT", "Method", "Δ", "Chỉ b", "Chỉ a", "p"], out)

    def variants(self) -> None:
        self.h("8. Spider dev và biến thể, EX và TS")
        self.p("Model train trên Spider, sau 4 round. Δ là method trừ FedAvg SFT. TS: suite sinh riêng trên Spider test "
               "(notes), suite chính thức trên các set còn lại; Spider-DK chưa có suite.")
        out = []
        for ds in ("spider", "spiderdev", "syn", "realistic", "dk"):
            a, b, k0 = self.k(ds, "fedavg", 4), self.k(ds, "k2", 4), self.k(ds, "k0", 4)
            xa, xb, xk0 = self.run(a), self.run(b), self.run(k0)
            t = self.cmp_cells(a, b, ts=True)
            out.append([SET_NAME[ds], f2(xa and xa["ex"]), f2(xb and xb["ex"]), t[0], t[3],
                        f2(xa and xa.get("ts")), f2(xb and xb.get("ts")), t[4], t[5],
                        f2(xk0 and xk0["ex"]), f2(xk0 and xk0.get("ts"))])
        self.md += table(["Set", "EX FedAvg SFT", "EX method", "Δ EX", "p EX", "TS FedAvg SFT", "TS method", "Δ TS",
                          "p TS", "EX k0", "TS k0"], out)

    def seeds(self) -> None:
        self.h("9. Training seed")
        self.p("BIRD dev, sau 4 round; Δ là method trừ FedAvg SFT của cùng seed. Seed 1 và 2 vào một bảng của "
               "Supplementary khi commit.")
        out = []
        for s in (0, 1, 2):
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

        def paired(s):
            return s["questions_mixed"] - s.get("questions_empty_database_by_kind", {}).get("mixed", 0)
        for ds, name in (("bird", "BIRD train"), ("spider", "Spider train")):
            cl = sorted(c for d_, w, c in stats if d_ == ds and w == "start")
            if not cl:
                continue
            self.h(name, 3)
            out = []
            for c in cl:
                s1, s2, s3 = stats[(ds, "start", c)], stats.get((ds, "pref", c)), stats.get((ds, "rft", c))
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
        self.h("12. Mọi row bài dùng")
        self.p("Dùng ở: bảng, hình hoặc văn đọc row đó (tên bảng theo `tools/paper_numbers.py`).")
        for ds, m, s in self.combos():
            keys = sorted((k_ for k_ in self.where if k_[:3] == (ds, m, s)),
                          key=lambda k_: (ORDER.get(k_[3], 999), k_[3], k_[4]))
            self.h(self.title(ds, m, s), 3)
            lv = self.levels(ds)
            out = []
            for k_ in keys:
                x = self.run(k_)
                cells = ([f2(x["ex"])] + [f2(x.get(c)) for _, c in lv] + [f2(x.get("ts")), x["err"], x["cut"], x["wr"], x["sha"]]
                         if x else ["--"] * (len(lv) + 6))
                out.append([f"`{k_[3]}`", k_[4]] + cells + [where_text(self.where[k_])])
            self.md += table(["Line", "Round", "EX"] + [n for n, _ in lv] + ["TS", "Err", "Bị cắt", "Wrong", "Result", "Dùng ở"],
                             out, "lr" + "r" * (len(lv) + 5) + "ll")

    def all_tests(self) -> None:
        self.h("13. Mọi so sánh bài dùng")
        self.p("b so với a, cùng set, model và seed; mọi cặp mà bảng hoặc văn của bài nêu.")
        pairs = sorted(self.tests, key=lambda p: (SET_ORDER.index(p[0][0]), p[0][1] != self.main, p[0][1], p[0][2],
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
                out.append([ms.strip(), f"{a[3]} {a[4]}", f"{b[3]} {b[4]}", sgn(t["d"]), t["fixed"], t["broke"],
                            ov.p_text(t["pexact"]), sgn(t.get("dts")) if "dts" in t else "",
                            ov.p_text(t["tspexact"]) if "tspexact" in t else "", where_text(self.tests[(a, b)])])
            self.md += table(["Model, seed", "a", "b", "Δ EX", "Chỉ b", "Chỉ a", "p", "Δ TS", "p TS", "Dùng ở"], out,
                             "lllrrrrrrl")


    def exec_filter(self, filt: dict, tests: dict) -> None:
        """FedAvg SFT and the method after 4 rounds, greedy and with the execution filter at inference
        (generated/tab_filter.tex), and the method against FedAvg SFT under each decoding (`tests`: set ->
        the filtered pair, as filter_test of paper_numbers.py gives it)."""
        self.h("14. Execution filter lúc inference")
        self.p("Sau 4 round, seed 0. Prediction greedy không chạy được (execution error hoặc output bị cắt) thì thay "
               "bằng sample đầu tiên chạy được trong các sample của câu hỏi, theo thứ tự sinh; không dùng gold SQL. "
               "Chỉ b, Chỉ a, p: method (b) so với FedAvg SFT (a) cùng cách decode; p chưa hiệu chỉnh Holm.")
        out, cmp = [], []
        for ds in ("bird", "spider"):
            for name, line in (("FedAvg SFT", "fedavg"), ("FedExec-SQL", "k2")):
                x, f = self.d.runs.get(self.k(ds, line, 4)), filt.get((ds, line, 4))
                out.append([SET_NAME[ds], name, f2(x and x["ex"]), f2(f and f["ex"]), x["err"] if x else "--",
                            f["err"] if f else "--", f["sha"] if f else "--"])
            cmp.append([SET_NAME[ds], "Greedy"] + self.cmp_cells(self.k(ds, "fedavg", 4), self.k(ds, "k2", 4)))
            t = tests.get(ds)
            cmp.append([SET_NAME[ds], "Filter"] + (["--"] * 4 if t is None else
                                                   [sgn(t["d"]), t["fixed"], t["broke"], ov.p_text(t["pexact"])]))
        self.md += table(["Set", "Row", "EX greedy", "EX filter", "Err greedy", "Err filter", "Result filter"], out,
                         "llrrrrl")
        self.md += table(["Set", "Decode", "Δ", "Chỉ b", "Chỉ a", "p"], cmp, "llrrrr")


def write(d, facts: dict, client_stats: dict, out: Path, settings: Path, filt: dict | None = None,
          filter_tests: dict | None = None) -> None:
    b = Book(d)
    b.head()
    b.summary(facts, settings)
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
    b.exec_filter(filt or {}, filter_tests or {})
    out.write_text("\n".join(b.md).rstrip() + "\n", encoding="utf-8")
