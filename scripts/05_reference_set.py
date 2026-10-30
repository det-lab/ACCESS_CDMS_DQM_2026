import json
S={s["name"]:s for s in json.load(open("data/series_all.json"))}
D=json.load(open("data/decisions_sample.json"))
feat={}
for n,ds in D.items():
    t=S[n]["data_type_description"]; f=set()
    for x in ds:
        if isinstance(x,str): continue
        dn,g,w,cm=x
        if dn=="human": continue          # human overrides handled separately
        if g!="GOOD": f.add((t,dn,g))
    if S[n]["overall_decision_description"]=="GOOD": f.add((t,"overall","GOOD"))
    if any(x[0]=="human" and x[1]=="JUNK" for x in ds if not isinstance(x,str)): f.add((t,"human","JUNK"))
    feat[n]=f
need=set().union(*feat.values()); left=set(need); pick=[]
while left:
    n=max(feat,key=lambda k:(len(feat[k]&left)/max(S[k]["num_dumps"] or 1,1)))
    gain=feat[n]&left
    if not gain: break
    pick.append((n,gain)); left-=gain
tot=sum(S[n]["num_dumps"] for n,_ in pick)
print("features",len(need),"series picked",len(pick),"total dumps",tot,"-> GB @0.2/0.7 GB/dump: %.0f / %.0f"%(tot*.2,tot*.7))
for n,g in pick: print(n,S[n]["data_type_description"],S[n]["num_dumps"],"dumps",len(g),"new")
open("data/reference_series_candidates.txt", "w").write("\n".join(n for n, _ in pick) + "\n")
