"""Committed predictions of the arms of WANT read as `overview_results.py` reads them.
Used by report.py: causes of the execution errors (LAB_LOG.md, 2026-12-09)."""
import os
import csv, json, sys
from pathlib import Path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import overview_results as o
csv.field_size_limit(10**9)
WANT = ({(d, l, 4) for d in ("bird", "spider") for l in ("fedavg", "k2", "rft", "feddpo", "nonll", "fixed")}
        | {(d, l, 3) for d in ("bird", "spider") for l in ("k2", "feddpo")})
def load():
    out = {}
    for m in sorted(o.RESULTS.glob("*/metrics.json")):
        d = json.loads(m.read_text())
        ds = o.DATASET_OF_SET.get(Path(d.get("eval_set","")).as_posix())
        if ds not in ("bird","spider"): continue
        if o.MODEL_SHORT.get(d.get("model")) != "qwen15" or int(d.get("seed",0)) != 0: continue
        for arm in d["arms"]:
            stem = arm.removesuffix("_vllm_inproc")
            if stem not in o.ARMS: continue
            line, r = o.ARMS[stem]
            if (ds,line,r) not in WANT: continue
            p = m.parent/"predictions"/f"{arm}.csv"
            with open(p, newline="") as h:
                rows = {row["row_id"]: row for row in csv.DictReader(h)}
            key=(ds,line,r)
            assert key not in out, (key, p)
            out[key] = (p, rows)
    return out
if __name__ == "__main__":
    for k,(p,rows) in sorted(load().items()):
        kinds=[o.failure(r) for r in rows.values()]
        print(k, len(rows), "err", sum(x in("exec_error","cut") for x in kinds), "cut", kinds.count("cut"), "wr", kinds.count("wrong_result"), p.parent.parent.name)
