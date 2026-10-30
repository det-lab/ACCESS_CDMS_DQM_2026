import json, collections
S={s["name"]:s for s in json.load(open("data/series_all.json"))}
D=json.load(open("data/decisions_sample.json"))
fail=collections.defaultdict(lambda: collections.defaultdict(set))  # type -> (decider,state) -> series
allstates=collections.Counter()
for n,ds in D.items():
    t=S[n]["data_type_description"]
    for x in ds:
        if isinstance(x,str): continue
        dn,g,w,cm=x
        allstates[(dn,g)]+=1
        if g!="GOOD": fail[t][(dn,g)].add(n)
print("decider x state (sample of %d series)"%len(D))
dec=sorted({k[0] for k in allstates})
for d in dec: print(" %-26s"%d," ".join("%s=%d"%(g,allstates[(d,g)]) for g in ["GOOD","BAD","QUESTIONABLE","DECIDER_ERROR","JUNK","NOTSET"] if allstates[(d,g)]))
print()
for t,m in fail.items():
    print(t)
    for (dn,g),ss in sorted(m.items(), key=lambda kv:-len(kv[1])):
        small=min(ss,key=lambda n:S[n]["num_dumps"] or 0)
        print("   %-24s %-14s %3d series; smallest %s (%d dumps, %d s)"%(dn,g,len(ss),small,S[small]["num_dumps"],S[small]["duration_seconds"]))
