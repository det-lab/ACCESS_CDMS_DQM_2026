# Design: DQM / DAQ / processing test and development environments on Jetstream2

## Requirements

* Test the dqm, SuperCDMS_DAQ and local processing.
* Two needs: rigorous, repeatable testing, and individual development machines.
* At most 5 developers, regularly 4.
* Persistent state: MySQL 8 database (real MySQL, not MariaDB), data volumes.
* Series can be 200 GB, so data is selective: the files needed to cover each data type and failure mode.
* The dqm web display must be reachable from a local browser; the URL need not be pretty.
* Manually initiated testing; no CI runner. No multi-node condor at first.
* Data and DB dumps may live on Jetstream2 provided they are private.

## What the software needs

* dqm: Python web app (pserve, normally behind nginx); MySQL; HTCondor with a shared `/data`
  for local processing; an Apptainer `.sif` (`cdmsfull`, about 7 GB) for BatRoot/BatNoise; the `midas` Python
  package from SuperCDMS_DAQ. The DB account names `cdms_writer` and `cdms_reader` are hard-coded,
  so per-user databases on one server would collide: one MySQL instance per developer.
* SuperCDMS_DAQ: MIDAS fork, ROOT 6.30, MySQL. The virtual DCRC and virtual MPOD
  (`MidasDAQ/docs/virtual_hardware.md`) let the whole chain run without hardware.

## Jetstream2 facts used

* `m3.*` flavors cost 1 SU per vCPU-hour (`m3.medium` 8 SU/h, `m3.large` 16 SU/h, `m3.small` 2 SU/h).
* Shelved instances cost 0 SU. RAM and running processes are not kept, so services must start on boot.
* Volumes attach to one instance at a time. Manila shares mount on many instances and can be read-only,
  but are discouraged for metadata-heavy or lock-file workloads (not for the MySQL datadir).
* Default storage is 1 TB per allocation; more comes from the Indiana Jetstream2 Storage resource.
* There are no backups.
* Not verified: whether volumes and Manila mounts survive shelve/unshelve; how storage is priced; the credit-to-SU rate.

## Structure

Plain VMs from one scripted base image (ROOT, MIDAS build dependencies, Apptainer, MySQL 8, the `.sif`).

**Test run (on demand, deleted afterwards).** Launched manually with dqm and DAQ commit hashes. Steps:
create the VM, check out the hashes, create the DB volume from a golden snapshot, mount the reference data
read-only, run the stages needed (web-only changes need only DB and web display; plot workflows need
processing), write results to a persistent results volume, shelve or delete the VM.

**Developer machines.** One `m3.medium` per developer, own MySQL on its own volume, own data volume,
shared reference data read-only, shelved when idle.

**Access.** SSH keys only, security group restricted to allow-listed addresses, web display through an SSH tunnel
or an authenticated proxy, MySQL on localhost, no public buckets. DB dumps are scrubbed before use (user and contact tables).

## Sizing

See `main.tex` (Expected resource use) for the tables. Summary: about 140k SU/yr and a 10 TB storage request.
Reference data is the open item: it needs real file sizes from DataCat (see `reference_set.md`).

## Open items

* DataCat file sizes for the reference series.
* Measured timings from a prototype on an Explore allocation (the ACCESS template requires them).
* Which "other resources" are available to the collaboration, and why they are not sufficient.
* Whether the 12 data types with no data on SLAC-open are needed; if so, where that data lives or whether the virtual DCRC produces it.
