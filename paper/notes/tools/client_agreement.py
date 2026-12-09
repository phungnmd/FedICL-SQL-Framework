"""Agreement between client updates, from the committed round records.

Reads `fedicl-sql/experiments/federated/results/*/metrics.json` (FedAvg SFT, FedProx and
FedAvg SFT at the preference-round settings) and `fedicl-sql/audits/protocol_v2/*/*/round_*/round.json`
(preference rounds) and prints, per line and round: the mean, minimum and maximum pairwise
cosine between the client updates (`delta_stats` of `fedls_sql/federated/aggregate.py`: the
flattened LoRA factors of a client less those of the round's global adapter), the mean norm
of an update, the norm of the weighted average and their ratio.

Run from the workspace root: python3 paper/notes/tools/client_agreement.py [regex on the line name]
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "fedicl-sql"))
import json,glob,os,re,math,statistics as st,sys
def find(d,key):
    if isinstance(d,dict):
        for k,v in d.items():
            if k==key: yield v
            else: yield from find(v,key)
    elif isinstance(d,list):
        for v in d: yield from find(v,key)
def stats(ds, weights=None):
    cos=ds["pairwise_cosine"]; n=ds["delta_norms"]; K=len(n)
    w=weights if weights and len(weights)==K else [1/K]*K
    s=sum(w); w=[x/s for x in w]
    agg=sum(w[i]*w[i]*n[i]*n[i] for i in range(K))
    for key,c in cos.items():
        i,j=map(int,key.split("-")); agg+=2*w[i]*w[j]*c*n[i]*n[j]
    agg=math.sqrt(max(agg,0)); mean_n=sum(w[i]*n[i] for i in range(K))
    return st.mean(cos.values()), min(cos.values()), max(cos.values()), st.mean(n), agg, agg/mean_n, K
rows=[]
# FedAvg SFT lines (the stage name tells FedProx and the preference-round settings apart)
for f in sorted(glob.glob("experiments/federated/results/*/metrics.json")):
    d=json.load(open(f)); txt=json.dumps(d)
    m=re.search(r"protocol_v2[\\/]+([A-Za-z0-9_]+)[\\/]+round_(\d+)", txt)
    stage=str(d.get("stage"))
    rm=re.search(r"__r(\d+)$",os.path.dirname(f)) or re.search(r"_r(\d+)_s\d+$",stage)
    if not rm: continue
    r=int(rm.group(1))
    line=None
    for mm in re.finditer(r"protocol_v2[\\/]+(fedavg[A-Za-z0-9_]*)", txt):
        line=mm.group(1); break
    ds=next((x for x in find(d,"delta_stats") if x and "pairwise_cosine" in x),None)
    w=next((x for x in find(d,"weights") if isinstance(x,list)),None)
    if line is None or "prefset" in stage: line=re.sub(r"_r\d+_s\d+$","",stage)
    if ds: rows.append((line, "sft", r, stats(ds,w)))
for f in sorted(glob.glob("audits/protocol_v2/*/*/round_*/round.json")):
    parts=f.split("/"); line,arm,r=parts[2],parts[3],int(parts[4].split("_")[1])
    d=json.load(open(f))
    ds=next((x for x in find(d,"delta_stats") if x and "pairwise_cosine" in x),None)
    w=next((x for x in find(d,"weights") if isinstance(x,list)),None)
    if ds: rows.append((line, arm, r, stats(ds,w)))
flt=sys.argv[1] if len(sys.argv)>1 else ""
print(f"{'line':58s} {'arm':4s} r  K  cos_mean  min    max   |d| mean  |agg|  agg/mean")
for line,arm,r,s in sorted(rows):
    if flt and not re.search(flt,line): continue
    print(f"{line:58s} {arm:4s} {r}  {s[6]} {s[0]:8.3f} {s[1]:6.3f} {s[2]:6.3f} {s[3]:8.2f} {s[4]:6.2f} {s[5]:7.3f}")
