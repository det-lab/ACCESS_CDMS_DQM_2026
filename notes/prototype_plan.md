# Prototype plan (small Explore allocation)

## Purpose

Produce the measured numbers the full request needs (ACCESS treats missing code-performance and resource-cost data as grounds
for rejection), and find out whether the design works before committing to it.

## ACCESS terms used

Source: https://allocations.access-ci.org/allocations-policy and /prepare-requests.

* Explore: limit 400,000 credits. Designed for trying out resources, benchmarks and software porting. The submission is an overview:
  a summary of the planned work, a CV for the PI and any co-PIs (PDF), and project information (title, keywords, field of science, supporting grant).
  Requests are typically processed in about two weeks and can be made at any time; multiple requests are allowed.
* Credits are issued in two parts. "Up to half the posted Credit limit for the opportunity will be awarded with the initial request"
  (up to 200,000 credits for Explore, whatever the request). The rest comes through a supplement, which needs a progress report of at most three pages:
  work completed, how ACCESS resources supported it, publications in progress, and how the remaining credits will finish the project or the plan to move to another opportunity.
* A supplement is a one-time increase of up to half the current credit limit. Projects that need more request an upgrade to the next opportunity.
* Duration is the supporting grant's duration or 12 months, whichever is longer. Funded projects can get one extension of up to six months.
* 1 credit = 1 Jetstream2 SU (CPU) = 1 GB of Jetstream2 Storage. Storage is a fixed, one-time charge of 1 credit per GB, not drawn down over time (10 TB costs 10,000 credits), and the allocation sets the total quota.
* The full request in `main.tex` (about 140,000 SU and 10 TB) is about 150,000 credits.

## Prototype request

| Item | Amount | Basis |
|---|---|---|
| Base-image build and iteration | `m3.medium`, 100 h = 800 SU | repeated builds of ROOT, MIDAS, dqm |
| Test runs | `m3.large`, 40 h = 640 SU | 10 runs of about 4 h |
| Developer VM trial | `m3.medium`, 100 h = 800 SU | one person, a few weeks |
| Processing-heavy runs | `m3.large`, 2 x 24 h = 768 SU | processing timing on the 10 GB-cap set |
| Subtotal | about 3,000 SU | |
| Request (with margin) | 10,000 credits | |
| Storage | default 1 TB, no extra request | reference subset (about 60 GB) plus one larger series fits |

## Steps

1. Request the Explore allocation (separate project under the Operations award; tie to the planned hire in the overview).
2. Build the base image: ROOT 6.30, MIDAS fork, Apptainer, MySQL 8, the `cdmsfull` `.sif`; keep the build script in the repo.
3. Create the golden DB from `sql_setup/` and load the reference subset (`data/reference_series_by_bytes.txt`) on a volume.
4. Run the DAQ with the virtual DCRC and virtual MPOD; confirm DQM, the web display (through an SSH tunnel) and the deciders work.
5. Run local processing on a few reference series; confirm results match what a local run produces.
6. Time and size everything (below).
7. Try the DataCat private-server steps only after the maintainers answer (`datacat_server_plan.md`).
8. Check shelve/unshelve: do volumes and Manila mounts persist, and do services restart.

## Measurements to record

* Wall time and CPU for BatNoise, BatRoot, BatCalib, plotters and deciders per dump and per series.
* Output sizes of local processing per series.
* MySQL size for the reference subset, and growth per series.
* Time to launch a test environment from the image, and to build the image from scratch.
* SUs consumed per test run and per developer-day.
* Whether Manila read-only mounts work for `/data` with HTCondor job directories.
* Anything that needs a privileged container or changes to the repos.

## Done when

The measured values replace the TODOs in `main.tex` (usage assumptions, processing outputs), and the SU and storage tables are rebuilt from them.

## Open

* How much storage to request in the full request (see `design.md`); storage credits count toward the credit limit.
* Whether the full request is a second Explore (the first half is up to 200,000 credits, so a 150,000-credit request fits in the initial award) or a larger type.
