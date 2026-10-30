import sys, json, random, warnings, time; warnings.filterwarnings("ignore")
import os; sys.path.insert(0, os.environ.get("DQMCLIENT_PATH", os.path.expanduser("~/Repositories/dqmclient")))
import dqmclient.client as c
cl=c.Client("SLAC-open")
S=json.load(open("data/series_all.json")); random.seed(1)
by={}
for s in S: by.setdefault((s["data_type_description"],s["overall_decision_description"]),[]).append(s)
sample=[]
for k,v in by.items():
    random.shuffle(v); sample+=v[:(6 if k[1]=="GOOD" else 14)]
print(len(sample),flush=True)
res={}; t=time.time()
for i,s in enumerate(sample):
    try:
        d=cl.get_decisions_for_series(s["name"])
        res[s["name"]]=[(x.decider_name,x.global_decision_text,bool(x.waiting_for_more_data),(x.comment or "")[:150]) if hasattr(x,"decider_name") else str(x) for x in d]
    except Exception as e:
        res[s["name"]]=["ERR "+str(e)[:80]]
    if i==9: print("10 calls in %.1fs"%(time.time()-t),flush=True)
json.dump(res,open("data/decisions_sample.json","w"))
print("done",len(res))
