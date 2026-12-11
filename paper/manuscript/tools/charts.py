#!/usr/bin/env python3
"""Draw the result charts of the paper from the committed evaluations.

  fig_rounds   Fig. 3: EX by round, FedAvg SFT, FedDPO and the method, with centralized SFT as a
               horizontal line, BIRD dev and Spider test
  fig_cost     Fig. 4: EX by the GPU minutes of one client summed over the rounds, FedAvg SFT to its
               fifth round and the method, BIRD dev and Spider test (the minutes of Table 7)
  fig_errors_rounds  Fig. S2: execution errors and incorrect results by round (the Supplementary
               Materials)

The points come from `curves()` and `cost_curve()` of paper_numbers.py. The figure rules of CMC
(paper/figures/STYLE.md) are built in: 165.1 mm wide (the text width, printed at 1:1), at
most 200 mm high, parts lettered A and B; Arial of one size (8 pt), lines of 0.5 pt or more,
no title inside the figure, series told apart by marker, dash and shade as well as colour,
vector PDF with the fonts embedded. The script stops if Arial is not found or a font is not
embedded.

    uv run --no-project --with matplotlib==3.10.8 python tools/charts.py
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.ticker import MaxNLocator  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import paper_numbers as pn  # noqa: E402

FIG = HERE.parent / "figures"
MM = 1 / 25.4
WIDTH, MAX_HEIGHT = 165.1, 200  # mm
LETTERS = "AB"
FONT, SIZE = "Arial", 8
# STYLE.md: FedAvg SFT has the blue of the diagrams, the method its violet; no line is grey
BLUE, AMBER, METHOD, INK = "#0284C7", "#D97706", "#7C3AED", "#000000"
DARK, GRID, AXIS = "#27272A", "#D4D4D8", "#71717A"
# a stacked bar has two shades of its line: the deeper one for the part the figure is about
BLUE_FILL, METHOD_FILL = "#BAE6FD", "#DDD6FE"
BLUE_DEEP, METHOD_DEEP = "#38BDF8", "#8B5CF6"
SETS = [("bird", "BIRD dev"), ("spider", "Spider test")]
SERIES = {
    "fedavg": {"label": "FedAvg SFT", "color": BLUE, "fill": BLUE_FILL, "deep": BLUE_DEEP, "marker": "o",
               "dash": "solid", "width": 1.4, "size": 4.5},
    "feddpo": {"label": "FedDPO", "color": AMBER, "marker": "^", "dash": (0, (3.5, 1.5)), "width": 1.4, "size": 5},
    "k2": {"label": "FedExec-SQL", "color": METHOD, "fill": METHOD_FILL, "deep": METHOD_DEEP, "marker": "s",
           "dash": "solid", "width": 2.0, "size": 5},
}
# centralized SFT, a horizontal dotted line: a reference, not a federated line
CENTRAL = {"label": "Centralized SFT", "color": DARK, "dash": (0, (1, 1.8))}
# a count inside a bar is moved down by 0.8 pt: digits have no descender, so this centres them on the segment
DIGITS = -0.8


def style() -> None:
    path = font_manager.findfont(FONT, fallback_to_default=False)
    if "arial" not in Path(path).name.lower():
        raise SystemExit(f"STOP: {FONT} not found (got {path})")
    plt.rcParams.update({
        "font.family": FONT, "font.size": SIZE, "axes.labelsize": SIZE, "axes.titlesize": SIZE,
        "xtick.labelsize": SIZE, "ytick.labelsize": SIZE, "legend.fontsize": SIZE,
        "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": AXIS,
        "axes.linewidth": 0.5, "xtick.major.width": 0.5, "xtick.major.size": 2.5, "ytick.major.size": 0,
        "lines.linewidth": 1.0, "grid.linewidth": 0.5, "grid.color": GRID,
        "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "legend.frameon": False, "savefig.transparent": False,
    })


def letter(ax, ch: str, name: str) -> None:
    """Part letter at the top left, with the name of the set 14 pt to the right of it (panels may differ in width)."""
    ax.text(0.0, 1.04, ch, transform=ax.transAxes, fontweight="bold", ha="left", va="bottom")
    ax.annotate(name, (0.0, 1.04), xycoords="axes fraction", xytext=(14, 0), textcoords="offset points",
                ha="left", va="bottom")


def frame(ax) -> None:
    """Horizontal grid under the data, no vertical axis line; the tick labels of the x axis keep their colour."""
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", color=AXIS)
    ax.set_xlabel("Round")


def fig_rounds(data: dict):
    h = 58  # mm; panels tall enough that the lines stand apart at rounds 3 and 4
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH * MM, h * MM))
    handles: dict = {}
    for ax, (ds, name), ch in zip(axes, SETS, LETTERS):
        if data[ds]["central"] is not None:
            handles[CENTRAL["label"]] = ax.axhline(data[ds]["central"], color=CENTRAL["color"], linestyle=CENTRAL["dash"],
                                                   linewidth=1.0, zorder=1)
        for line in ("fedavg", "feddpo", "k2"):
            s, pts = SERIES[line], data[ds][line]
            handles[s["label"]], = ax.plot([p["r"] for p in pts], [p["ex"] for p in pts], color=s["color"],
                                           marker=s["marker"], linestyle=s["dash"], linewidth=s["width"],
                                           markersize=s["size"], markeredgecolor="white", markeredgewidth=0.7,
                                           # a line that continues from FedAvg SFT starts at its marker, drawn on top
                                           markevery=slice(0 if line == "fedavg" else 1, None),
                                           zorder={"feddpo": 2, "k2": 3, "fedavg": 4}[line])
        # the difference to FedAvg SFT at the last round both have, as a bracket beside the two points
        last = data[ds]["k2"][-1]
        base = next(p for p in data[ds]["fedavg"] if p["r"] == last["r"])
        x, lo, hi = last["r"] + 0.2, base["ex"], last["ex"]
        ax.plot([x - 0.06, x, x, x - 0.06], [lo, lo, hi, hi], color=INK, linewidth=0.6, solid_capstyle="butt", zorder=5)
        ax.annotate(f"+{round(hi, 2) - round(lo, 2):.2f}", (x, (lo + hi) / 2), xytext=(3, DIGITS), textcoords="offset points",
                    ha="left", va="center", fontweight="bold")
        rounds = range(0, max(p["r"] for p in data[ds]["fedavg"]) + 1)
        ax.set_xticks(rounds)
        ax.set_xlim(-0.25, max(rounds[-1] + 0.25, last["r"] + 0.95))  # room for the bracket and its number
        ax.yaxis.set_major_locator(MaxNLocator(steps=[1, 2, 5, 10]))  # whole points; no step of 2.5 on the taller axis
        frame(ax)
        letter(ax, ch, name)
    axes[0].set_ylabel("EX (%)")
    order = [x for x in ("FedAvg SFT", "FedDPO", CENTRAL["label"], "FedExec-SQL") if x in handles]
    fig.legend([handles[x] for x in order], order, loc="lower center", ncol=4,
               handlelength=2.6, columnspacing=1.6, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(pad=0.3, w_pad=1.2, rect=(0, 6.4 / h, 1, 1))
    return fig


def fig_cost(data: dict):
    """EX against the GPU minutes of one client summed over the rounds so far; each marker is a round,
    numbered above it."""
    h = 58  # mm, as Fig. 3
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH * MM, h * MM))
    handles: dict = {}
    for ax, (ds, name), ch in zip(axes, SETS, LETTERS):
        for line in ("fedavg", "k2"):
            s, pts = SERIES[line], data[ds][line]
            handles[s["label"]], = ax.plot([p["gpu"] for p in pts], [p["ex"] for p in pts], color=s["color"],
                                           marker=s["marker"], linestyle=s["dash"], linewidth=s["width"],
                                           markersize=s["size"], markeredgecolor="white", markeredgewidth=0.7,
                                           # the method continues from FedAvg SFT: its first marker is FedAvg's
                                           markevery=slice(0 if line == "fedavg" else 1, None),
                                           zorder={"k2": 3, "fedavg": 4}[line])
            # the round of each marker: above the FedAvg SFT markers, to the upper left of the method's
            for p in pts[0 if line == "fedavg" else 1:]:
                ax.annotate(str(p["r"]), (p["gpu"], p["ex"]), xytext=(0, 4.5) if line == "fedavg" else (-4, 4),
                            textcoords="offset points", ha="center" if line == "fedavg" else "right", va="bottom",
                            color=s["color"])
        top = max(p["gpu"] for line in ("fedavg", "k2") for p in data[ds][line])
        ax.set_xlim(-0.03 * top, 1.06 * top)
        lo = min(p["ex"] for line in ("fedavg", "k2") for p in data[ds][line])
        hi = max(p["ex"] for line in ("fedavg", "k2") for p in data[ds][line])
        ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.14 * (hi - lo))  # room for the round numbers above
        ax.xaxis.set_major_locator(MaxNLocator(steps=[1, 2, 5, 10]))
        ax.yaxis.set_major_locator(MaxNLocator(steps=[1, 2, 5, 10]))
        frame(ax)
        ax.set_xlabel("GPU minutes per client, cumulative")
        letter(ax, ch, name)
    axes[0].set_ylabel("EX (%)")
    order = ["FedAvg SFT", "FedExec-SQL"]
    fig.legend([handles[x] for x in order], order, loc="lower center", ncol=2,
               handlelength=2.6, columnspacing=1.6, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(pad=0.3, w_pad=1.2, rect=(0, 6.4 / h, 1, 1))
    return fig


def fig_errors_rounds(data: dict):
    # panel widths in proportion to the rounds, so that a bar is as wide in both and its count fits inside it
    n = [len(data[ds]["fedavg"]) for ds, _ in SETS]
    h = 66  # mm; tall enough that the shortest segment holds its count
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH * MM, h * MM), gridspec_kw={"width_ratios": n})
    width = 0.4
    for ax, (ds, name), ch in zip(axes, SETS, LETTERS):
        rounds = [p["r"] for p in data[ds]["fedavg"]]
        both = {p["r"] for p in data[ds]["k2"]} - {pn.WARMUP}   # rounds with a bar of each line
        for line, off in (("fedavg", -width / 2 - 0.015), ("k2", width / 2 + 0.015)):
            s = SERIES[line]
            pts = [p for p in data[ds][line] if line == "fedavg" or p["r"] in both]  # the shared start is drawn once
            x = [p["r"] + (off if p["r"] in both else 0) for p in pts]
            err, wr = [p["err"] for p in pts], [p["wr"] for p in pts]
            # execution errors at the bottom, in the deeper shade, so that those of the two lines share the baseline;
            # the segments are parted by a white line, not outlined
            for low, high, fill in ((0, err, s["deep"]), (err, wr, s["fill"])):
                ax.bar_label(ax.bar(x, high, width, bottom=low, color=fill, edgecolor="white", linewidth=0.8),
                             label_type="center", padding=DIGITS)
        ax.set_xticks(rounds)
        ax.set_xlim(rounds[0] - 0.5, rounds[-1] + 0.5)
        frame(ax)
        letter(ax, ch, name)
    axes[0].set_ylabel("Incorrect predictions")
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=s[shade], edgecolor="none", label=f"{s['label']}, {part}")
               for s in (SERIES["fedavg"], SERIES["k2"])
               for shade, part in (("deep", "execution error"), ("fill", "incorrect result"))]
    fig.legend(handles=handles, loc="lower center", ncol=2, handlelength=1.6, columnspacing=1.6, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(pad=0.3, w_pad=1.2, rect=(0, 9.9 / h, 1, 1))
    return fig


def check_pdf(path: Path) -> None:
    """Size inside the journal limits, every font embedded and Arial."""
    if shutil.which("pdfinfo"):
        info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
        w, h = (float(x) for x in next(l for l in info.splitlines() if l.startswith("Page size")).split()[2:5:2])
        w_mm, h_mm = w / 72 * 25.4, h / 72 * 25.4
        if abs(w_mm - WIDTH) > 0.5 or h_mm > MAX_HEIGHT:
            raise SystemExit(f"STOP: {path.name} is {w_mm:.1f} x {h_mm:.1f} mm")
    if shutil.which("pdffonts"):
        rows = subprocess.run(["pdffonts", str(path)], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
        for line in rows:
            cols = line.split()
            emb = cols[-5]
            if "Arial" not in cols[0] or emb != "yes":
                raise SystemExit(f"STOP: {path.name}: font {cols[0]} (embedded: {emb})")


def main() -> None:
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    style()
    d = pn.Data()
    data = pn.curves(d)
    cost = pn.cost_curve(d, pn.cost_facts())
    FIG.mkdir(exist_ok=True)
    for name, draw, points in (("fig_rounds", fig_rounds, data), ("fig_cost", fig_cost, cost),
                               ("fig_errors_rounds", fig_errors_rounds, data)):
        fig = draw(points)
        out = FIG / f"{name}.pdf"
        fig.savefig(out, metadata={"CreationDate": None, "ModDate": None})
        plt.close(fig)
        check_pdf(out)
        print(out.relative_to(HERE.parent))


if __name__ == "__main__":
    main()
