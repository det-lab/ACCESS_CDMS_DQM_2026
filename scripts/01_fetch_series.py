import sys, json, warnings; warnings.filterwarnings("ignore")
import os; sys.path.insert(0, os.environ.get("DQMCLIENT_PATH", os.path.expanduser("~/Repositories/dqmclient")))
import dqmclient.client as c
cl=c.Client("SLAC-open")
out=[]; page=1
while True:
    r=cl.search_for_series(limit=500,page=page,require_data_written=True)
    out+= [vars(s) for s in r["series"]]
    if len(r["series"])<500 or len(out)>=r["total_count"]: break
    page+=1
json.dump(out,open("data/series_all.json","w"),default=str)
print(len(out), r["total_count"])
