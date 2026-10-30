import json, collections
S=json.load(open("data/series_all.json"))
dt=collections.defaultdict(lambda: collections.Counter()); dumps=collections.defaultdict(list)
for s in S:
    dt[s["data_type_description"]][s["overall_decision_description"]]+=1
    dumps[s["data_type_description"]].append(s["num_dumps"] or 0)
decs=["GOOD","BAD","QUESTIONABLE","DECIDER_ERROR","JUNK","NOTSET"]
print("%-28s %5s "%("type","n")+" ".join("%6s"%d[:6] for d in decs)+"  dumps(med/max/sum)")
import statistics
for k,v in sorted(dt.items(), key=lambda kv:-sum(kv[1].values())):
    d=dumps[k]
    print("%-28s %5d "%(k,sum(v.values()))+" ".join("%6d"%v.get(x,0) for x in decs)+"  %d/%d/%d"%(statistics.median(d),max(d),sum(d)))
print("total dumps",sum(s["num_dumps"] or 0 for s in S))
print("fridge runs",collections.Counter(s["fridge_run"] for s in S))
