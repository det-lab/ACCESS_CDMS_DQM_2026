# Reference data set for testing

Source: `dqmclient.client.Client("SLAC-open")` (read-only), run by `scripts/01`-`05`.
Data in `data/`: `series_all.json` (all 2,227 series with data written), `decisions_sample.json`
(per-decider decisions for a 379-series sample weighted toward failures),
`reference_series_candidates.txt` (the 42 chosen series).

## Catalog contents (series with data written)

| Data type | Series | GOOD | BAD | DECIDER_ERROR | JUNK |
|---|---|---|---|---|---|
| Low Background | 650 | 167 | 331 | 89 | 63 |
| Ba Calibration | 336 | 50 | 257 | 3 | 26 |
| Test runs | 332 | 21 | 111 | 183 | 15 |
| Laser calibration | 246 | 109 | 104 | 25 | 8 |
| Transition Noise | 229 | 47 | 114 | 42 | 25 |
| Random Triggers | 223 | 36 | 165 | 19 | 3 |
| Cf Neutron Calibration | 125 | 24 | 67 | 12 | 20 |
| SC TES Noise | 46 | 7 | 29 | 10 | 0 |
| Normal TES Noise | 35 | 8 | 13 | 14 | 0 |
| 60 Co Calibration | 5 | 0 | 1 | 4 | 0 |

Only 10 of the 23 data type codes have data on SLAC-open. Not present: Co LowR, Cs, Co57, Fe, YBe, SbBe,
Y Blank, Sb Blank, Beam, Laser and Beam, Mon, IV, dIdV.

## Failure modes

Deciders: DCRC_Syncing, daq_errors, dead_time, hv_current, l2triggerrate, noisePSD, phonon_offset,
time_and_number, and the human override. In the sample, `daq_errors` never failed, `QUESTIONABLE` appeared only
as a human override, and `l2triggerrate` returned `DECIDER_ERROR` in 157 of 379 series (the sample over-represents failures).

## Chosen set

`scripts/05_reference_set.py` picks series greedily to cover every combination of data type, decider and
outcome seen in the sample (85 combinations, including GOOD and human JUNK per type), preferring few dumps.
Result: 42 series, 135 dumps, 289 GB measured in DataCat (see Measured sizes below).
Failures co-occur in a series, so this covers combinations; it does not isolate single causes.

## To do

* Decisions for the remaining 1,848 series; read decider comments to split failure modes within a decider.
* A full-size series (up to about 200 GB) for scale tests.
* Find or reproduce the 17 sampled series that are not in DataCat, and decide whether the 12 data types with no data are needed.

## Measured sizes (DataCat, raw files)

`scripts/06_catalog_sizes.py` lists `/CDMS/SNOLAB/R<fridge run>/Raw/<series>/` and sums file sizes, run in the offline-release
container (`cdmsfull_latest_new.sif`) with the `prod.cfg` shipped in it. Results: `data/catalog_sizes.json` (the first 42 series)
and `data/catalog_sizes_extra.json` (268 more sampled series with at most 8 dumps).

* 310 series have sizes; 17 are not in DataCat under that path (for example 24261004_230007, 24260909_163750).
* Raw file size: median 1.4 GB, mean 3.0 GB, maximum 22 GB. Dump count is a poor proxy for size: a 1-dump series ranges from 2 MB to 7 GB.
* The first 42-series pick (chosen by dump count) is 289 GB. Choosing by bytes instead (`data/reference_series_by_bytes.txt`):

| Cap per series | Series | Raw size | Combinations covered (of 85) |
|---|---|---|---|
| 2 GB | 30 | 13 GB | 67 |
| 5 GB | 38 | 40 GB | 77 |
| 10 GB | 41 | 60 GB | 80 |
| 20 GB | 43 | 89 GB | 82 |
| none | 46 | 240 GB | 85 |

Uncovered at the 10 GB cap: 60 Co dead_time BAD, Ba overall GOOD, Laser overall GOOD, Low Background l2triggerrate BAD, SC TES Noise dead_time BAD.
The 80 GB series 24260617_063934 (60 Co, 25 dumps) is the only source of 60 Co dead_time BAD.

Candidates were limited to the 379-series decision sample and to series with at most 8 dumps.
`data/reference_series_by_bytes.txt` holds the 10 GB-cap pick.

## Processed output sizes

`scripts/07_processed_sizes.py` sums, per series, the offline Prompt pipeline outputs under
`/CDMS/SNOLAB/R<run>/Processed/Prompt/<release>/` (`Unmerged/<series>/`, `Noise/*<series>.root`, `Submerged/*<series>.root`).
Results: `data/processed_sizes.json`, for the 41 series in `data/reference_series_by_bytes.txt`.

* 21 of 41 series have output; 20 have none (for example 24260907_124627, 24260301_134747, all Test runs, all Laser).
* Those 21 total 2.88 GB of output for 45.2 GB of raw (6.4%).
* The `Noise` file is the largest piece: 0.03-0.39 GB per series, nearly independent of raw size, so tiny raw series have high ratios (up to 1.5x).
  `Unmerged` and `Submerged` are each about 0.1-0.7% of raw.
* Estimate for a full processing run over the 41 series: about 10 GB (0.1-0.4 GB per series plus about 1% of raw).
* These are offline pipeline outputs, a proxy. The outputs of dqm local processing (BatNoise, BatRoot, BatCalib, plots, history images) are not measured.
  The local `~/Data/processing` directory holds only raw files.

## Not yet measured

* Output sizes of dqm local processing for a reference series: run it once in the prototype.
* MidasTools files under `/CDMS/SNOLAB/R*/MidasTools`.
