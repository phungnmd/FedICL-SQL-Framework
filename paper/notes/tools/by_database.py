"""The gain of the method over FedAvg SFT by database of the evaluation set.

Read from the committed predictions the paper uses (both rows after the last
round), through `paper/manuscript/tools/paper_numbers.py`. Prints, for BIRD dev
and Spider test: the difference in EX per database, the difference with each
database left out in turn, the mean of the per-database differences, a
bootstrap interval that resamples databases, and a sign test over databases.
For the notes (`LAB_LOG.md`, 2026-12-01); no number of the paper comes from it.

    python3 paper/notes/tools/by_database.py
"""
import random
import sys
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "manuscript" / "tools"))
import paper_numbers as pn
d = pn.Data()
for ds in ("bird", "spider"):
    a, b = pn.key(ds, "fedavg", pn.ROUNDS), pn.key(ds, "k2", pn.ROUNDS)
    ra, rb = d.rows_of[a], d.rows_of[b]
    first = next(iter(ra.values()))
    dbkey = next(k for k in ("db_id", "db", "database") if k in first)
    per = {}
    for i in ra:
        db = ra[i][dbkey]
        s = per.setdefault(db, [0, 0, 0, 0])  # n, fedavg correct, method correct, discordant net parts
        s[0] += 1; s[1] += ra[i]["ex"] == "1"; s[2] += rb[i]["ex"] == "1"
    n = sum(s[0] for s in per.values()); ca = sum(s[1] for s in per.values()); cb = sum(s[2] for s in per.values())
    full = 100 * (cb - ca) / n
    print(f"\n== {ds}: {len(per)} databases, {n} questions, delta {full:+.2f}")
    pos = sum(s[2] > s[1] for s in per.values()); neg = sum(s[2] < s[1] for s in per.values()); eq = len(per) - pos - neg
    print(f"databases with gain / loss / equal: {pos} / {neg} / {eq}")
    rows = sorted(per.items(), key=lambda kv: -(kv[1][2] - kv[1][1]))
    if ds == "bird":
        for db, s in rows:
            print(f"  {db:28s} n={s[0]:4d} fedavg={100*s[1]/s[0]:6.2f} method={100*s[2]/s[0]:6.2f} delta={100*(s[2]-s[1])/s[0]:+6.2f} ({s[2]-s[1]:+d})")
    else:
        ds_ = sorted(100*(s[2]-s[1])/s[0] for s in per.values())
        print("  per-database delta: min %.2f, median %.2f, max %.2f" % (ds_[0], ds_[len(ds_)//2], ds_[-1]))
        print("  largest net counts:", [(db, s[2]-s[1], s[0]) for db, s in rows[:4]], "smallest:", [(db, s[2]-s[1], s[0]) for db, s in rows[-4:]])
    # leave one database out
    loo = []
    for db, s in per.items():
        loo.append((100 * ((cb - s[2]) - (ca - s[1])) / (n - s[0]), db))
    print("  leave-one-database-out delta: min %.2f (%s), max %.2f (%s)" % (min(loo)[0], min(loo)[1], max(loo)[0], max(loo)[1]))
    # macro mean over databases
    macro = sum(100*(s[2]-s[1])/s[0] for s in per.values()) / len(per)
    print(f"  mean of per-database deltas: {macro:+.2f}")
    # cluster bootstrap over databases
    rng = random.Random(0); dbs = list(per.values()); bs = []
    for _ in range(10000):
        samp = [dbs[rng.randrange(len(dbs))] for _ in dbs]
        nn = sum(s[0] for s in samp); bs.append(100 * sum(s[2]-s[1] for s in samp) / nn)
    bs.sort()
    print(f"  database-cluster bootstrap 95% interval: [{bs[250]:+.2f}, {bs[9749]:+.2f}] (10,000 resamples, seed 0)")
    # sign test over databases (two-sided, ties dropped)
    m = pos + neg; k = min(pos, neg)
    p = min(1.0, 2 * sum(comb(m, j) for j in range(k + 1)) / 2**m)
    print(f"  sign test over databases: {pos} of {m}, p = {p:.2g}")
