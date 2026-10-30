"""Raw and processed file sizes in DataCat for the reference series (read-only).

Runs inside the offline-release container, where CDMSDataCatalog and its shipped
prod.cfg are available:

    singularity exec ~/Data/cdmsfull_latest_new.sif python3 scripts/06_catalog_sizes.py [series ...]

With no arguments it uses data/reference_series_candidates.txt. Prints a JSON object to stdout (the library also prints
"Path does not exist" lines for series not in DataCat, which must be stripped) and progress to stderr. The container's
mount is read-only, so redirect on the host:

    ... > data/catalog_sizes.json 2> /tmp/err.txt
"""
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")
import CDMSDataCatalog
from CDMSDataCatalog import CDMSDataCatalog as DC

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
cfg = os.path.join(os.path.dirname(CDMSDataCatalog.__file__), "cfg", "prod.cfg")
dc = DC(config_file=cfg)

series_info = {s["name"]: s for s in json.load(open(os.path.join(ROOT, "data/series_all.json")))}
names = sys.argv[1:] or open(os.path.join(ROOT, "data/reference_series_candidates.txt")).read().split()

out = {}
for n in names:
    fr = series_info[n]["fridge_run"]
    rec = {"fridge_run": fr, "type": series_info[n]["data_type_description"], "dqm_dumps": series_info[n]["num_dumps"]}
    try:
        files = dc.ls(f"/CDMS/SNOLAB/R{fr}/Raw/{n}")
        sizes = [dc.get(f).size or 0 for f in files]
        rec["raw_files"] = len(files)
        rec["raw_bytes"] = sum(sizes)
        rec["raw_missing_size"] = sum(1 for s in sizes if not s)
    except Exception as e:
        rec["raw_error"] = str(e)[:120]
    out[n] = rec
    print(n, rec, file=sys.stderr, flush=True)

print(json.dumps(out, indent=1))
