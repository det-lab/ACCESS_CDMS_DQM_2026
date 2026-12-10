# ACCESS_CDMS_DQM_2026

> **The working copy has moved** to
> [supercdms/DAQ/dqm-testsite-deployment](https://gitlab.com/supercdms/DAQ/dqm-testsite-deployment) on GitLab,
> under `ACCESS-allocation-requests/ACCESS_CDMS_DQM_2026/`. Its top-level README also links Andrea Zonca's previous
> Jetstream deployment. This repository is kept as the record of the original draft.

ACCESS / Jetstream2 allocation request for reproducible DQM, DAQ and processing test and development
environments, with supporting design notes and the data analysis behind the request.

* `main.tex` - the allocation request (draft; TODO markers show what to replace with measured values).
* `notes/design.md` - requirements, Jetstream2 facts, structure, open items.
* `notes/reference_set.md` - what the DQM catalog holds and the chosen reference series.
* `notes/prototype_plan.md` - the Explore prototype that produces the measurements for the full request.
* `notes/datacat_server_plan.md` - plan for private DataCat server instances.
* `data/` - query results used for the reference set.
* `scripts/` - the queries, run from the repository root in order `01` to `05`. They use `dqmclient` against
  `SLAC-open` (read-only); set `DQMCLIENT_PATH` if it is not at `~/Repositories/dqmclient`.

The ACCESS template and review criteria are in `../ACCESS_CDMS_2025`.
