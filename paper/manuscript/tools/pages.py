"""Print the page count of a build from its LaTeX log, against what the journal sets.

    python3 tools/pages.py build/main.log

CMC has no page limit; its fee covers 15 pages and each further page is charged
(paper/notes/JOURNAL_BAR.md, section 1).
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

FEE_PAGES = 15


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("log")
    args = ap.parse_args()
    log = Path(args.log).read_text(encoding="latin-1")
    m = re.search(r"Output written on .*?\((\d+) pages?", log, flags=re.S)
    if not m:
        raise SystemExit("no page count in the log")
    pages = int(m.group(1))
    print(f"{pages} pages (no limit; the fee covers {FEE_PAGES}, {max(pages - FEE_PAGES, 0)} above)")


if __name__ == "__main__":
    main()
