"""Processed-output sizes in DataCat for the byte-picked reference series (read-only).

Run inside the offline-release container, like 06_catalog_sizes.py:

    singularity exec ~/Data/cdmsfull_latest_new.sif python3 scripts/07_processed_sizes.py [series ...] \
        > data/processed_sizes.json 2> /tmp/err.txt

With no arguments it uses data/reference_series_by_bytes.txt. For each series it looks in every release under
/CDMS/SNOLAB/R<run>/Processed/Prompt/ and sums the Unmerged/<series>/ files, the Noise/*<series>.root file and the
Submerged/*<series>.root file. These are the offline Prompt pipeline outputs, a proxy for the dqm local processing
outputs (BatNoise, BatRoot, BatCalib). stdout may contain "Path does not exist" lines from the library; strip
everything before the first line that is exactly "{".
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
raw = json.load(open(os.path.join(ROOT, "data/catalog_sizes.json")))
raw.update(json.load(open(os.path.join(ROOT, "data/catalog_sizes_extra.json"))))
names = sys.argv[1:] or open(os.path.join(ROOT, "data/reference_series_by_bytes.txt")).read().split()


def ls(path):
    try:
        return dc.ls(path) or []
    except Exception:
        return []


def size(path):
    return dc.get(path).size or 0


releases = {}  # fridge run -> list of release dirs
out = {}
for n in names:
    fr = series_info[n]["fridge_run"]
    if fr not in releases:
        releases[fr] = [r for kind in ls(f"/CDMS/SNOLAB/R{fr}/Processed") if kind.endswith("/Prompt") for r in ls(kind)]
    rec = {"fridge_run": fr, "type": series_info[n]["data_type_description"], "raw_bytes": raw.get(n, {}).get("raw_bytes"),
           "unmerged_bytes": 0, "noise_bytes": 0, "submerged_bytes": 0, "files": 0, "releases": []}
    for rel in releases[fr]:
        found = False
        for f in ls(f"{rel}/Unmerged/{n}"):
            rec["unmerged_bytes"] += size(f); rec["files"] += 1; found = True
        for sub, key in (("Noise", "noise_bytes"), ("Submerged", "submerged_bytes")):
            for f in ls(f"{rel}/{sub}"):
                if f.endswith(f"{n}.root"):
                    rec[key] += size(f); rec["files"] += 1; found = True
        if found:
            rec["releases"].append(rel.rsplit("/", 1)[-1])
    out[n] = rec
    print(n, rec, file=sys.stderr, flush=True)

print(json.dumps(out, indent=1))
