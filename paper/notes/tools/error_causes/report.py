import re, collections
from load import load, o
L=load()
def schema_cols(prompt):
    cols=set(); tables=set()
    for chunk in re.split(r"(?i)CREATE TABLE\s+(?:IF NOT EXISTS\s+)?", prompt)[1:]:
        i=chunk.find("(")
        if i<0: continue
        tables.add(chunk[:i].strip().strip('`"[]').lower())
        depth=0; piece=""; pieces=[]
        for ch in chunk[i:]:
            if ch=="(":
                depth+=1
                if depth==1: continue
            elif ch==")":
                depth-=1
                if depth==0: pieces.append(piece); break
            if ch=="," and depth==1: pieces.append(piece); piece=""; continue
            piece+=ch
        for s in pieces:
            s=s.strip()
            if not s: continue
            q=re.match(r"[`\"\[]([^`\"\]]+)[`\"\]]", s)
            name=q.group(1) if q else s.split()[0]
            if name.lower() in("primary","foreign","constraint","unique","check","key"): continue
            cols.add(name.lower())
    return cols, tables
def cat(r):
    f=o.failure(r)
    if f not in ("exec_error","cut"): return None
    e=r["exec_error"].strip(); el=e.lower()
    if f=="cut": return "truncated output (length limit)"
    if not r["predicted"].strip(): return "no SQL extracted"
    if "timeout" in el: return "timeout, gold SQL" if "on the gold" in el else "timeout, predicted SQL"
    if "no such column" in el:
        col=e.split("no such column:",1)[1].strip()
        name=col.split(".")[-1].strip("`\"[] ").lower()
        cols,_=schema_cols(r["full_prompt"])
        return "no such column: in schema, wrong table/alias" if name in cols else "no such column: not in schema"
    if "no such table" in el: return "no such table"
    if "ambiguous column" in el: return "ambiguous column"
    if "no such function" in el: return "no such function"
    if "misuse of aggregate" in el: return "misuse of aggregate"
    if "syntax error" in el or "incomplete input" in el or "unrecognized token" in el: return "syntax error (incl. incomplete input, unrecognized token)"
    return "other"
ORDER=["no such column: not in schema","no such column: in schema, wrong table/alias","no such table","syntax error (incl. incomplete input, unrecognized token)","ambiguous column","no such function","misuse of aggregate","timeout, predicted SQL","timeout, gold SQL","truncated output (length limit)","no SQL extracted","other"]
ARMN=[("fedavg","(a) FedAvg SFT r4"),("k2","(b) method r4"),("rft","(c) no pref term r4"),("feddpo","(d) FedDPO r4")]
def pct(a,b): return f"{100*(b-a)/a:+.0f}%" if a else "n/a"
for ds in ("bird","spider"):
    C={ln:collections.Counter(cat(r) for r in L[(ds,ln,4)][1].values()) for ln,_ in ARMN}
    print(f"\n### {ds}\n| cause | "+" | ".join(n for _,n in ARMN)+" | (a)->(b) | % |")
    print("|---"*(len(ARMN)+3)+"|")
    for c in ORDER+["TOTAL"]:
        v=[sum(n for k,n in C[ln].items() if k) if c=="TOTAL" else C[ln][c] for ln,_ in ARMN]
        print(f"| {c} | "+" | ".join(map(str,v))+f" | {v[1]-v[0]:+d} | {pct(v[0],v[1])} |")
    oth=collections.Counter()
    for ln,_ in ARMN:
        for r in L[(ds,ln,4)][1].values():
            if cat(r)=="other": oth[(ln,re.sub(r"'[^']*'","Q",r["exec_error"])[:70])]+=1
    print("other:",sorted(oth.items()))
# item 2
A=L[("bird","fedavg",4)][1]; B=L[("bird","k2",4)][1]
err=[i for i,r in A.items() if o.failure(r) in("exec_error","cut")]
def fate(r):
    f=o.failure(r); return "correct" if f is None else ("incorrect result" if f=="wrong_result" else "exec error")
T=collections.defaultdict(collections.Counter)
for i in err: T[cat(A[i])][fate(B[i])]+=1
tot=collections.Counter(fate(B[i]) for i in err)
print("\n### item2", len(err), dict(tot))
print("| cause under (a) | n | correct | incorrect result | exec error | same cause under (b) |\n|---|---|---|---|---|---|")
for c in ORDER:
    t=T[c]; n=sum(t.values())
    if not n: continue
    same=sum(1 for i in err if cat(A[i])==c and cat(B[i])==c)
    print(f"| {c} | {n} | {t['correct']} | {t['incorrect result']} | {t['exec error']} | {same} |")
# new errors in b
newb=collections.Counter(cat(B[i]) for i in B if o.failure(B[i]) in("exec_error","cut") and i not in set(err))
print("new exec errors under (b) on questions not errors under (a):", sum(newb.values()), dict(newb))
# same for spider
A=L[("spider","fedavg",4)][1]; B=L[("spider","k2",4)][1]
err=[i for i,r in A.items() if o.failure(r) in("exec_error","cut")]
print("spider fates", len(err), dict(collections.Counter(fate(B[i]) for i in err)))
T=collections.defaultdict(collections.Counter)
for i in err: T[cat(A[i])][fate(B[i])]+=1
for c in ORDER:
    t=T[c]; n=sum(t.values())
    if n: print(f"| {c} | {n} | {t['correct']} | {t['incorrect result']} | {t['exec error']} |")
newb=collections.Counter(cat(B[i]) for i in B if o.failure(B[i]) in("exec_error","cut") and i not in set(err))
print("spider new under b:", sum(newb.values()), dict(newb))

# The two-by-two of the NLL term and the renewal after 4 rounds, and the first preference round
# with and without the NLL term (round 3; FedDPO round 3 is the method's round without the term).
SHORT=[("bind","no such column: in schema, wrong table/alias"),("syntax","syntax error (incl. incomplete input, unrecognized token)"),("ambig","ambiguous column"),("cut","truncated output (length limit)")]
for ds in ("bird","spider"):
    print(f"\n### {ds}: NLL term and renewal")
    for line,r,name in [("k2",3,"method r3"),("feddpo",3,"no NLL r3"),("k2",4,"method r4"),("nonll",4,"no NLL, renewed r4"),("fixed",4,"NLL, fixed pairs r4"),("feddpo",4,"FedDPO r4")]:
        C=collections.Counter(cat(x) for x in L[(ds,line,r)][1].values())
        print(f"{name}: total {sum(n for k,n in C.items() if k)} "+" ".join(f"{a} {C[b]}" for a,b in SHORT))
