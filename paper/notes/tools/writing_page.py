#!/usr/bin/env python3
"""Build paper/notes/writing_page/, the page that follows version 2 of the paper.

The page has four phases, the stages of the paper's content: the frame,
the argument outline (per section: goal, numbered steps, what must be
kept), the written paragraphs and the laid-out paper.
Sources:

- paper/manuscript/OUTLINE.md: phases, story, structure and page budget,
  problem formulation, research questions, paragraph outline, floats, open
  items. It is the single source of the page.
- paper/manuscript/sections/*.tex: written paragraphs, each after a comment
  line "%% P <id> [<id> ...]" that names the outline step or steps it carries.
- paper/manuscript/generated/numbers.md and settings.tex: values of the
  number macros and of \\setting{key} in the written text.
- paper/manuscript/generated/results.md: the results the paper uses (written by
  `make numbers`), shown in a tab of its own after the four phases.
- paper/manuscript/build/main.pdf, main.log and main.aux: the current build,
  its page count and the start page of each section.
- paper/figures/*.png, or paper/manuscript/figures/*.pdf rendered to PNG:
  float thumbnails.

Output (generated, not committed), in paper/notes/writing_page/:
- index.html: the page in the form a claude.ai Artifact publish expects
  (no doctype, html, head or body tags; it starts with <title>).
- preview.html: the same page wrapped as a full document for local viewing.
- figures/*.png and pages/pNN.jpg: images the page references by relative path.
  Page images and figure PNGs from PDF are rendered with pdftoppm (poppler).

Run from anywhere:  python3 paper/notes/tools/writing_page.py
Options: --sections-dir DIR (read written text from DIR), --out-dir DIR.
Standard library only.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

PAPER = Path(__file__).resolve().parents[2]
MANUSCRIPT = PAPER / "manuscript"
SRC = MANUSCRIPT / "OUTLINE.md"
OUT_DIR = PAPER / "notes" / "writing_page"
PAGE_TITLE = "Bản thảo FedExec-SQL v2"
MAX_PAGE_IMAGES = 200  # an Artifact publish takes at most 255 files
PAGE_WIDTH = 1000
SECTIONS_DIR = MANUSCRIPT / "sections"
NUMBERS_MD = MANUSCRIPT / "generated" / "numbers.md"
SETTINGS_TEX = MANUSCRIPT / "generated" / "settings.tex"
RESULTS_MD = MANUSCRIPT / "generated" / "results.md"
RESULTS_TAB = "kq"  # the tab of the results, after the four phases
BUILD_DIR = MANUSCRIPT / "build"
FIGURE_DIRS = [PAPER / "figures", MANUSCRIPT / "figures"]
SOURCE_LABEL = "paper/manuscript/OUTLINE.md"


class OutlineError(Exception):
    """A part the page needs is missing or malformed."""


def warn(msg: str) -> None:
    print(f"Cảnh báo: {msg}", file=sys.stderr)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


# ---------------------------------------------------------------------------
# Markdown reader: headings, pipe tables, lists (one nested level, wrapped
# continuation lines), paragraphs. Inline code is handled when rendering.
# ---------------------------------------------------------------------------

ITEM_RE = re.compile(r"^( *)([-*+]|\d+[.)])\s+(.*)$")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
SEP_CELL_RE = re.compile(r"^:?-{3,}:?$")


@dataclass
class Item:
    text: str
    number: int | None = None
    children: list["Item"] = field(default_factory=list)
    children_ordered: bool = False


@dataclass
class Block:
    kind: str  # heading, para, table, list
    text: str = ""
    level: int = 0
    lines: int = 0
    header: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)
    ordered: bool = False
    items: list[Item] = field(default_factory=list)


def split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def parse_markdown(src: str) -> list[Block]:
    lines = src.splitlines()
    blocks: list[Block] = []
    para: list[str] | None = None
    lst: Block | None = None
    nested: Item | None = None
    nested_col = 0
    after_blank = False

    def close_para() -> None:
        nonlocal para
        if para:
            blocks.append(Block("para", text=" ".join(para), lines=len(para)))
        para = None

    def close_list() -> None:
        nonlocal lst, nested
        if lst is not None:
            blocks.append(lst)
        lst = None
        nested = None

    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        if not raw.strip():
            close_para()
            after_blank = True
            i += 1
            continue
        indent = len(raw) - len(raw.lstrip())
        head = HEAD_RE.match(raw)
        if head and indent == 0:
            close_para()
            close_list()
            blocks.append(Block("heading", text=head.group(2), level=len(head.group(1))))
            after_blank = False
            i += 1
            continue
        if raw.lstrip().startswith("|") and not (lst is not None and indent > 0):
            close_para()
            close_list()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            sep = split_row(rows[1]) if len(rows) > 1 else []
            if sep and all(SEP_CELL_RE.match(c) for c in sep):
                header = split_row(rows[0])
                body = []
                for r in rows[2:]:
                    cells = split_row(r)
                    if len(cells) > len(header):
                        raise OutlineError(
                            f"Bảng có hàng nhiều cột hơn header ({len(cells)} > {len(header)}): {r[:80]}")
                    body.append(cells + [""] * (len(header) - len(cells)))
                blocks.append(Block("table", header=header, rows=body))
            else:
                blocks.append(Block("para", text=" ".join(rows), lines=len(rows)))
            after_blank = False
            continue
        m = ITEM_RE.match(raw)
        if m:
            marker, text = m.group(2), m.group(3)
            ordered = marker[0].isdigit()
            number = int(marker[:-1]) if ordered else None
            close_para()
            if indent >= 2 and lst is not None and lst.items:
                parent = lst.items[-1]
                if not parent.children:
                    parent.children_ordered = ordered
                nested = Item(text, number)
                parent.children.append(nested)
                nested_col = m.start(3)
            else:
                if lst is None or lst.ordered != ordered:
                    close_list()
                    lst = Block("list", ordered=ordered)
                lst.items.append(Item(text, number))
                nested = None
            after_blank = False
            i += 1
            continue
        # A plain line: continuation of a list item, or paragraph text.
        if lst is not None and para is None and (indent > 0 or not after_blank):
            if nested is not None and indent >= nested_col:
                nested.text += " " + raw.strip()
            else:
                nested = None
                lst.items[-1].text += " " + raw.strip()
        else:
            close_list()
            if para is None:
                para = []
            para.append(raw.strip())
        after_blank = False
        i += 1
    close_para()
    close_list()
    return blocks


MARKER_TOKEN_RE = re.compile(r"^(#+|[-*+]|\d+[.)]|:?-{3,}:?)$")


def tokens_of_text(text: str) -> list[str]:
    out = []
    for tok in text.split():
        tok = tok.replace("|", "")
        if tok and not MARKER_TOKEN_RE.match(tok):
            out.append(tok)
    return out


def check_coverage(src: str, blocks: list[Block]) -> None:
    """Every word of the source must land in a parsed block."""
    parsed: list[str] = []

    def add_items(items: list[Item], ordered: bool) -> None:
        for it in items:
            parsed.extend(tokens_of_text(it.text))
            add_items(it.children, it.children_ordered)

    for b in blocks:
        if b.kind in ("heading", "para"):
            parsed.extend(tokens_of_text(b.text))
        elif b.kind == "table":
            for cell in b.header + [c for r in b.rows for c in r]:
                parsed.extend(tokens_of_text(cell))
        elif b.kind == "list":
            add_items(b.items, b.ordered)
    want = Counter(tokens_of_text(src))
    got = Counter(parsed)
    lost = want - got
    if lost:
        sample = ", ".join(list(lost)[:10])
        raise OutlineError(f"Bộ đọc Markdown làm mất chữ của OUTLINE.md: {sample}")


@dataclass
class Section:
    title: str
    blocks: list[Block]


def split_sections(blocks: list[Block]) -> tuple[str, list[Block], list[Section]]:
    title = ""
    preamble: list[Block] = []
    sections: list[Section] = []
    for b in blocks:
        if b.kind == "heading" and b.level == 1 and not title and not sections:
            title = b.text
        elif b.kind == "heading" and b.level == 2:
            sections.append(Section(b.text, []))
        elif sections:
            sections[-1].blocks.append(b)
        else:
            preamble.append(b)
    return title, preamble, sections


# ---------------------------------------------------------------------------
# Outline model
# ---------------------------------------------------------------------------

SECTION_KEYS = {
    "phases": "Các phase",
    "story": "Câu chuyện",
    "budget": "Cấu trúc và ngân sách trang",
    "pf": "Problem formulation",
    "rq": "Research questions",
    "outline": "Mạch lập luận",
    "floats": "Floats",
    "open": "Open",
}
PHASE_STATUS = {"xong": "ok", "chờ duyệt": "warn", "đang làm": "accent", "chưa bắt đầu": "muted"}
SECTION_STATUS = {"dàn ý": "muted", "đang viết": "accent", "đã viết": "warn", "đã check": "ok", "v1": "muted"}
CITE_RE = re.compile(r"^[a-z][a-z-]*\d{4}[a-z0-9]*$")
CLAIM_RE = re.compile(r"\b([A-E]\d{1,2})\b")
ID_RE = re.compile(r"^(\d+(?:\.\d+)+)\s+(.*)$")
GROUP_RE = re.compile(r"^(\d+\.\d+)\s+(\S.*)$")
LEAD_RE = re.compile(r"^(Mục tiêu|Phải giữ|Đoạn dẫn):\s*(.*)$")
KEEP_RE = re.compile(r"^Phải giữ:")
ABBREV = {"Fig", "Eq", "al", "vs", "e.g", "i.e", "No", "cf", "Tab", "Sec"}


@dataclass
class Para:
    pid: str | None
    lead: str | None
    lead_punct: str
    body: str
    uses: str | None
    full: str
    children: list[Item]
    children_ordered: bool


@dataclass
class PaperSection:
    num: str | None
    title: str
    note: str | None
    heading: str
    entries: list[tuple] = field(default_factory=list)  # ("para", Para) | ("group", key, label) | ("lead", Block) | ("block", Block)
    row: dict | None = None
    groups: dict[str, str] = field(default_factory=dict)

    @property
    def label(self) -> str:
        return f"{self.num} {self.title}" if self.num else self.title

    @property
    def anchor(self) -> str:
        return f"s{self.num}" if self.num else re.sub(r"[^a-z0-9]+", "-", self.title.lower()).strip("-")

    @property
    def paras(self) -> list[Para]:
        return [e[1] for e in self.entries if e[0] == "para"]


def find_section(sections: list[Section], key: str) -> Section:
    name = SECTION_KEYS[key]
    hits = [s for s in sections if re.sub(r"^\d+\.\s*", "", s.title).startswith(name)]
    if not hits:
        raise OutlineError(f"OUTLINE.md thiếu phần '## ... {name}'.")
    if len(hits) > 1:
        raise OutlineError(f"OUTLINE.md có {len(hits)} phần '{name}'; trang cần đúng một.")
    return hits[0]


def first_table(sec: Section, required: list[str]) -> tuple[Block, list[dict]]:
    tables = [b for b in sec.blocks if b.kind == "table"]
    if not tables:
        raise OutlineError(f"Phần '{sec.title}' không có bảng.")
    t = tables[0]
    for col in required:
        if col not in t.header:
            raise OutlineError(f"Bảng của phần '{sec.title}' thiếu cột '{col}' (có: {', '.join(t.header)}).")
    return t, [dict(zip(t.header, r)) for r in t.rows]


def split_lead(text: str) -> tuple[str | None, str, str]:
    """Split 'Lead phrase. Body' at the first sentence end or colon at depth 0."""
    depth = 0
    in_code = False
    for i, ch in enumerate(text):
        if ch == "`":
            in_code = not in_code
            continue
        if in_code:
            continue
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        elif depth == 0 and ch in ".:" and (i + 1 == len(text) or text[i + 1] == " "):
            if ch == ".":
                w = re.search(r"(\S+)$", text[:i])
                word = w.group(1) if w else ""
                if word in ABBREV or re.fullmatch(r"[A-Z]", word):
                    continue
            lead, rest = text[:i].strip(), text[i + 1:].strip()
            if not rest or len(lead) > 110:
                return None, "", text
            return lead, ch, rest
    return None, "", text


def make_para(pid: str | None, text: str, item: Item) -> Para:
    full = text
    uses = None
    k = text.find("Dùng:")
    if k >= 0:
        uses = text[k + len("Dùng:"):].strip().rstrip(".").strip()
        text = text[:k].rstrip()
    lead, punct, body = split_lead(text)
    return Para(pid, lead, punct, body, uses, full, item.children, item.children_ordered)


def parse_heading(text: str) -> tuple[str | None, str, str | None]:
    m = re.match(r"^(?:(\d+)\s+)?([^(]+?)\s*(?:\((.*)\))?\s*$", text)
    if not m:
        return None, text, None
    return m.group(1), m.group(2), m.group(3)


def build_outline(sec: Section, struct_rows: list[dict]) -> tuple[list[Block], list[PaperSection]]:
    pre: list[Block] = []
    papers: list[PaperSection] = []
    cur: PaperSection | None = None
    for b in sec.blocks:
        if b.kind == "heading" and b.level == 3:
            num, title, note = parse_heading(b.text)
            cur = PaperSection(num, title, note, b.text)
            papers.append(cur)
        elif cur is None:
            pre.append(b)
        elif b.kind == "para":
            g = GROUP_RE.match(b.text)
            if g and b.lines == 1 and len(b.text) < 90 and not b.text.endswith("."):
                cur.entries.append(("group", g.group(1), b.text))
            else:
                cur.entries.append(("lead", b))
        elif b.kind == "list" and cur.entries and cur.entries[-1][0] == "lead" \
                and KEEP_RE.match(cur.entries[-1][1].text):
            cur.entries.append(("block", b))
        elif b.kind == "list":
            prefix = cur.num or cur.title[:1].upper()
            for it in b.items:
                if b.ordered:
                    cur.entries.append(("para", make_para(f"{prefix}.{it.number}", it.text, it)))
                else:
                    m = ID_RE.match(it.text)
                    if m:
                        cur.entries.append(("para", make_para(m.group(1), m.group(2), it)))
                    else:
                        cur.entries.append(("para", make_para(None, it.text, it)))
        else:
            cur.entries.append(("block", b))
    if not papers:
        raise OutlineError("Phần 'Mạch lập luận' không có heading '###' nào cho các section của bài.")
    seen: set[str] = set()
    for p in papers:
        for para in p.paras:
            if para.pid is None:
                continue
            if para.pid in seen:
                raise OutlineError(f"Id bước '{para.pid}' xuất hiện hai lần trong dàn ý.")
            seen.add(para.pid)
        # Match the structure table row.
        row = None
        for r in struct_rows:
            if p.num and r["#"].strip() == p.num:
                row = r
            elif not p.num and not r["#"].strip() and p.title.lower() in r["Section"].lower():
                row = r
        if row is None:
            warn(f"không tìm thấy hàng của '{p.heading}' trong bảng cấu trúc")
        p.row = row
        if row:
            for part in row["Subsections"].split(";"):
                g = GROUP_RE.match(part.strip())
                if g:
                    p.groups[g.group(1)] = part.strip()
    return pre, papers


def to_float(cell: str) -> float | None:
    return float(cell) if re.fullmatch(r"\d+(?:\.\d+)?", cell.strip()) else None


# ---------------------------------------------------------------------------
# Written text: markers, LaTeX rendered lightly
# ---------------------------------------------------------------------------

MARKER_RE = re.compile(r"^\s*%%\s*P\s+(\S+(?:\s+\S+)*)\s*$")
SECTIONING_RE = re.compile(r"^\s*\\(section|subsection|subsubsection)\*?\s*[{\[]")


def read_written(sections_dir: Path) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """Return {id: tex}, {id: file name} and {other id: first id} from the markers.

    A marker names the step or steps its paragraph carries ('%% P 1.2 1.3'); the
    text is kept under the first id, and the other ids point to it. Paragraphs
    with the same first id (a step written as two paragraphs) are joined.
    """
    texts: dict[str, str] = {}
    where: dict[str, str] = {}
    covered: dict[str, str] = {}
    if not sections_dir.is_dir():
        raise OutlineError(f"Không có thư mục sections: {sections_dir}")
    for path in sorted(sections_dir.glob("*.tex")):
        cur_id: str | None = None
        buf: list[str] = []

        def flush() -> None:
            if cur_id is None:
                return
            text = "\n".join(buf).strip()
            if cur_id in texts:
                if where[cur_id] != path.name:
                    warn(f"id '{cur_id}' có marker ở hai file ({where[cur_id]}, {path.name}); văn được nối lại")
                texts[cur_id] += "\n\n" + text
            else:
                texts[cur_id] = text
                where[cur_id] = path.name

        for line in path.read_text(encoding="utf-8").splitlines():
            m = MARKER_RE.match(line)
            if m:
                flush()
                ids = m.group(1).split()
                cur_id, buf = ids[0], []
                for other in ids[1:]:
                    covered.setdefault(other, ids[0])
            elif SECTIONING_RE.match(line):
                flush()
                cur_id, buf = None, []
            elif cur_id is not None:
                buf.append(line)
        flush()
    return texts, where, covered


def read_group(s: str, i: int, open_ch: str = "{", close_ch: str = "}") -> tuple[str, int] | None:
    """Content of a balanced group starting at s[i] == open_ch, and the index after it."""
    if i >= len(s) or s[i] != open_ch:
        return None
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return None


def load_numbers(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        warn(f"không có {path}; macro số hiện dưới dạng mã")
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*`(\\[A-Za-z]+(?:\{[^`]*\}))`\s*\|\s*([^|]*?)\s*\|", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def load_settings(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        warn(f"không có {path}; \\setting hiện dưới dạng mã")
        return out
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r"^\\st@def", text, re.M):
        i = m.end()
        key = read_group(text, i)
        if not key:
            continue
        val = read_group(text, key[1])
        if not val:
            continue
        out[key[0]] = val[0]
    return out


class TexRenderer:
    MATH_ENVS = {"equation", "equation*", "align", "align*", "gather", "gather*",
                 "multline", "multline*", "eqnarray", "eqnarray*", "displaymath", "math"}
    FLOAT_ENVS = {"figure": "Hình", "figure*": "Hình", "table": "Bảng", "table*": "Bảng",
                  "algorithm": "Algorithm", "algorithm*": "Algorithm"}
    LIST_ENVS = {"itemize": "ul", "enumerate": "ol"}
    WRAP = {"textit": "i", "emph": "i", "textbf": "b", "texttt": "code",
            "textsuperscript": "sup", "textsubscript": "sub", "underline": "u"}
    REFS = {"ref", "eqref", "cref", "Cref", "autoref", "pageref"}
    CITES = {"cite", "citep", "citet", "citealp"}
    SPACES = {",", ";", ":", " ", "quad", "qquad", "enspace", "thinspace"}
    IGNORE = {"noindent", "centering", "smallskip", "medskip", "bigskip", "footnotesize",
              "small", "par", "normalsize", "hfill", "vfill", "newline", "label", "protect"}
    TEXT = {"dots": "...", "ldots": "...", "textquotesingle": "'", "LaTeX": "LaTeX", "TeX": "TeX"}
    ESCAPED = set("%&_#${}~^")

    def __init__(self, numbers: dict[str, str], settings: dict[str, str]):
        self.numbers = numbers
        self.settings = settings
        self.number_names = {re.match(r"\\([A-Za-z]+)", k).group(1) for k in numbers}
        self.depth = 0
        self.unknown: Counter = Counter()

    # Blocks -------------------------------------------------------------
    def blocks(self, tex: str) -> str:
        tex = self.strip_comments(tex)
        out: list[str] = []
        pos = 0
        pat = re.compile(r"\\begin\{([^}]+)\}|\\\[|\$\$")
        while True:
            m = pat.search(tex, pos)
            if not m:
                break
            out.append(self.paragraphs(tex[pos:m.start()]))
            if m.group(1):
                env = m.group(1)
                end = self.find_env_end(tex, m.end(), env)
                inner = tex[m.end():end[0]]
                raw = tex[m.start():end[1]]
                out.append(self.env(env, inner, raw))
                pos = end[1]
            else:
                closer = r"\]" if m.group(0) == r"\[" else "$$"
                k = tex.find(closer, m.end())
                k = len(tex) if k < 0 else k + len(closer)
                out.append(f'<pre class="math">{esc(tex[m.start():k].strip())}</pre>')
                pos = k
        out.append(self.paragraphs(tex[pos:]))
        return "".join(out)

    @staticmethod
    def strip_comments(tex: str) -> str:
        kept = []
        for line in tex.splitlines():
            if line.lstrip().startswith("%"):
                continue
            kept.append(re.sub(r"(?<!\\)%.*$", "", line))
        return "\n".join(kept)

    @staticmethod
    def find_env_end(tex: str, start: int, env: str) -> tuple[int, int]:
        b, e = "\\begin{" + env + "}", "\\end{" + env + "}"
        depth, pos = 1, start
        while True:
            nb, ne = tex.find(b, pos), tex.find(e, pos)
            if ne < 0:
                return len(tex), len(tex)
            if 0 <= nb < ne:
                depth, pos = depth + 1, nb + len(b)
                continue
            depth -= 1
            if depth == 0:
                return ne, ne + len(e)
            pos = ne + len(e)

    def paragraphs(self, text: str) -> str:
        parts = [p.strip() for p in re.split(r"\n\s*\n", text)]
        return "".join(f"<p>{self.inline(p)}</p>" for p in parts if p)

    def env(self, env: str, inner: str, raw: str) -> str:
        if env in self.MATH_ENVS:
            return f'<pre class="math">{esc(raw.strip())}</pre>'
        if env in self.FLOAT_ENVS:
            kind = self.FLOAT_ENVS[env]
            cap = ""
            k = inner.find("\\caption")
            if k >= 0:
                j = k + len("\\caption")
                if j < len(inner) and inner[j] == "[":
                    g = read_group(inner, j, "[", "]")
                    j = g[1] if g else j
                g = read_group(inner, j)
                if g:
                    cap = self.inline(g[0])
            labels = re.findall(r"\\label\{([^}]*)\}", inner)
            files = re.findall(r"\\(?:includegraphics|input)(?:\[[^\]]*\])?\{([^}]*)\}", inner)
            meta = " ".join(f"<code>{esc(x)}</code>" for x in labels + files)
            return (f'<div class="tfloat"><div class="tfk">{esc(kind)} (float)</div>'
                    f'<div class="tfc">{cap or "<span class=muted>không có caption</span>"}</div>'
                    + (f'<div class="tfm">{meta}</div>' if meta else "") + "</div>")
        if env in self.LIST_ENVS:
            tag = self.LIST_ENVS[env]
            items = [x.strip() for x in re.split(r"\\item\b", inner)]
            head, items = items[0], items[1:]
            lis = "".join(f"<li>{self.inline(x)}</li>" for x in items)
            pre = f"<p>{self.inline(head)}</p>" if head else ""
            return f"{pre}<{tag}>{lis}</{tag}>"
        self.unknown[f"\\begin{{{env}}}"] += 1
        return f'<pre class="raw">{esc(raw.strip())}</pre>'

    # Inline -------------------------------------------------------------
    def inline(self, s: str) -> str:
        self.depth += 1
        if self.depth > 8:
            self.depth -= 1
            return f'<code class="raw">{esc(s)}</code>'
        out: list[str] = []
        i, n = 0, len(s)
        while i < n:
            c = s[i]
            if c == "\\":
                i = self.command(s, i, out)
            elif c == "$":
                k = s.find("$", i + 1)
                while k > 0 and s[k - 1] == "\\":
                    k = s.find("$", k + 1)
                k = n if k < 0 else k
                out.append(f'<code class="math">{esc(s[i:k + 1])}</code>')
                i = k + 1
            elif c == "~":
                out.append(" ")
                i += 1
            elif c in "{}":
                i += 1
            elif s.startswith("``", i):
                out.append("\u201c")
                i += 2
            elif s.startswith("''", i):
                out.append("\u201d")
                i += 2
            elif s.startswith("---", i):
                out.append(" - ")
                i += 3
            elif s.startswith("--", i):
                out.append("-")
                i += 2
            else:
                out.append(esc(c))
                i += 1
        self.depth -= 1
        return "".join(out)

    def command(self, s: str, i: int, out: list[str]) -> int:
        m = re.match(r"\\([A-Za-z@]+\*?|.)", s[i:])
        if not m:
            out.append("\\")
            return i + 1
        name = m.group(1)
        j = i + len(m.group(0))
        if len(name) == 1 and not name.isalpha():
            if name == "\\":
                out.append("<br>")
            elif name in self.SPACES:
                out.append(" ")
            elif name in self.ESCAPED:
                out.append(esc(name))
            else:
                out.append(f'<code class="raw">{esc(m.group(0))}</code>')
            return j
        base = name.rstrip("*")

        def opt(k: int) -> int:
            while k < len(s) and s[k] == " ":
                k += 1
            if k < len(s) and s[k] == "[":
                g = read_group(s, k, "[", "]")
                if g:
                    return g[1]
            return k

        def arg(k: int) -> tuple[str | None, int]:
            g = read_group(s, k)
            return (g[0], g[1]) if g else (None, k)

        if base == "method":
            if s.startswith("{}", j):
                j += 2
            out.append("FedExec-SQL")
            return j
        if base in self.TEXT:
            if s.startswith("{}", j):
                j += 2
            out.append(esc(self.TEXT[base]))
            return j
        if base in self.SPACES:
            out.append(" ")
            return j
        if base in self.IGNORE:
            if base in ("label", "protect"):
                a, k = arg(j)
                return k if a is not None else j
            return j
        if base in self.CITES:
            a, k = arg(opt(opt(j)))
            if a is not None:
                keys = [x.strip() for x in a.split(",") if x.strip()]
                out.append('<span class="cites">' + "".join(
                    f'<span class="chip cite">{esc(x)}</span>' for x in keys) + "</span>")
                return k
        if base in self.REFS:
            a, k = arg(j)
            if a is not None:
                out.append(f'<span class="ref">[{esc(a)}]</span>')
                return k
        if base in self.WRAP:
            a, k = arg(j)
            if a is not None:
                tag = self.WRAP[base]
                out.append(f"<{tag}>{self.inline(a)}</{tag}>")
                return k
        if base == "footnote":
            a, k = arg(j)
            if a is not None:
                out.append(f'<span class="fn">(footnote: {self.inline(a)})</span>')
                return k
        if base == "setting":
            a, k = arg(j)
            if a is not None:
                if a in self.settings:
                    out.append(f'<span class="val" title="\\setting{{{esc(a)}}}">{self.inline(self.settings[a])}</span>')
                else:
                    out.append(f'<code class="miss" title="không có trong settings.tex">\\setting{{{esc(a)}}}</code>')
                return k
        # Number macros: the exact string with all its brace groups.
        k = j
        groups = []
        while True:
            g = read_group(s, k)
            if not g:
                break
            groups.append(g[0])
            k = g[1]
        call = "\\" + name + "".join("{" + g + "}" for g in groups)
        if base in self.number_names:
            if call in self.numbers:
                out.append(f'<span class="val" title="{esc(call)}">{self.inline(self.numbers[call])}</span>')
            else:
                out.append(f'<code class="miss" title="không có trong numbers.md">{esc(call)}</code>')
            return k
        # Anything else stays visible as code, with its arguments.
        k2 = opt(j)
        groups_end = k2
        while True:
            g = read_group(s, groups_end)
            if not g:
                break
            groups_end = g[1]
        self.unknown["\\" + name] += 1
        out.append(f'<code class="raw">{esc(s[i:groups_end])}</code>')
        return groups_end


# ---------------------------------------------------------------------------
# Build facts: pages and section start pages
# ---------------------------------------------------------------------------

def pdftoppm() -> str | None:
    return shutil.which("pdftoppm")


def render_pages(pdf: Path, out_dir: Path) -> tuple[list[str], bool]:
    """Render the pages of pdf to out_dir/pages/pNN.jpg; return relative paths and whether capped."""
    tool = pdftoppm()
    if tool is None:
        warn("không có pdftoppm; trang của bản build không được vẽ")
        return [], False
    dest = out_dir / "pages"
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([tool, "-jpeg", "-jpegopt", "quality=82", "-scale-to-x", str(PAGE_WIDTH),
                        "-scale-to-y", "-1", "-l", str(MAX_PAGE_IMAGES), str(pdf), str(Path(tmp) / "p")],
                       check=True, capture_output=True)
        files = sorted(Path(tmp).glob("p-*.jpg"), key=lambda p: int(p.stem.split("-")[-1]))
        rel = []
        for f in files:
            n = int(f.stem.split("-")[-1])
            name = f"p{n:02d}.jpg"
            shutil.move(str(f), dest / name)
            rel.append(f"pages/{name}")
    return rel, len(rel) >= MAX_PAGE_IMAGES


def read_build(out_dir: Path) -> dict | None:
    pdf, log, aux = BUILD_DIR / "main.pdf", BUILD_DIR / "main.log", BUILD_DIR / "main.aux"
    if not pdf.exists():
        return None
    info: dict = {"pages": None, "sections": []}
    info["images"], info["capped"] = render_pages(pdf, out_dir)
    if log.exists():
        m = re.search(r"Output written on \S*main\.pdf \((\d+) pages?", log.read_text(encoding="utf-8", errors="replace"))
        if m:
            info["pages"] = int(m.group(1))
    if aux.exists():
        for m in re.finditer(r"\\newlabel\{sec:[^@}]*\}\{\{([^}]*)\}\{(\d+)\}\{([^}]*)\}\{section\.\d+\}",
                             aux.read_text(encoding="utf-8", errors="replace")):
            info["sections"].append({"num": m.group(1), "page": int(m.group(2)), "title": m.group(3)})
    if info["pages"] is None and info["images"] and not info["capped"]:
        info["pages"] = len(info["images"])
    return info


def find_thumb(name: str, out_dir: Path) -> str | None:
    """Copy or render the figure's PNG into out_dir/figures; return its relative path."""
    base = re.sub(r"\.(pdf|png|svg)$", "", name.strip("`").strip())
    if not re.fullmatch(r"[\w.-]+", base):
        return None
    dest = out_dir / "figures" / f"{base}.png"
    for d in FIGURE_DIRS:
        p = d / f"{base}.png"
        if p.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dest)
            return f"figures/{base}.png"
    tool = pdftoppm()
    for d in FIGURE_DIRS:
        p = d / f"{base}.pdf"
        if p.exists() and tool:
            dest.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([tool, "-png", "-singlefile", "-scale-to-x", "1400", "-scale-to-y", "-1",
                            str(p), str(dest.with_suffix(""))], check=True, capture_output=True)
            if dest.exists():
                return f"figures/{base}.png"
    return None


# ---------------------------------------------------------------------------
# HTML rendering
# ---------------------------------------------------------------------------

def inline(text: str, cite_chips: bool = False) -> str:
    parts = re.split(r"`([^`]+)`", text)
    out = []
    for k, p in enumerate(parts):
        if k % 2:
            if cite_chips and CITE_RE.match(p):
                out.append(f'<span class="chip cite">{esc(p)}</span>')
            else:
                out.append(f"<code>{esc(p)}</code>")
        else:
            out.append(esc(p))
    return "".join(out)


def render_items(items: list[Item], ordered: bool, cite_chips: bool = False) -> str:
    if not items:
        return ""
    tag = "ol" if ordered else "ul"
    start = f' start="{items[0].number}"' if ordered and items[0].number not in (None, 1) else ""
    lis = "".join(
        f"<li>{inline(it.text, cite_chips)}{render_items(it.children, it.children_ordered, cite_chips)}</li>"
        for it in items)
    return f"<{tag}{start}>{lis}</{tag}>"


def render_table(b: Block, cls: str = "") -> str:
    head = "".join(f"<th>{inline(h)}</th>" for h in b.header)
    rows = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in b.rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def render_blocks(blocks: list[Block]) -> str:
    out = []
    for b in blocks:
        if b.kind == "heading":
            lvl = min(6, max(4, b.level + 1))
            out.append(f"<h{lvl}>{inline(b.text)}</h{lvl}>")
        elif b.kind == "para":
            out.append(f"<p>{inline(b.text)}</p>")
        elif b.kind == "table":
            out.append(render_table(b))
        elif b.kind == "list":
            out.append(render_items(b.items, b.ordered))
    return "".join(out)


def pill(text: str, mapping: dict[str, str]) -> str:
    cls = mapping.get(text.strip(), "muted")
    return f'<span class="pill {cls}">{esc(text.strip()) or "&nbsp;"}</span>'


def render_uses(uses: str) -> str:
    out = []
    for k, part in enumerate(re.split(r"`([^`]+)`", uses)):
        if k % 2:
            if CITE_RE.match(part):
                out.append(f'<span class="chip cite">{esc(part)}</span>')
            else:
                out.append(f'<span class="ut"><code>{esc(part)}</code></span>')
            continue
        if ";" in part and out:
            out.append('<span class="usep" aria-hidden="true"></span>')
        for m, sub in enumerate(CLAIM_RE.split(part)):
            if m % 2:
                out.append(f'<span class="chip claim">{esc(sub)}</span>')
            else:
                t = sub.strip(" ,;")
                if t:
                    out.append(f'<span class="ut">{esc(t)}</span>')
    return '<div class="uses"><span class="uk">Dùng</span>' + "".join(out) + "</div>"


def badge_id(pid: str | None) -> str:
    return esc(pid) if pid else "&nbsp;"


def dom_id(prefix: str, pid: str) -> str:
    return prefix + re.sub(r"[^A-Za-z0-9]+", "-", pid)


def para_text_html(p: Para) -> str:
    if p.lead:
        return f"<b>{inline(p.lead, True)}</b>{esc(p.lead_punct)} {inline(p.body, True)}"
    return inline(p.body, True)


def render_review_row(p: Para) -> str:
    kids = render_items(p.children, p.children_ordered, True)
    uses = render_uses(p.uses) if p.uses else ""
    if p.pid is None:
        return (f'<div class="para"><div class="pid"></div><div class="pbody"><p>{para_text_html(p)}</p>'
                f"{kids}{uses}</div><div></div></div>")
    did = dom_id("p-", p.pid)
    return (
        f'<div class="para" id="{did}" data-rid="{esc(p.pid)}" data-read="1">'
        f'<div class="pid">{badge_id(p.pid)}</div>'
        f'<div class="pbody"><p>{para_text_html(p)}</p>{kids}{uses}'
        f'<div class="note" hidden><textarea aria-label="Ghi chú cho bước {esc(p.pid)}" '
        f'placeholder="Nhận xét cho bước {esc(p.pid)}"></textarea></div></div>'
        f'<div class="pact"><label class="rd"><input type="checkbox"> đã đọc</label>'
        f'<button type="button" class="nb" aria-expanded="false">ghi chú</button></div></div>')


def outline_line_html(p: Para) -> str:
    kids = render_items(p.children, p.children_ordered, True)
    uses = f' <span class="ouses">Dùng: {inline(p.uses, True)}</span>' if p.uses else ""
    return f'<div class="oline"><p>{para_text_html(p)}{uses}</p>{kids}</div>'


def section_meta(ps: PaperSection, extra: str) -> str:
    bits = []
    if ps.note:
        bits.append(f"<span>{inline(ps.note)}</span>")
    if ps.row and ps.row.get("Floats", "").strip():
        bits.append(f"<span>Floats: {inline(ps.row['Floats'])}</span>")
    bits.append(extra)
    return '<div class="cmeta">' + "".join(bits) + "</div>"


def render_card_entries(ps: PaperSection, row_fn, lead_fn=None) -> str:
    out = []
    last_group = None
    for e in ps.entries:
        if e[0] == "group":
            last_group = e[1]
            out.append(f'<div class="grp">{inline(e[2])}</div>')
        elif e[0] == "lead":
            if lead_fn:
                out.append(lead_fn(e[1]))
        elif e[0] == "block":
            out.append(f'<div class="cblock">{render_blocks([e[1]])}</div>')
        else:
            p: Para = e[1]
            if p.pid and p.pid.count(".") >= 2:
                key = ".".join(p.pid.split(".")[:2])
                if key != last_group and key in ps.groups:
                    out.append(f'<div class="grp">{inline(ps.groups[key])}</div>')
                last_group = key
            out.append(row_fn(p))
    return "".join(out)


def lead_html(b: Block) -> str:
    m = LEAD_RE.match(b.text)
    if m:
        return f'<div class="leadin"><span class="lk">{m.group(1)}</span> {inline(m.group(2), True)}</div>'
    return f'<div class="leadin">{inline(b.text, True)}</div>'


def render_outline_card(ps: PaperSection) -> str:
    n = len([p for p in ps.paras if p.pid])
    status = pill(ps.row["Trạng thái"], SECTION_STATUS) if ps.row else ""
    meta = section_meta(ps, f'<span>{n} bước</span><span class="cread" data-sec="{esc(ps.anchor)}"></span>')
    body = render_card_entries(ps, render_review_row, lead_html)
    return (f'<section class="card" id="o-{esc(ps.anchor)}" data-sec="{esc(ps.anchor)}">'
            f'<div class="chead"><h3>{inline(ps.label)}</h3>{status}</div>{meta}'
            f'<div class="cbody">{body}</div></section>')


def written_units(ps: PaperSection) -> list[tuple[str, list[Para]]]:
    """Units of written text: one per paragraph, the Abstract as one unit 'A'."""
    paras = [p for p in ps.paras if p.pid]
    if ps.num is None and paras and all(re.fullmatch(r"[A-Z]\.\d+", p.pid) for p in paras):
        return [(ps.title[:1].upper(), paras)]
    return [(p.pid, [p]) for p in paras]


def render_written_card(ps: PaperSection, written: dict[str, str], covered: dict[str, str],
                        tex: TexRenderer) -> tuple[str, int, int]:
    units = written_units(ps)
    done = sum(1 for uid, _ in units if uid in written or uid in covered)
    carries: dict[str, list[str]] = {}
    for other, first in covered.items():
        carries.setdefault(first, []).append(other)

    def unit_html(uid: str, paras: list[Para]) -> str:
        lines = "".join(
            (f'<div class="olrow"><span class="olid">{esc(p.pid)}</span>{outline_line_html(p)}</div>'
             if len(paras) > 1 else outline_line_html(p)) for p in paras)
        if uid in written:
            also = carries.get(uid)
            note = (f'<p class="muted small">Đoạn này làm cả bước {esc(", ".join(sorted(also)))}.</p>'
                    if also else "")
            prose = f'{note}<div class="prose">{tex.blocks(written[uid])}</div>'
            state = '<span class="pill ok">đã viết</span>'
        elif uid in covered:
            prose = f'<div class="unwritten">viết chung trong đoạn của bước {esc(covered[uid])}</div>'
            state = '<span class="pill ok">đã viết</span>'
        else:
            prose = '<div class="unwritten">chưa viết</div>'
            state = ""
        return (f'<div class="para wrow" id="{dom_id("w-", uid)}"><div class="pid">{esc(uid)}</div>'
                f'<div class="pbody">{lines}{prose}</div><div class="pact">{state}</div></div>')

    if len(units) == 1 and len(units[0][1]) > 1:
        body = unit_html(*units[0])
    else:
        by_id = {uid: ps_ for uid, ps_ in units}

        def row(p: Para) -> str:
            return unit_html(p.pid, by_id[p.pid]) if p.pid in by_id else ""
        body = render_card_entries(ps, row, lead_html)
    status = pill(ps.row["Trạng thái"], SECTION_STATUS) if ps.row else ""
    meta = section_meta(ps, f'<span class="wcount">đã viết {done}/{len(units)}</span>')
    html_ = (f'<section class="card" id="w-{esc(ps.anchor)}">'
             f'<div class="chead"><h3>{inline(ps.label)}</h3>{status}</div>{meta}'
             f'<div class="cbody">{body}</div></section>')
    return html_, done, len(units)


def side_nav(links: list[tuple[str, str, str]], label: str) -> str:
    items = "".join(
        f'<button type="button" data-jump="{esc(h)}"{" class=sep" if extra == "sep" else ""}><span class="sl">{text}</span>'
        + (f'<span class="sc">{esc(extra)}</span>' if extra and extra != "sep" else "") + "</button>"
        for h, text, extra in links)
    return f'<nav class="oside" aria-label="{esc(label)}">{items}</nav>'


def render_budget(rows: list[dict], total: dict, cap: float) -> str:
    vals = []
    for r in rows:
        for c in ("v1", "v2"):
            v = to_float(r[c])
            if v is not None:
                vals.append(v)
    scale = max(vals) if vals else 1.0

    def bar(cell: str, cls: str, sc: float) -> str:
        v = to_float(cell)
        if v is None:
            return f'<div class="bt"><div class="tr txt"><span class="btxt">{inline(cell) or "không có"}</span></div><span class="bv"></span></div>'
        return (f'<div class="bt"><div class="tr"><i class="{cls}" style="width:{100 * v / sc:.1f}%"></i></div>'
                f'<span class="bv">{esc(cell)}</span></div>')

    out = ['<div class="budget"><div class="blegend"><span><i class="v1"></i>v1 (đo trên bản build)</span>'
           '<span><i class="v2"></i>v2 (ước lượng)</span></div>']
    for r in rows:
        name = f"{r['#']} {r['Section']}".strip()
        subs = r.get("Subsections", "").strip()
        floats = r.get("Floats", "").strip()
        sub = ""
        if subs and subs != "không chia":
            sub += f'<div class="bsub">{inline(subs.replace(";", " ·"))}</div>'
        if floats:
            sub += f'<div class="bsub">Floats: {inline(floats)}</div>'
        v1, v2 = to_float(r["v1"]), to_float(r["v2"])
        delta = f"{v2 - v1:+.1f}" if v1 is not None and v2 is not None else ""
        out.append(
            f'<div class="brow"><div class="bn"><div class="bname">{inline(name)} {pill(r["Trạng thái"], SECTION_STATUS) if r["Trạng thái"].strip() else ""}</div>{sub}</div>'
            f'<div class="bb">{bar(r["v1"], "v1", scale)}{bar(r["v2"], "v2", scale)}</div>'
            f'<div class="bd">{esc(delta)}</div></div>')
    t1, t2 = to_float(total["v1"]), to_float(total["v2"])
    tscale = max([cap] + [x for x in (t1, t2) if x is not None]) * 1.08
    capx = 100 * cap / tscale
    cap_s = f"{cap:g}"
    out.append(
        f'<div class="brow tot"><div class="bn"><div class="bname">{inline(total["Section"])}</div>'
        f'<div class="bsub">trần {cap_s} trang</div></div><div class="bb">'
        f'<div class="capl" style="left:calc((100% - 40px) * {capx / 100:.4f})">trần {cap_s}</div>'
        f'{bar(total["v1"], "v1", tscale)}{bar(total["v2"], "v2", tscale)}'
        f'<b class="capm" style="left:calc((100% - 40px) * {capx / 100:.4f})"></b></div><div class="bd"></div></div>')
    out.append("</div>")
    return "".join(out)


CSS = r"""
/* Layout: a sticky top bar, a row of phase steps, one phase panel at a time;
   the outline phases add a sticky side list of sections. Tokens follow paper/notes/overview.html. */
:root {
  --bg: #F6F6F3; --surface: #FFFFFF; --ink: #1B1F23; --muted: #5F6870; --faint: #8A939B; --line: #DADDDF; --soft: #EFF0EE;
  --accent: #2456C7; --accent-soft: #E6ECFA;
  --ok: #1F7A4D; --ok-soft: #E1F1E7; --warn: #9A6200; --warn-soft: #FAF0DC; --bad: #B3362B; --bad-soft: #F8E3E0;
  --claim: #6B4BB8; --claim-soft: #EEE9F8;
  --sheet: #FFFFFF; --scrim: rgba(17, 20, 23, 0.86); --on-scrim: #F3F4F5; --scrim-line: rgba(255, 255, 255, 0.35); --scrim-btn: rgba(255, 255, 255, 0.08);
  --mono: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #111417; --surface: #181C20; --ink: #E4E7EA; --muted: #9BA4AC; --faint: #737D86; --line: #2B3137; --soft: #20252A;
    --accent: #86A6F5; --accent-soft: #1D2A45;
    --ok: #6CC495; --ok-soft: #16301F; --warn: #E3AD52; --warn-soft: #33270F; --bad: #EE8B80; --bad-soft: #3A1C19;
    --claim: #B39CF0; --claim-soft: #2A2340;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #111417; --surface: #181C20; --ink: #E4E7EA; --muted: #9BA4AC; --faint: #737D86; --line: #2B3137; --soft: #20252A;
  --accent: #86A6F5; --accent-soft: #1D2A45;
  --ok: #6CC495; --ok-soft: #16301F; --warn: #E3AD52; --warn-soft: #33270F; --bad: #EE8B80; --bad-soft: #3A1C19;
  --claim: #B39CF0; --claim-soft: #2A2340;
  color-scheme: dark;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { scroll-padding-top: calc(env(safe-area-inset-top, 0px) + 64px); }
body { margin: 0; background: var(--bg); color: var(--ink); font: 14.5px/1.6 var(--sans); -webkit-font-smoothing: antialiased; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--surface); }
.wrap { max-width: 1160px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
img { max-width: 100%; }
h1, h2, h3, h4 { margin: 0; line-height: 1.3; }
h1 { font-size: 1.5rem; letter-spacing: -0.01em; }
h2 { font-size: 1.15rem; }
h3 { font-size: 1.02rem; }
h4 { font-size: 0.92rem; margin: 12px 0 6px; }
p { margin: 0 0 8px; }
a { color: var(--accent); }
code, .mono { font-family: var(--mono); font-size: 0.86em; }
code { background: var(--soft); padding: 0 4px; border-radius: 3px; overflow-wrap: anywhere; }
.muted { color: var(--muted); }
.small { font-size: 0.82rem; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
button { font: inherit; }

/* top bar */
.nav { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 10; background: var(--surface); border-bottom: 1px solid var(--line); }
.nav .wrap { display: flex; align-items: center; gap: 6px; height: 46px; min-width: 0; }
.nav .brand { font-weight: 700; margin-right: 10px; white-space: nowrap; color: var(--ink); }
.nav .cur { color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0; }
.nav .stamp { margin-left: auto; font: 0.75rem var(--mono); color: var(--muted); white-space: nowrap; }
@media (max-width: 520px) { .nav .cur { display: none; } }

header.top { padding-block: 20px 6px; }
header.top .src { font-size: 0.8rem; color: var(--muted); margin-top: 4px; }
header.top .src code { font-size: 0.95em; }

/* stepper */
.steps { display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); gap: 8px; margin: 14px 0 6px; padding: 0; }
.step { display: flex; flex-direction: column; gap: 4px; text-align: left; border: 1px solid var(--line); border-top: 3px solid var(--faint); background: var(--surface); color: var(--ink); border-radius: 8px; padding: 9px 12px 10px; cursor: pointer; min-width: 0; }
.step:hover { background: var(--soft); }
.step .sn { font: 600 0.74rem var(--mono); color: var(--muted); }
.step .st { font-weight: 600; font-size: 0.92rem; line-height: 1.3; }
.step.s-ok { border-top-color: var(--ok); } .step.s-warn { border-top-color: var(--warn); }
.step.s-accent { border-top-color: var(--accent); } .step.s-muted { border-top-color: var(--line); }
.step[aria-selected="true"] { background: var(--accent-soft); border-color: var(--accent); border-top-width: 3px; }
.step[aria-selected="true"] .st { color: var(--accent); }
.legend { font-size: 0.8rem; color: var(--muted); margin: 4px 0 0; max-width: 90ch; }
@media (max-width: 640px) { .steps { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

.pill { display: inline-block; font-size: 0.72rem; line-height: 1.55; padding: 0 7px; border-radius: 10px; white-space: nowrap; font-weight: 500; align-self: flex-start; vertical-align: 1px; }
.pill.ok { background: var(--ok-soft); color: var(--ok); }
.pill.warn { background: var(--warn-soft); color: var(--warn); }
.pill.accent { background: var(--accent-soft); color: var(--accent); }
.pill.muted { background: var(--soft); color: var(--muted); }

main { padding-block: 12px 48px; }
.panel { background: var(--surface); border: 1px solid var(--line); border-radius: 8px; padding: 14px 16px; margin-bottom: 14px; }
.panel > h2 { margin-bottom: 10px; }
.panel > h2 .sub { font-weight: 400; color: var(--muted); font-size: 0.85rem; margin-left: 6px; }
.phead { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; margin-bottom: 4px; }
.phead .pnum { font: 600 0.78rem var(--mono); color: var(--muted); }
.pdesc { color: var(--ink); max-width: 85ch; margin: 2px 0 0; }
.pextra { font-size: 0.85rem; color: var(--muted); margin-top: 4px; }
.story { font-size: 1.06rem; line-height: 1.65; max-width: 78ch; border-left: 3px solid var(--accent); padding: 2px 0 2px 14px; margin: 0; }
.prose-block { max-width: 85ch; }
.prose-block ul, .prose-block ol, .contrib { padding-left: 22px; margin: 4px 0 8px; }
.contrib li { margin-bottom: 4px; }

/* tables */
.tw { overflow-x: auto; }
.res code { white-space: nowrap; }
table { border-collapse: collapse; width: 100%; font-variant-numeric: tabular-nums; }
th, td { padding: 6px 8px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
th { font-weight: 600; font-size: 0.8rem; color: var(--muted); background: var(--soft); white-space: nowrap; }
td.n, th.n { text-align: right; white-space: nowrap; }
tr.tot td { font-weight: 600; }
td img.thumb { display: block; max-width: 180px; max-height: 110px; border: 1px solid var(--line); border-radius: 4px; background: var(--sheet); }

/* outline layout */
.olayout { display: grid; grid-template-columns: 190px minmax(0, 1fr); gap: 18px; align-items: start; }
.omain { min-width: 0; }
.oside { position: sticky; top: calc(env(safe-area-inset-top, 0px) + 58px); display: flex; flex-direction: column; gap: 1px; font-size: 0.86rem; max-height: calc(100vh - 70px); overflow-y: auto; min-width: 0; }
.oside button { font: inherit; text-align: left; border: 0; background: transparent; cursor: pointer; color: var(--muted); padding: 4px 8px; border-radius: 6px; display: flex; justify-content: space-between; gap: 6px; white-space: nowrap; }
.oside button:hover { background: var(--soft); color: var(--ink); }
.oside button.on { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
.oside button.sep { margin-top: 8px; }
.oside .sc { font: 0.72rem var(--mono); color: var(--faint); }
@media (max-width: 900px) {
  .olayout { grid-template-columns: minmax(0, 1fr); gap: 10px; }
  .oside { top: calc(env(safe-area-inset-top, 0px) + 46px); z-index: 6; flex-direction: row; overflow-x: auto; overflow-y: hidden; max-height: none; background: var(--bg); padding-block: 6px; border-bottom: 1px solid var(--line); scrollbar-width: none; }
  .oside button.sep { margin-top: 0; margin-left: 8px; }
  .oside .sc { display: none; }
  html { scroll-padding-top: calc(env(safe-area-inset-top, 0px) + 104px); }
}

/* review toolbar */
.tool { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; }
.tool .prog { font-weight: 600; font-variant-numeric: tabular-nums; }
.tool .pbar { flex: 1 1 140px; height: 6px; background: var(--soft); border-radius: 3px; overflow: hidden; min-width: 100px; }
.tool .pbar i { display: block; height: 100%; background: var(--ok); width: 0; }
.btn { border: 1px solid var(--line); background: var(--surface); color: var(--ink); border-radius: 6px; padding: 3px 10px; cursor: pointer; font-size: 0.84rem; }
.btn:hover { background: var(--soft); }
.btn.danger { color: var(--bad); }
.tool label { font-size: 0.84rem; color: var(--muted); display: inline-flex; gap: 5px; align-items: center; cursor: pointer; }
.openlink { display: inline-block; border: 0; cursor: pointer; background: var(--warn-soft); color: var(--warn); border-radius: 6px; padding: 3px 10px; font-weight: 600; font-size: 0.86rem; }
.confirm { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 6px; font-size: 0.84rem; color: var(--bad); }
.copybox { margin-top: 8px; }
.copybox textarea { width: 100%; min-height: 90px; font: 0.82rem/1.5 var(--mono); color: var(--ink); background: var(--bg); border: 1px solid var(--line); border-radius: 6px; padding: 6px 8px; }
.toolmsg { font-size: 0.8rem; color: var(--ok); min-height: 1em; }
.intro { font-size: 0.88rem; color: var(--muted); max-width: 90ch; }

/* section cards */
.card { background: var(--surface); border: 1px solid var(--line); border-radius: 8px; margin-bottom: 14px; }
.chead { display: flex; align-items: center; gap: 10px; padding: 12px 16px 0; }
.chead h3 { font-size: 1.08rem; }
.cmeta { display: flex; flex-wrap: wrap; gap: 2px 14px; font-size: 0.8rem; color: var(--muted); padding: 2px 16px 10px; border-bottom: 1px solid var(--line); }
.cbody { padding: 0 16px 6px; }
.leadin { margin: 10px 0 4px; padding: 8px 10px; background: var(--soft); border-radius: 6px; font-size: 0.9rem; }
.leadin .lk { font-weight: 600; color: var(--muted); font-size: 0.78rem; margin-right: 4px; }
.grp { font-weight: 600; font-size: 0.8rem; color: var(--accent); margin: 14px 0 0; padding-bottom: 4px; border-bottom: 1px solid var(--line); }
.para { display: grid; grid-template-columns: 52px minmax(0, 1fr) auto; gap: 12px; padding: 10px 0; border-bottom: 1px solid var(--line); }
.cbody > .para:last-child { border-bottom: 0; }
.pid { font: 600 0.76rem var(--mono); color: var(--accent); background: var(--accent-soft); border-radius: 4px; text-align: center; padding: 2px 0; align-self: start; margin-top: 2px; }
.pbody p { margin: 0; }
.pbody ol, .pbody ul { margin: 6px 0 0; padding-left: 22px; }
.pbody li { margin-bottom: 3px; }
.pact { display: flex; flex-direction: column; align-items: flex-end; gap: 4px; font-size: 0.78rem; color: var(--muted); white-space: nowrap; }
.pact .rd { display: inline-flex; gap: 4px; align-items: center; cursor: pointer; }
.pact .nb { border: 1px solid var(--line); background: transparent; color: var(--muted); border-radius: 5px; padding: 0 7px; font-size: 0.76rem; cursor: pointer; }
.pact .nb.has { border-color: var(--warn); color: var(--warn); background: var(--warn-soft); }
.para.isread .pid { color: var(--ok); background: var(--ok-soft); }
.para.isread .pbody { color: var(--muted); }
.note textarea { width: 100%; min-height: 64px; margin-top: 8px; font: 0.88rem/1.5 var(--sans); color: var(--ink); background: var(--bg); border: 1px solid var(--line); border-radius: 6px; padding: 6px 8px; resize: vertical; }
.uses { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 5px; margin-top: 6px; font-size: 0.78rem; color: var(--muted); }
.uses .uk { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--faint); margin-right: 2px; }
.uses .usep { width: 1px; height: 12px; background: var(--line); margin: 0 3px; }
.uses .ut code { font-size: 0.95em; }
body.hide-uses .uses { display: none; }
.chip { display: inline-block; font-size: 0.74rem; line-height: 1.5; padding: 0 5px; border-radius: 4px; white-space: nowrap; }
.chip.cite { font-family: var(--mono); font-size: 0.72rem; background: var(--soft); border: 1px solid var(--line); color: var(--ink); }
.chip.claim { font-family: var(--mono); font-size: 0.72rem; background: var(--claim-soft); color: var(--claim); font-weight: 600; }
.pbody .chip.cite { vertical-align: 1px; }
@media (max-width: 640px) {
  .para { grid-template-columns: 44px minmax(0, 1fr); }
  .pact { grid-column: 2; flex-direction: row; align-items: center; justify-content: flex-start; gap: 12px; }
  .chip { white-space: normal; overflow-wrap: anywhere; }
}

/* open items */
.olist { display: flex; flex-direction: column; }
.olist .para { grid-template-columns: 34px minmax(0, 1fr) auto; }
@media (max-width: 640px) { .olist .para { grid-template-columns: 34px minmax(0, 1fr); } }

/* written view */
.oline { font-size: 0.82rem; color: var(--muted); }
.oline p { margin: 0; }
.oline b { font-weight: 600; }
.oline .chip { opacity: 0.85; }
.ouses { color: var(--faint); }
.olrow { display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 6px; margin-bottom: 3px; }
.olid { font: 0.72rem var(--mono); color: var(--faint); padding-top: 2px; }
.prose { margin-top: 8px; font-size: 0.95rem; line-height: 1.65; max-width: 80ch; }
.prose p { margin: 0 0 8px; }
.prose .cites { display: inline-flex; flex-wrap: wrap; gap: 3px; vertical-align: 1px; }
.prose .ref { font: 0.82em var(--mono); color: var(--muted); }
.prose .val { background: var(--ok-soft); border-radius: 3px; padding: 0 2px; }
.prose code.math, .prose pre.math { color: var(--claim); }
.prose code.raw, .prose pre.raw { color: var(--warn); }
.prose code.miss { color: var(--bad); background: var(--bad-soft); }
.prose pre { font: 0.8rem/1.5 var(--mono); background: var(--soft); border-radius: 6px; padding: 8px 10px; overflow-x: auto; white-space: pre-wrap; margin: 6px 0 10px; }
.prose .fn { color: var(--muted); font-size: 0.88em; }
.tfloat { border: 1px dashed var(--faint); border-radius: 6px; padding: 8px 10px; margin: 6px 0 10px; font-size: 0.86rem; }
.tfloat .tfk { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
.tfloat .tfm { margin-top: 4px; font-size: 0.78rem; }
.unwritten { margin-top: 8px; display: inline-block; font-size: 0.8rem; color: var(--muted); border: 1px dashed var(--faint); border-radius: 5px; padding: 1px 8px; }
.wrow .pid { color: var(--muted); background: var(--soft); }
.notice { border-left: 3px solid var(--warn); padding: 4px 10px; background: var(--warn-soft); border-radius: 0 6px 6px 0; margin: 0 0 10px; font-size: 0.9rem; }

/* page budget */
.blegend { display: flex; gap: 16px; font-size: 0.8rem; color: var(--muted); margin-bottom: 8px; flex-wrap: wrap; }
.blegend i { display: inline-block; width: 14px; height: 8px; border-radius: 2px; margin-right: 5px; vertical-align: 0; }
i.v1 { background: var(--faint); opacity: 0.55; }
i.v2 { background: var(--accent); }
i.vb { background: var(--warn); }
.brow { display: grid; grid-template-columns: minmax(150px, 290px) minmax(0, 1fr) 44px; gap: 12px; padding: 7px 0; border-bottom: 1px solid var(--line); align-items: center; }
.brow .bname { font-weight: 600; font-size: 0.88rem; }
.brow .bsub { font-size: 0.75rem; color: var(--muted); line-height: 1.4; }
.bb { position: relative; display: flex; flex-direction: column; gap: 3px; }
.bt { display: flex; align-items: center; gap: 6px; }
.bt .tr { position: relative; flex: 1; height: 9px; }
.bt .tr i { position: absolute; left: 0; top: 0; height: 100%; border-radius: 2px; }
.bt .tr.txt { height: auto; }
.bt .btxt { display: block; font-size: 0.72rem; line-height: 1.2; color: var(--muted); }
.bt .blab { width: 130px; flex: none; font-size: 0.8rem; color: var(--muted); }
.brow.one { grid-template-columns: minmax(0, 1fr); }
.bt .bv { width: 34px; font: 0.76rem var(--mono); color: var(--muted); text-align: right; }
.bd { font: 0.76rem var(--mono); color: var(--muted); text-align: right; }
.brow.tot { border-bottom: 0; border-top: 2px solid var(--line); padding-top: 26px; }
.brow.tot .bt .tr { height: 12px; }
.capm { position: absolute; top: -6px; bottom: -6px; width: 0; border-left: 2px dashed var(--bad); left: 0; margin-left: -1px; }
.capl { position: absolute; top: -21px; font-size: 0.72rem; color: var(--bad); white-space: nowrap; transform: translateX(-50%); }
@media (max-width: 640px) {
  .brow { grid-template-columns: minmax(0, 1fr) 40px; }
  .brow .bn { grid-column: 1 / -1; }
}

/* laid-out pages */
.pages { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 14px 12px; margin-top: 6px; }
.pg { display: flex; flex-direction: column; gap: 4px; min-width: 0; border: 0; padding: 0; background: transparent; cursor: zoom-in; text-align: left; color: var(--ink); font: inherit; }
.pg img { display: block; width: 100%; height: auto; aspect-ratio: 1000 / 1294; object-fit: contain; background: var(--sheet); border: 1px solid var(--line); border-radius: 3px; }
.pg:hover img { border-color: var(--accent); }
.pg .pgn { font: 0.74rem var(--mono); color: var(--muted); }
.pg .pgs { display: flex; flex-wrap: wrap; gap: 3px; }
.pg .pgs span { font-size: 0.7rem; background: var(--accent-soft); color: var(--accent); border-radius: 4px; padding: 0 5px; line-height: 1.5; }
@media (max-width: 520px) { .pages { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
button.thumbbtn { border: 0; padding: 0; background: transparent; cursor: zoom-in; }
td img.thumb { display: block; }
.lb { position: fixed; inset: 0; z-index: 30; background: var(--scrim); display: flex; flex-direction: column;
  padding: calc(env(safe-area-inset-top, 0px) + 10px) max(12px, env(safe-area-inset-right, 0px)) calc(env(safe-area-inset-bottom, 0px) + 10px) max(12px, env(safe-area-inset-left, 0px)); }
.lb .lbbar { display: flex; align-items: center; gap: 8px; color: var(--on-scrim); font-size: 0.86rem; min-width: 0; }
.lb .lbcap { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.lb .lbbar button { border: 1px solid var(--scrim-line); background: var(--scrim-btn); color: var(--on-scrim); border-radius: 6px; padding: 3px 10px; cursor: pointer; font-size: 0.84rem; }
.lb .lbimg { flex: 1; min-height: 0; overflow: auto; margin-top: 8px; display: flex; justify-content: center; align-items: flex-start; }
.lb .lbimg img { max-width: min(100%, 1000px); height: auto; background: var(--sheet); border-radius: 3px; }

/* checklist */
.checklist { list-style: none; padding: 0; margin: 4px 0 0; }
.checklist li { padding: 6px 0 6px 26px; border-bottom: 1px solid var(--line); position: relative; }
.checklist li::before { content: ""; position: absolute; left: 4px; top: 10px; width: 11px; height: 11px; border: 1.5px solid var(--faint); border-radius: 3px; }
.kv { display: grid; grid-template-columns: max-content minmax(0, 1fr); gap: 4px 16px; font-size: 0.9rem; }
.kv dt { color: var(--muted); }
.kv dd { margin: 0; }
"""

JS = r"""
(function () {
  "use strict";
  var KEY = "fedexec-writing-v2";
  var state = { read: {}, notes: {}, hideUses: false };
  function load() {
    try {
      var s = JSON.parse(localStorage.getItem(KEY) || "null");
      if (s && typeof s === "object") {
        state.read = s.read || {}; state.notes = s.notes || {}; state.hideUses = !!s.hideUses;
      }
    } catch (e) {}
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* phases: the hash names the phase only */
  var tabs = all(".step");
  var panels = all(".phase");
  var cur = document.getElementById("curphase");
  function show(n, focus) {
    tabs.forEach(function (t) {
      var on = t.getAttribute("data-phase") === String(n);
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      if (on && cur) cur.textContent = t.getAttribute("data-name");
    });
    panels.forEach(function (p) { p.hidden = p.getAttribute("data-phase") !== String(n); });
  }
  function route() {
    var m = /^#phase-([0-9a-z]+)$/.exec(location.hash);
    if (m && document.querySelector('.phase[data-phase="' + m[1] + '"]')) show(m[1]);
    else show((document.getElementById("app") || document.body).getAttribute("data-default-phase") || (tabs[0] && tabs[0].getAttribute("data-phase")));
  }
  function go(n, focus) {
    if (location.hash !== "#phase-" + n) {
      try { location.hash = "phase-" + n; } catch (e) {}
    }
    show(n, focus);
    window.scrollTo(0, 0);
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { go(t.getAttribute("data-phase")); });
    t.addEventListener("keydown", function (e) {
      var j = null;
      if (e.key === "ArrowRight") j = (i + 1) % tabs.length;
      else if (e.key === "ArrowLeft") j = (i - 1 + tabs.length) % tabs.length;
      else if (e.key === "Home") j = 0;
      else if (e.key === "End") j = tabs.length - 1;
      if (j === null) return;
      e.preventDefault();
      go(tabs[j].getAttribute("data-phase"), true);
    });
  });
  window.addEventListener("hashchange", route);

  /* in-page jumps: scroll, keep the hash */
  all("[data-jump]").forEach(function (b) {
    b.addEventListener("click", function () {
      var el = document.getElementById(b.getAttribute("data-jump"));
      if (!el) return;
      var ph = el.closest(".phase");
      if (ph && ph.hidden) show(ph.getAttribute("data-phase"));
      el.scrollIntoView({ block: "start" });
    });
  });

  /* review aids */
  load();
  var rows = all("[data-rid]");
  var readRows = rows.filter(function (r) { return r.hasAttribute("data-read"); });
  var msg = document.getElementById("toolmsg");
  function say(t) {
    if (!msg) return;
    msg.textContent = t;
    clearTimeout(say.t);
    say.t = setTimeout(function () { msg.textContent = ""; }, 5000);
  }
  function refresh() {
    var done = 0;
    readRows.forEach(function (r) {
      var on = !!state.read[r.getAttribute("data-rid")];
      r.classList.toggle("isread", on);
      var cb = r.querySelector(".rd input"); if (cb) cb.checked = on;
      if (on) done++;
    });
    var p = document.getElementById("prog");
    if (p) p.textContent = "đã đọc " + done + "/" + readRows.length;
    var bar = document.getElementById("pbar");
    if (bar) bar.style.width = (readRows.length ? 100 * done / readRows.length : 0) + "%";
    all(".cread").forEach(function (c) {
      var sec = c.getAttribute("data-sec");
      var rs = readRows.filter(function (r) { var k = r.closest(".card"); return k && k.getAttribute("data-sec") === sec; });
      var d = rs.filter(function (r) { return state.read[r.getAttribute("data-rid")]; }).length;
      c.textContent = "đã đọc " + d + "/" + rs.length;
    });
    rows.forEach(function (r) {
      var b = r.querySelector(".nb"), has = !!(state.notes[r.getAttribute("data-rid")] || "").trim();
      if (b) { b.classList.toggle("has", has); b.textContent = has ? "ghi chú (có)" : "ghi chú"; }
    });
    document.body.classList.toggle("hide-uses", state.hideUses);
    var hu = document.getElementById("showuses"); if (hu) hu.checked = !state.hideUses;
  }
  rows.forEach(function (r) {
    var id = r.getAttribute("data-rid");
    var cb = r.querySelector(".rd input");
    if (cb) cb.addEventListener("change", function () {
      if (cb.checked) state.read[id] = true; else delete state.read[id];
      save(); refresh();
    });
    var b = r.querySelector(".nb"), box = r.querySelector(".note"), ta = r.querySelector("textarea");
    if (ta) ta.value = state.notes[id] || "";
    if (box && (state.notes[id] || "").trim()) { box.hidden = false; b.setAttribute("aria-expanded", "true"); }
    if (b) b.addEventListener("click", function () {
      box.hidden = !box.hidden;
      b.setAttribute("aria-expanded", box.hidden ? "false" : "true");
      if (!box.hidden) ta.focus();
    });
    if (ta) ta.addEventListener("input", function () {
      if (ta.value.trim()) state.notes[id] = ta.value; else delete state.notes[id];
      save(); refresh();
    });
  });
  var hu = document.getElementById("showuses");
  if (hu) hu.addEventListener("change", function () { state.hideUses = !hu.checked; save(); refresh(); });

  var cp = document.getElementById("copynotes"), cbox = document.getElementById("copybox");
  function showCopyBox(text) {
    if (!cbox) return;
    var ta = cbox.querySelector("textarea");
    ta.value = text; cbox.hidden = false; ta.focus(); ta.select();
  }
  if (cp) cp.addEventListener("click", function () {
    var lines = [];
    rows.forEach(function (r) {
      var id = r.getAttribute("data-rid"), n = (state.notes[id] || "").trim();
      if (n) lines.push(id + ": " + n.replace(/\s*\n\s*/g, " "));
    });
    if (cbox) cbox.hidden = true;
    if (!lines.length) { say("Chưa có nhận xét nào."); return; }
    var text = lines.join("\n");
    try {
      navigator.clipboard.writeText(text).then(function () {
        say("Đã copy " + lines.length + " nhận xét.");
      }, function () {
        showCopyBox(text); say("Không copy tự động được; chọn sẵn chữ bên dưới, bấm Cmd+C.");
      });
    } catch (e) {
      showCopyBox(text); say("Không copy tự động được; chọn sẵn chữ bên dưới, bấm Cmd+C.");
    }
  });

  var clr = document.getElementById("clearmarks"), cf = document.getElementById("clearconfirm");
  if (clr && cf) {
    clr.addEventListener("click", function () { cf.hidden = false; clr.hidden = true; document.getElementById("clearyes").focus(); });
    document.getElementById("clearno").addEventListener("click", function () { cf.hidden = true; clr.hidden = false; clr.focus(); });
    document.getElementById("clearyes").addEventListener("click", function () {
      state.read = {}; state.notes = {}; save();
      rows.forEach(function (r) {
        var ta = r.querySelector("textarea"), box = r.querySelector(".note"), b = r.querySelector(".nb");
        if (ta) ta.value = "";
        if (box) box.hidden = true;
        if (b) b.setAttribute("aria-expanded", "false");
      });
      cf.hidden = true; clr.hidden = false;
      refresh(); say("Đã xóa đánh dấu.");
    });
  }
  refresh();

  /* side list: mark the section in view (decoration only) */
  if ("IntersectionObserver" in window) {
    all(".oside").forEach(function (nav) {
      var links = all("button[data-jump]", nav);
      var targets = links.map(function (a) { return document.getElementById(a.getAttribute("data-jump")); });
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          var k = targets.indexOf(en.target);
          links.forEach(function (a, i) { a.classList.toggle("on", i === k); });
        });
      }, { rootMargin: "-20% 0px -70% 0px" });
      targets.forEach(function (t) { if (t) io.observe(t); });
    });
  }

  /* larger view of a page or figure, inside the page */
  var lb = document.getElementById("lb");
  var shots = all("[data-big]"), at = -1, opener = null;
  function openAt(k) {
    if (!lb || k < 0 || k >= shots.length) return;
    at = k;
    var s = shots[k];
    lb.querySelector("img").src = s.getAttribute("data-big");
    lb.querySelector("img").alt = s.getAttribute("data-cap") || "";
    lb.querySelector(".lbcap").textContent = s.getAttribute("data-cap") || "";
    var grp = s.getAttribute("data-group");
    lb.querySelector(".lbprev").disabled = !(k > 0 && shots[k - 1].getAttribute("data-group") === grp);
    lb.querySelector(".lbnext").disabled = !(k + 1 < shots.length && shots[k + 1].getAttribute("data-group") === grp);
    lb.hidden = false;
    lb.querySelector(".lbimg").scrollTop = 0;
    lb.querySelector(".lbclose").focus();
  }
  function closeLb() { if (!lb) return; lb.hidden = true; if (opener) opener.focus(); }
  shots.forEach(function (s, k) { s.addEventListener("click", function () { opener = s; openAt(k); }); });
  if (lb) {
    lb.querySelector(".lbclose").addEventListener("click", closeLb);
    lb.querySelector(".lbprev").addEventListener("click", function () { openAt(at - 1); });
    lb.querySelector(".lbnext").addEventListener("click", function () { openAt(at + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target.classList.contains("lbimg")) closeLb(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") closeLb();
      else if (e.key === "ArrowRight" && !lb.querySelector(".lbnext").disabled) openAt(at + 1);
      else if (e.key === "ArrowLeft" && !lb.querySelector(".lbprev").disabled) openAt(at - 1);
    });
  }
  route();
})();
"""


# ---------------------------------------------------------------------------
# Page assembly
# ---------------------------------------------------------------------------

def build_page(sections_dir: Path, out_dir: Path) -> tuple[str, dict]:
    src = SRC.read_text(encoding="utf-8")
    blocks = parse_markdown(src)
    check_coverage(src, blocks)
    doc_title, preamble, sections = split_sections(blocks)

    known: dict[str, Section] = {k: find_section(sections, k) for k in SECTION_KEYS}
    extras = [s for s in sections if s not in known.values()]

    # Phases
    sec_ph = known["phases"]
    ph_table, phases = first_table(sec_ph, ["#", "Phase", "Nội dung của phase", "Trạng thái"])
    for p in phases:
        if not re.fullmatch(r"\d+", p["#"].strip()):
            raise OutlineError(f"Phase có số không hợp lệ: '{p['#']}'.")
        if p["Trạng thái"].strip() not in PHASE_STATUS:
            warn(f"phase {p['#']}: trạng thái lạ '{p['Trạng thái']}'")
    nums = [p["#"].strip() for p in phases]
    for need in ("1", "2", "3", "4"):
        if need not in nums:
            raise OutlineError(f"Bảng phase thiếu phase {need}.")
    default_phase = next((p["#"].strip() for p in phases if p["Trạng thái"].strip() != "xong"), nums[-1])
    ph_other = [b for b in sec_ph.blocks if b is not ph_table]
    ph_legend = [b for b in ph_other if "%% P" not in b.text]
    ph_markers = [b for b in ph_other if "%% P" in b.text]

    # Story
    story_blocks = known["story"].blocks
    if not any(b.kind == "para" for b in story_blocks):
        raise OutlineError("Phần 'Câu chuyện' không có đoạn văn nào.")

    # Structure and budget
    sec_b = known["budget"]
    st_cols = ["#", "Section", "Subsections", "Floats", "v1", "v2", "Trạng thái"]
    st_table, st_rows = first_table(sec_b, st_cols)
    total = next((r for r in st_rows if r["Section"].strip() == "Tổng"), None)
    if total is None:
        raise OutlineError("Bảng cấu trúc thiếu hàng 'Tổng'.")
    body_rows = [r for r in st_rows if r is not total]
    before = [b for b in sec_b.blocks[:sec_b.blocks.index(st_table)]]
    after = [b for b in sec_b.blocks[sec_b.blocks.index(st_table) + 1:]]
    capm = re.search(r"Trần\s+(\d+(?:\.\d+)?)\s+trang", " ".join(b.text for b in sec_b.blocks if b.kind == "para"))
    if not capm:
        raise OutlineError("Không tìm thấy 'Trần N trang' trong phần cấu trúc và ngân sách trang.")
    cap = float(capm.group(1))
    for col in ("v1", "v2"):
        nums_c = [to_float(r[col]) for r in body_rows]
        s = sum(x for x in nums_c if x is not None)
        t = to_float(total[col])
        if t is not None and abs(s - t) > 0.05:
            warn(f"cột {col}: tổng các hàng {s:.1f} khác hàng Tổng {t:.1f}")

    # Outline
    pre_outline, papers = build_outline(known["outline"], body_rows)
    contrib = None
    for p in papers:
        for para in p.paras:
            # The contributions are the Introduction line that opens with the word and holds a
            # nested list; its id moves when the outline of the Introduction changes.
            if (contrib is None and para.pid and para.pid.startswith("1.") and para.children
                    and (para.lead or para.body or "").lstrip().lower().startswith("contributions")):
                contrib = para
    if contrib is None:
        raise OutlineError("Không tìm thấy danh sách contributions (một dòng của Introduction mở bằng "
                           "'Contributions' và có list con) trong dàn ý.")

    # Open
    open_lists = [b for b in known["open"].blocks if b.kind == "list"]
    if not open_lists:
        raise OutlineError("Phần 'Open' không có list.")
    open_items = open_lists[0].items
    submit_item = next((it for it in open_items if it.text.startswith("Trước khi nộp")), None)
    if submit_item is None:
        warn("không có mục 'Trước khi nộp' trong Open; checklist format để trống")

    # Floats
    fl_table, fl_rows = first_table(known["floats"], ["Số", "Nội dung", "File"])

    # Written text
    numbers = load_numbers(NUMBERS_MD)
    settings = load_settings(SETTINGS_TEX)
    written, written_where, covered = read_written(sections_dir)
    tex = TexRenderer(numbers, settings)

    build = read_build(out_dir)
    assets: list[str] = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    phase_by_num = {p["#"].strip(): p for p in phases}

    # ----- render panels -----
    def phase_head(n: str) -> str:
        p = phase_by_num[n]
        extra = "".join(f'<div class="pextra"><b>{inline(k)}:</b> {inline(v)}</div>'
                        for k, v in p.items() if k not in ("#", "Phase", "Nội dung của phase", "Trạng thái") and v)
        return (f'<div class="panel"><div class="phead"><span class="pnum">Phase {esc(n)}</span>'
                f'<h2>{inline(p["Phase"])}</h2>{pill(p["Trạng thái"], PHASE_STATUS)}</div>'
                f'<p class="pdesc">{inline(p["Nội dung của phase"])}</p>{extra}</div>')

    def panel(anchor: str, title: str, inner: str, sub: str = "") -> str:
        s = f'<span class="sub">{sub}</span>' if sub else ""
        return f'<section class="panel" id="{anchor}"><h2>{title}{s}</h2>{inner}</section>'

    # Phase 1: frame
    p1 = [phase_head("1")]
    p1.append(panel("f-story", "Câu chuyện",
                    "".join(f'<p class="story">{inline(b.text)}</p>' if b.kind == "para" else render_blocks([b])
                            for b in story_blocks)))
    p1.append(panel("f-contrib", "Contributions",
                    f'<p class="muted small">Theo dòng {esc(contrib.pid)} của dàn ý: {inline(contrib.lead or "")}{esc(contrib.lead_punct)} {inline(contrib.body)}</p>'
                    + f'<div class="prose-block contrib-wrap">{render_items(contrib.children, contrib.children_ordered)}</div>'))
    p1.append(panel("f-rq", inline(re.sub(r"^\d+\.\s*", "", known["rq"].title)), render_blocks(known["rq"].blocks)))
    p1.append(panel("f-pf", inline(re.sub(r"^\d+\.\s*", "", known["pf"].title)),
                    f'<div class="prose-block">{render_blocks(known["pf"].blocks)}</div>'))
    p1.append(panel("f-budget", "Cấu trúc và ngân sách trang",
                    f'<div class="prose-block">{render_blocks(before)}</div>'
                    + render_budget(body_rows, total, cap)
                    + f'<div class="prose-block" style="margin-top:12px">{render_blocks(after)}</div>'))

    # Phase 2: outline
    n_paras = {p.label: len([x for x in p.paras if x.pid]) for p in papers}
    total_paras = sum(n_paras.values())
    links2 = [(f"o-{p.anchor}", inline(p.label), str(n_paras[p.label])) for p in papers]
    links2 += [("o-floats", "Floats", "sep"), ("o-open", "Open", str(len(open_items)))]
    links2 += [(f"o-x{k}", inline(s.title), "") for k, s in enumerate(extras)]
    tool = (f'<div class="panel"><div class="tool">'
            f'<button type="button" class="openlink" data-jump="o-open">{len(open_items)} mục chờ bạn quyết</button>'
            f'<span class="prog" id="prog">đã đọc 0/{total_paras}</span>'
            f'<span class="pbar"><i id="pbar"></i></span>'
            f'<button type="button" class="btn" id="copynotes">Copy nhận xét</button>'
            f'<button type="button" class="btn danger" id="clearmarks">Xóa đánh dấu</button>'
            f'<span class="confirm" id="clearconfirm" hidden>Xóa mọi dấu đã đọc và ghi chú?'
            f'<button type="button" class="btn danger" id="clearyes">Xóa</button>'
            f'<button type="button" class="btn" id="clearno">Hủy</button></span>'
            f'<label><input type="checkbox" id="showuses" checked> hiện phần Dùng</label>'
            f'</div><div class="toolmsg" id="toolmsg" role="status"></div>'
            f'<div class="copybox" id="copybox" hidden><textarea id="copytext" aria-label="Nhận xét để copy" readonly></textarea></div>'
            f'<div class="intro">{render_blocks(preamble)}{render_blocks(pre_outline)}</div></div>')
    cards2 = "".join(render_outline_card(p) for p in papers)
    open_rows = []
    for k, it in enumerate(open_items, 1):
        rid = f"Open {it.number or k}"
        open_rows.append(
            f'<div class="para" id="o-open-{k}" data-rid="{esc(rid)}"><div class="pid">{esc(str(it.number or k))}</div>'
            f'<div class="pbody"><p>{inline(it.text, True)}</p>{render_items(it.children, it.children_ordered, True)}'
            f'<div class="note" hidden><textarea aria-label="Ghi chú cho {esc(rid)}" placeholder="Quyết định hoặc nhận xét cho mục {k}"></textarea></div></div>'
            f'<div class="pact"><button type="button" class="nb" aria-expanded="false">ghi chú</button></div></div>')
    open_other = [b for b in known["open"].blocks if b is not open_lists[0]]
    floats_html = panel("o-floats", inline(re.sub(r"^\d+\.\s*", "", known["floats"].title)), render_blocks(known["floats"].blocks))
    open_html = panel("o-open", "Open", f'<p class="intro">Các mục chờ bạn quyết. Ghi chú ở đây cũng vào nút Copy nhận xét (dạng <code>Open 1: ...</code>).</p>'
                      f'<div class="olist">{"".join(open_rows)}</div>{render_blocks(open_other)}', f"{len(open_items)} mục")
    extras_html = "".join(panel(f"o-x{k}", inline(s.title), render_blocks(s.blocks)) for k, s in enumerate(extras))
    p2 = (phase_head("2") + '<div class="olayout">' + side_nav(links2, "Mục lục dàn ý")
          + f'<div class="omain">{tool}{cards2}{floats_html}{open_html}{extras_html}</div></div>')

    # Phase 3: written paragraphs
    cards3 = []
    w_done = w_total = 0
    per_written: dict[str, tuple[int, int]] = {}
    known_units: set[str] = set()
    for p in papers:
        h, d, t = render_written_card(p, written, covered, tex)
        cards3.append(h)
        w_done += d
        w_total += t
        per_written[p.label] = (d, t)
        known_units.update(uid for uid, _ in written_units(p))
    stray = {k: v for k, v in written.items() if k not in known_units}
    for k, first in covered.items():
        if k not in known_units:
            warn(f"marker của bước {first} ({written_where.get(first, '?')}) ghi id '{k}', không khớp id nào của dàn ý")
    for k in stray:
        warn(f"marker '%% P {k}' ({written_where[k]}) không khớp id nào của dàn ý")
    stray_html = ""
    if stray:
        stray_html = panel("w-stray", "Văn có marker không khớp dàn ý", "".join(
            f'<div class="para wrow"><div class="pid">{esc(k)}</div><div class="pbody">'
            f'<div class="oline"><p>{esc(written_where[k])}</p></div><div class="prose">{tex.blocks(v)}</div></div><div></div></div>'
            for k, v in stray.items()))
    links3 = [(f"w-{p.anchor}", inline(p.label), f"{per_written[p.label][0]}/{per_written[p.label][1]}") for p in papers]
    if stray:
        links3.append(("w-stray", "Không khớp", "sep"))
    notice = ("" if written else
              '<p class="notice">Chưa có đoạn nào của v2: các file <code>sections/*.tex</code> chưa có marker <code>%% P &lt;id&gt;</code>, nên mọi bước đang là "chưa viết".</p>')
    w_head = (f'<div class="panel"><div class="tool"><span class="prog">đã viết {w_done}/{w_total}</span>'
              f'<span class="pbar"><i style="width:{(100 * w_done / w_total) if w_total else 0:.1f}%"></i></span></div>'
              f'{notice}<div class="intro">{render_blocks(ph_markers)}'
              f'<p>Mỗi đoạn mang marker <code>%% P &lt;id&gt;</code> của bước nó làm; đoạn làm hai bước ghi cả hai id. Abstract là một đoạn (<code>%% P A</code>) gồm các ý A.1 đến A.5. Số trong văn lấy từ <code>generated/numbers.md</code> và <code>generated/settings.tex</code>; công thức để nguyên LaTeX.</p></div></div>')
    p3 = (phase_head("3") + '<div class="olayout">' + side_nav(links3, "Mục lục phần đã viết")
          + f'<div class="omain">{w_head}{"".join(cards3)}{stray_html}</div></div>')

    # Phase 4: laid-out paper
    if build is None:
        build_html = '<p class="notice">chưa có bản build</p>'
        pages_html = '<p class="muted">chưa có bản build</p>'
    else:
        pages = build["pages"]
        t2 = to_float(total["v2"])
        bars = [("Bản build hiện tại", pages, "vb"), ("Kế hoạch v2", t2, "v2")]
        scale = max([cap] + [v for _, v, _ in bars if v]) * 1.08
        capx = 100 * cap / scale
        rows_b = "".join(
            f'<div class="bt"><span class="blab">{esc(lbl)}</span><div class="tr">'
            + (f'<i class="{cls}" style="width:{100 * v / scale:.1f}%"></i>' if v else '<span class="btxt">không rõ</span>')
            + f'</div><span class="bv">{esc(f"{v:g}") if v else ""}</span></div>' for lbl, v, cls in bars)
        capcalc = f"calc(136px + (100% - 176px) * {capx / 100:.4f})"
        bar_html = (f'<div class="budget"><div class="brow tot one"><div class="bb">'
                    f'<div class="capl" style="left:{capcalc}">trần {cap:g}</div>'
                    f'{rows_b}<b class="capm" style="left:{capcalc}"></b></div></div></div>')
        sec_rows = []
        used = set()
        for r in body_rows:
            name = f"{r['#']} {r['Section']}".strip()
            match = None
            if r["#"].strip():
                for b in build["sections"]:
                    if b["title"].lower().startswith(r["Section"].lower()) and b["num"] not in used:
                        match = b
                        break
            if match:
                used.add(match["num"])
            bcell = (f'{esc(match["num"])} {esc(match["title"])}' if match else '<span class="muted">không có</span>')
            pcell = esc(str(match["page"])) if match else ""
            sec_rows.append(f"<tr><td>{inline(name)}</td><td class='n'>{esc(r['v2'])}</td><td>{bcell}</td><td class='n'>{pcell}</td></tr>")
        for b in build["sections"]:
            if b["num"] not in used:
                sec_rows.append(f"<tr><td class='muted'>không có trong v2</td><td></td><td>{esc(b['num'])} {esc(b['title'])}</td><td class='n'>{b['page']}</td></tr>")
        sec_rows.append(f"<tr class='tot'><td>Tổng</td><td class='n'>{esc(total['v2'])}</td><td>bản build</td><td class='n'>{esc(str(pages)) if pages else ''} trang</td></tr>")
        aux_note = "" if build["sections"] else '<p class="muted small">Không đọc được trang bắt đầu của section (thiếu <code>build/main.aux</code>).</p>'
        build_html = (f'<p class="notice">Bản build hiện tại vẫn là v1 cho đến khi có chữ của v2.</p>'
                      f'<p>Bản build có <b>{esc(str(pages)) if pages else "không rõ số"} trang</b>; kế hoạch v2 {esc(total["v2"])} trang, trần {cap:g}.</p>'
                      f'{bar_html}{aux_note}'
                      f'<div class="tw" style="margin-top:10px"><table><thead><tr><th>Section (v2)</th><th class="n">v2 kế hoạch</th>'
                      f'<th>Section trong bản build</th><th class="n">Trang bắt đầu</th></tr></thead><tbody>{"".join(sec_rows)}</tbody></table></div>')
        starts: dict[int, list[str]] = {}
        for b in build["sections"]:
            starts.setdefault(b["page"], []).append(f'{b["num"]} {b["title"]}')
        n_img = len(build["images"])
        cells = []
        for k, rel in enumerate(build["images"], 1):
            secs = starts.get(k, [])
            cap_txt = f"Trang {k}" + (f" / {pages}" if pages else "") + (": " + ", ".join(secs) if secs else "")
            chips = "".join(f"<span>{esc(s)}</span>" for s in secs)
            cells.append(f'<button type="button" class="pg" data-big="{esc(rel)}" data-group="pages" data-cap="{esc(cap_txt)}">'
                         f'<img src="{esc(rel)}" alt="{esc(cap_txt)}" decoding="async">'
                         f'<span class="pgn">trang {k}</span><span class="pgs">{chips}</span></button>')
        if not cells:
            pages_html = '<p class="muted">Không vẽ được trang (thiếu pdftoppm).</p>'
        else:
            capped = (f'<p class="notice">Chỉ hiện {n_img} trang đầu: một lần publish nhận tối đa 255 file.</p>'
                      if build["capped"] else "")
            pages_html = (f'<p class="muted small">Bấm vào một trang để xem lớn hơn; nhãn dưới trang là section bắt đầu ở trang đó.</p>'
                          f'{capped}<div class="pages">{"".join(cells)}</div>')
    fl_head = "".join(f"<th>{inline(h)}</th>" for h in fl_table.header) + "<th>Hình</th>"
    fl_body = []
    for r in fl_table.rows:
        cells_f = dict(zip(fl_table.header, r))
        thumbs = []
        for name in re.findall(r"`([^`]+)`", cells_f["File"]):
            t = find_thumb(name, out_dir)
            if t:
                assets.append(t)
                cap_txt = f'{cells_f["Số"]}: {cells_f["Nội dung"]}'
                thumbs.append(f'<button type="button" class="thumbbtn" data-big="{esc(t)}" data-group="figs" data-cap="{esc(cap_txt)}">'
                              f'<img class="thumb" src="{esc(t)}" alt="{esc(name)}" decoding="async"></button>')
        thumb = "".join(thumbs) or '<span class="muted small">chưa có ảnh xem trước</span>'
        fl_body.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + f"<td>{thumb}</td></tr>")
    fl_other = [b for b in known["floats"].blocks if b is not fl_table]
    floats4 = (f'<div class="tw"><table><thead><tr>{fl_head}</tr></thead><tbody>{"".join(fl_body)}</tbody></table></div>'
               f'<div class="prose-block small muted" style="margin-top:8px">{render_blocks(fl_other)}</div>')
    if submit_item:
        rest = re.sub(r"^Trước khi nộp:?\s*", "", submit_item.text).rstrip(".")
        parts = [x.strip() for x in rest.split(";") if x.strip()]
        check_html = (f'<p class="muted small">Từ mục {submit_item.number or ""} của Open.</p>'
                      f'<ul class="checklist">{"".join(f"<li>{inline(x)}</li>" for x in parts)}</ul>')
    else:
        check_html = '<p class="muted">Mục "Trước khi nộp" không còn trong Open.</p>'
    p4 = (phase_head("4")
          + panel("l-build", "Số trang", build_html)
          + panel("l-pages", "Các trang của bản build", pages_html)
          + panel("l-floats", "Floats", floats4)
          + panel("l-check", "Format trước khi nộp", check_html))
    if build:
        assets.extend(build["images"])

    extra_panels = {"1": "".join(p1), "2": p2, "3": p3, "4": p4}

    # Results: generated/results.md, one panel per section of the file
    if RESULTS_MD.is_file():
        rblocks = parse_markdown(RESULTS_MD.read_text(encoding="utf-8"))
        rtitle, rintro, rsecs = "Kết quả", [], []
        for b in rblocks:
            if b.kind == "heading" and b.level == 1:
                rtitle = b.text
            elif b.kind == "heading" and b.level == 2:
                rsecs.append((b.text, []))
            elif rsecs:
                rsecs[-1][1].append(b)
            else:
                rintro.append(b)
        rintro = [b for b in rintro if not b.text.startswith("Mục lục")]
        rlinks = [(f"r-{k}", inline(t), "") for k, (t, _) in enumerate(rsecs)]
        rstamp = datetime.fromtimestamp(RESULTS_MD.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        rhead = (f'<div class="panel"><div class="phead"><span class="pnum">Kết quả</span><h2>{inline(rtitle)}</h2>'
                 f'<span class="pill muted">ghi lúc {esc(rstamp)}</span></div>'
                 f'<div class="prose-block small">{render_blocks(rintro)}</div></div>')
        rbody = "".join(panel(f"r-{k}", inline(t), render_blocks(bs)) for k, (t, bs) in enumerate(rsecs))
        extra_panels[RESULTS_TAB] = (rhead + '<div class="olayout">' + side_nav(rlinks, "Mục lục kết quả")
                                     + f'<div class="omain res">{rbody}</div></div>')
    else:
        warn(f"không có {RESULTS_MD}: chạy make numbers trong paper/manuscript")
        extra_panels[RESULTS_TAB] = '<div class="panel"><p class="muted">Chưa có <code>generated/results.md</code>.</p></div>'
    steps = []
    for p in phases:
        n = p["#"].strip()
        on = n == default_phase
        steps.append(
            f'<button type="button" class="step s-{PHASE_STATUS.get(p["Trạng thái"].strip(), "muted")}" role="tab" '
            f'id="tab-{esc(n)}" data-phase="{esc(n)}" data-name="{esc(p["Phase"])}" aria-controls="panel-{esc(n)}" '
            f'aria-selected="{"true" if on else "false"}" tabindex="{0 if on else -1}"><span class="sn">Phase {esc(n)}</span>'
            f'<span class="st">{inline(p["Phase"])}</span>{pill(p["Trạng thái"], PHASE_STATUS)}</button>')
    steps.append(
        f'<button type="button" class="step s-ok" role="tab" id="tab-{RESULTS_TAB}" data-phase="{RESULTS_TAB}" '
        f'data-name="Kết quả" aria-controls="panel-{RESULTS_TAB}" aria-selected="false" tabindex="-1">'
        f'<span class="sn">Số liệu</span><span class="st">Kết quả</span><span class="pill muted">make numbers</span></button>')
    panels_html = "".join(
        f'<section class="phase" id="panel-{esc(n)}" data-phase="{esc(n)}" role="tabpanel" aria-labelledby="tab-{esc(n)}"'
        f'{"" if n == default_phase else " hidden"}>{extra_panels[n] if n in extra_panels else phase_head(n)}</section>'
        for n in nums + [RESULTS_TAB])
    cur_name = phase_by_num[default_phase]["Phase"]
    page = f"""<title>{esc(PAGE_TITLE)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>{CSS}</style>
<nav class="nav" aria-label="Trang"><div class="wrap">
<span class="brand">FedExec-SQL v2</span>
<span class="cur" id="curphase">{esc(cur_name)}</span>
<span class="stamp">Cập nhật {esc(now)}</span>
</div></nav>
<div class="wrap">
<header class="top"><h1>{esc(PAGE_TITLE)}</h1>
<div class="src">Cập nhật {esc(now)} · Nguồn: <code>{esc(SOURCE_LABEL)}</code> ({inline(doc_title)})</div>
<div class="steps" role="tablist" aria-label="Các phase" style="--n:{len(phases) + 1}">{"".join(steps)}</div>
<div class="legend">{render_blocks(ph_legend)}</div>
</header>
<main id="app" data-default-phase="{esc(default_phase)}">{panels_html}</main>
</div>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Xem lớn" hidden>
<div class="lbbar"><span class="lbcap"></span><button type="button" class="lbprev">Trước</button><button type="button" class="lbnext">Sau</button><button type="button" class="lbclose">Đóng</button></div>
<div class="lbimg"><img alt=""></div>
</div>
<script>{JS}</script>
"""
    stats = {
        "phases": len(phases),
        "default_phase": default_phase,
        "sections": [(p.label, n_paras[p.label]) for p in papers],
        "paragraphs": total_paras,
        "open": len(open_items),
        "written": (w_done, w_total),
        "written_per": per_written,
        "markers": len(written),
        "unknown_tex": dict(tex.unknown),
        "build_pages": build["pages"] if build else None,
        "page_images": len(build["images"]) if build else 0,
        "extras": [s.title for s in extras],
        "assets": sorted(set(assets)),
    }
    return page, stats


PREVIEW_HEAD = ('<!doctype html><html lang="vi"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sections-dir", type=Path, default=SECTIONS_DIR,
                    help="thư mục chứa các file .tex có marker '%%%% P <id>' (mặc định: paper/manuscript/sections)")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR,
                    help="thư mục ra (mặc định: paper/notes/writing_page)")
    args = ap.parse_args()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    # The two image folders are rebuilt on every run. Only a folder this tool wrote before
    # (or an empty one) is accepted, so that another "figures" folder is never deleted.
    if any(out_dir.iterdir()) and not (out_dir / "preview.html").is_file():
        print(f"Lỗi: {out_dir} không rỗng và không phải thư mục do tool này ghi ra.", file=sys.stderr)
        return 1
    for sub in ("pages", "figures"):
        if (out_dir / sub).is_dir():
            shutil.rmtree(out_dir / sub)
    try:
        page, st = build_page(args.sections_dir.resolve(), out_dir)
    except (OutlineError, OSError, subprocess.CalledProcessError) as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 1
    for ch, name in (("\u2014", "em dash"),):
        if ch in page:
            print(f"Lỗi: trang có {name}", file=sys.stderr)
            return 1
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    (out_dir / "preview.html").write_text(PREVIEW_HEAD + page + "</body></html>\n", encoding="utf-8")
    size = sum(f.stat().st_size for f in out_dir.rglob("*") if f.is_file() and f.name != "preview.html")
    print(f"Đã ghi {out_dir}/index.html, preview.html và {len(st['assets'])} file ảnh ({size / 1e6:.1f} MB tính cả index.html)")
    print(f"phases: {st['phases']} (mặc định mở phase {st['default_phase']})")
    print(f"sections trong dàn ý: {len(st['sections'])}")
    for label, n in st["sections"]:
        d, t = st["written_per"][label]
        print(f"  {label}: {n} bước, đã viết {d}/{t}")
    print(f"tổng số bước: {st['paragraphs']}")
    print(f"mục Open: {st['open']}")
    print(f"đã viết: {st['written'][0]}/{st['written'][1]} (marker tìm thấy: {st['markers']})")
    if st["unknown_tex"]:
        print("lệnh LaTeX để nguyên: " + ", ".join(f"{k} x{v}" for k, v in sorted(st["unknown_tex"].items())))
    print(f"bản build: {st['build_pages'] if st['build_pages'] is not None else 'không có'} trang, "
          f"{st['page_images']} ảnh trang")
    if st["extras"]:
        print("phần khác của OUTLINE.md (hiện ở phase 2): " + "; ".join(st["extras"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
