# Scout report: ozone and the zenith twilight (Jobs A and B)

Clock (shell, UTC): started 2026-11-29 17:01:30. The end time is the last line of this file.

How to read this file. "Read myself" means I opened the paper or file and the statement comes from its text, table or figure. "Figure reading" means I took numbers off a published figure (by eye or by tracing a rendering); such numbers carry a reading error and are marked. "Abstract only" and "secondary" mean what they say. "My arithmetic" marks a number that is in no paper: I computed it from published model curves or from open data, with the program named.

Measured values of how twilight brightness in sky-meter or photometer data changes with ozone are NOT in this file. They are in `scout-breath-values.md`. This file says only where such values exist.

Saved material: `/home/agent1/breath/lit/src/ozone/` (data and the pages describing them), `/home/agent1/breath/lit/src/papers/` (papers and pages). My programs and their printed outputs are in `/home/agent1/breath/lit/scout_tools/` (nothing was run from inside `src/`; every program that reads those files was run with `python -I` from the tools folder). The saved raw pages and READMEs under `src/` contain the contact names and addresses of the data providers and authors as fetched; none of that is repeated here, and those raw files should not be published.

---

# Job A. Open daily total-column ozone

## A0. Short answer

Three sources answer plain HTTPS with no login and no key, and each has a file for 2024-03-15, 2025-12-15 and 2026-08-12. The first two I fetched and parsed; the third I checked by header request only.

1. **NASA daily level-3 text grids (OMPS on NOAA-20, OMPS on Suomi NPP, OMI on Aura)**, 1 degree, plain text, served by NASA Ozone Watch and, identically, by the Goddard "toms" anonymous tree. Measured values only: empty cells in polar night and between swaths.
2. **KNMI/TEMIS assimilated global fields (GOME-2 on Metop-C, daily at 12 UTC; and the multi-sensor reanalysis MSR-2 to the end of 2025)**, HDF4, every cell filled, with an uncertainty field.
3. **NASA GEOS-FP assimilation files** on the NCCS datashare (3-hourly, every cell filled) exist for the three dates but are 44 to 93 MB each; not downloaded.

**Recommended: the OMPS NOAA-20 grids as the main series, OMPS Suomi NPP as the check and gap-filler, and the TEMIS GOME-2C field as an independent, gap-free second source** (needed north of about 60 N in December and January, where the satellites see nothing). Reasons are in A6.

## A1. NASA level-3 daily text grids (recommended)

**Where.** Two servers hold the same files.

- NASA Ozone Watch: `https://ozonewatch.gsfc.nasa.gov/data/<inst>/Y<YYYY>/<file>` with `<inst>` = `omps_n20` (OMPS, NOAA-20), `omps` (OMPS, Suomi NPP), `omi` (OMI, Aura).
- Goddard anonymous tree (the old "toms" ftp tree, now https): `https://acd-ext.gsfc.nasa.gov/anonftp/toms/omps_nm/data/ozone/Y<YYYY>/<file>` (Suomi NPP), `.../toms/noaa20_omps_nm/data/ozone/Y<YYYY>/` (NOAA-20), `.../toms/omi/data/ozone/Y<YYYY>/` (OMI). I fetched the Suomi NPP file of 2026-08-12 from both servers: byte-identical (`cmp`). For the NOAA-20 and OMI branches of the Goddard tree I listed the `ozone/` folders (year folders present) but fetched no file.

**File names carry a processing stamp, so a day's address cannot be built from the date alone: read the year folder's listing first** (one request per instrument and year; plain Apache index).

- `OMPS-N20_NMTO3-L3-DAILY-Ozone-ASCII_v2.0_<YYYY>m<MMDD>_<YYYY>m<MMDD>t<HHMMSS>.txt`
- `OMPS-NPP_NMTO3-L3-DAILY-Ozone-ASCII_v2.1_<YYYY>m<MMDD>_<YYYY>m<MMDD>t<HHMMSS>.txt`
- `OMI-Aura_L3-OMTO3dtoz_<YYYY>m<MMDD>_v004-<YYYY>m<MMDD>t<HHMMSS>.txt`

The first date is the day of the data, the second the processing time. **Match the first date only**: the NOAA-20 files of 2024 and 2025 were all reprocessed on 2026-08-12, so "2026m0812" occurs in hundreds of names that are not that day. (I made exactly this mistake once and got a 50 DU scatter between two instruments; `compare_sources.py` now takes the first date.) Some days have two files (a later reprocessing); take the later stamp.

The three test files, as fetched (all 202,743 bytes, HTTP 200):

| day | OMPS NOAA-20 | OMPS Suomi NPP | OMI |
|---|---|---|---|
| 2024-03-15 | `..._2024m0315_2026m0812t065133.txt` | `..._2024m0315_2024m0317t032133.txt` | `..._2024m0315_v004-2024m1224t085808.txt` |
| 2025-12-15 | `..._2025m1215_2026m0812t082141.txt` | `..._2025m1215_2025m1217t021438.txt` | `..._2025m1215_v004-2025m1218t001250.txt` |
| 2026-08-12 | `..._2026m0812_2026m0814t020349.txt` | `..._2026m0812_2026m0815t105047.txt` | `..._2026m0812_v004-2026m0815t015755.txt` |

Saved in `src/ozone/ozonewatch/` with the folder listings (`index_*.html`), `README.txt` and `file_format_description.txt`.

**Format** (first lines of the Suomi NPP file of 2024-03-15):

```
 Day:  75 Mar 15, 2024   OMPS TO3    STD OZONE    GEN:24:077 Asc LECT: 01:25 PM 
 Longitudes:  360 bins centered on 179.5  W  to 179.5  E   (1.00 degree steps)  
 Latitudes :  180 bins centered on  89.5  S  to  89.5  N   (1.00 degree steps)  
   0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
```

Three header lines, then for each latitude (south to north) 360 integers in fields of three characters, 25 to a line after one leading space; the group's last line ends with `   lat =  -89.5`. 2,703 lines in all. Units: Dobson units, whole numbers. **Missing = 0** ("no measurement was taken at the corresponding gridpoint; this usually indicates polar night or a gap between successive orbital swaths", `file_format_description.txt`, read myself). Grid: 1 degree by 1 degree, cell centres 89.5 S to 89.5 N and 179.5 W to 179.5 E. Each cell is the mean of that UTC day's daytime overpasses (the header gives the local equator-crossing time: 13:17 to 13:36 in the six OMPS test files, 13:42 to 14:46 in the three OMI files, whose orbit is drifting; one NOAA-20 header prints "99:99"). The format note warns of a discontinuity at the 180 degree meridian, where the two sides are almost a day apart.

**Coverage, from the listings fetched today** (`list_ow.py`; data date = first date in the name):

| instrument | 2024 | 2025 | 2026 |
|---|---|---|---|
| OMPS NOAA-20 (v2.0) | 366 days, none missing | 365, none missing | 2026-01-01 to 2026-11-23, none missing (the 2026 folder also holds two stray files of June 2020) |
| OMPS Suomi NPP (v2.1) | 366, none missing | 365, none missing | 2026-01-01 to 2026-10-31; **2026-07-11 to 07-16 missing**; nothing after 31 October as of today |
| OMI (collection 4, v004) | 364; 2024-02-10 and 02-11 missing | 365, none missing | 2026-01-01 to 2026-11-27, none missing |

**How full are the grids** (`parse_toms.py`, share of cells with a value):

| file | 25 to 65 N | 25 to 65 S | northernmost latitude row more than half filled |
|---|---|---|---|
| NOAA-20, 2024-03-15 | 95.6% | 94.9% | 81.5 N |
| NOAA-20, 2025-12-15 | 85.7% | 94.6% | 60.5 N |
| NOAA-20, 2026-08-12 | 92.7% | 94.7% | 85.5 N (southern limit 68.5 S) |
| Suomi NPP, 2024-03-15 | 100.0% | 100.0% | 82.5 N |
| Suomi NPP, 2025-12-15 | 90.2% | 100.0% | 60.5 N |
| Suomi NPP, 2026-08-12 | 98.4% | 96.7% | 89.5 N |
| OMI, 2024-03-15 | 76.2% | 79.9% | 80.5 N |
| OMI, 2025-12-15 | 62.0% | 80.2% | 60.5 N |
| OMI, 2026-08-12 | 74.0% | 73.3% | 89.5 N |

So in mid-December nothing is measured north of about 61 N; a station there needs the assimilated field (A2) for December and January. OMI has the known row gaps (a quarter of cells empty).

**How soon.** The processing stamp is a median 2 days after the data day for Suomi NPP (2024 to 2026) and for OMI (2025, 2026); NOAA-20's latest file today (data of 23 November) is stamped 26 November. Files can be replaced later.

**Terms.** `https://ozonewatch.gsfc.nasa.gov/data/README.txt` (read myself): "The data in these directories are public data whose release is authorized by NASA." `https://ozonewatch.gsfc.nasa.gov/disclaimers.html` (read myself): "Please credit all material to "NASA Ozone Watch" unless otherwise noted", and a warning that data on the site may be updated or replaced at any time and that no archive of versions is kept. NASA's general guideline, `https://www.nasa.gov/nasa-brand-center/images-and-media/` (read myself): "NASA content used in a factual manner that does not imply endorsement may be used without needing explicit permission. NASA should be acknowledged as the source of the material." The format note says these files are "provided by Ozone Watch as a convenience" and that the official archive is the Goddard data centre (which needs a login; not used). NASA's Earthdata page on data use refused an automated client (403); left alone. I found no licence name (such as CC0) attached to these files; the statements above are what there is.

**Also in the Goddard tree, useful and small** (saved in `src/ozone/gsfc_acd/`):

- Station overpass files, one per ground station with every day since 2012: `https://acd-ext.gsfc.nasa.gov/anonftp/toms/omps_nm/overpass/suomi_npp_omps_l2ovp_nmto3_v2.1_<station>_<id>.txt` (768 stations, among them Madrid, Murcia, Barcelona, Lisbon, Izana, Rome, Athens, Hohenpeissenberg, Potsdam, Oslo, Boulder, Lauder; each about 2 MB; generated 13 July 2026, so they end in early July 2026). Columns: time, distance of the pixel from the station, solar zenith angle, ozone (DU), cloud fraction and more. Eight fetched. A NOAA-20 overpass folder exists too (`.../toms/noaa20_omps_nm/overpass/`, modified 27 October 2026; not opened).
- Monthly zonal means 2012 to 2023: `.../toms/omps_nm/data/zonal_means/ozone/zm_month_ozone_NM.txt` (used in B5).

## A2. KNMI / TEMIS assimilated fields (second source; no gaps)

**Where.** The day pages (`https://www.temis.nl/protocols/o3field/o3field_gome2c.php?Year=2026&Month=08&Day=12`) link to files on a content network:

- GOME-2 on Metop-C, assimilated, 12 UTC: `https://d1qb6yzwaaq4he.cloudfront.net/protocols/o3field/gome2c/<YYYY>/<MM>/o3col_gome2c_<YYYYMMDD>12.hdf`. The page says "Data is available between 01 November 2019 and 29 November 2026".
- Multi-sensor reanalysis MSR-2, 12 UTC: `https://d1qb6yzwaaq4he.cloudfront.net/protocols/o3field/msr2/<YYYY>/o3col<YYYYMMDD>12.hdf`; the same at local noon: `.../o3field/msr2/o3lt/<YYYY>/o3lt<YYYYMMDD>.hdf`. "Data is available between 01 January 1960 and 31 December 2025."

**Verified by fetching** (saved in `src/ozone/temis/`): GOME-2C for 2024-03-15 (45,871 bytes), 2025-12-15 (45,694), 2026-08-12 (162,456): all exist. MSR-2 for 2024-03-15 and 2025-12-15: exist; MSR-2 for 2026-08-12: 403, not there (the reanalysis stops at the end of 2025).

**Format.** HDF version 4, deflate-compressed 2-byte integers. No HDF4 library is on this machine, so I wrote a small reader with the standard library only (`scout_tools/hdf4_min.py`; it reads the attribute records and the two data sets). What it shows for the file of 2026-08-12 (the first lines of a binary file are not printable; these are its attributes):

```
Data_created_by        TM3-DAM, version 4.4
Satellite_instrument   GOME2 on METOP-C
Ozone_field_date       [2026, 8, 12, 12, 0, 0]
Number_of_longitudes   [720]    Longitude_range [-179.5, 180.0]   Longitude_step [0.5]
Number_of_latitudes    [361]    Latitude_range  [-90.0, 90.0]     Latitude_step  [0.5]
Field_O3_column        Ozone column distribution
Field_O3_std           Ozone column forecast uncertainty
Units                  Dobson units
Note                   GZIP compressed 2-byte integer arrays
```

Two data sets of (latitudes, longitudes): the ozone column and its forecast uncertainty, both whole Dobson units, rows from 90 S to 90 N, columns eastward from the first longitude. **No missing values**: every cell is filled by the model; the uncertainty field says how far the cell is from fresh data (2 to 49 DU in the August file; 25 DU at the dark south pole, 3 DU at the north pole). The site's pictures grey out cells whose uncertainty exceeds 25 DU (20 DU for MSR-2).

**The grid is not the same from file to file.** GOME-2C files of 2024-03-15 and 2025-12-15 are 240 by 181 (1.5 degrees of longitude by 1 degree of latitude, first longitude -178.5, "TM3-DAM, version 4.3"); the file of 2026-08-12 is 720 by 361 (0.5 degree, version 4.4). By file size (HEAD requests) the small grid was still used on 2026-01-15, 04-15, 05-15 and 06-15, the fine grid on 2026-03-15 and from 2026-07-15 on. A reader must take the grid from each file's own attributes. The three MSR-2 files I opened are all 720 by 361.

**How soon.** A file for today already exists (last modified 01:49 UTC today), as do yesterday's and the day before's, all rewritten this morning: the newest days are forecasts or first analyses and are replaced. The file of 2026-08-12 was last modified on 14 August. Treat anything younger than about three days as provisional.

**Terms.** The service page `https://www.temis.nl/protocols/O3global.php` (read myself) asks: "When the data is used in scientific publications, please refer to the following publication and/or dataset references": for MSR-2, R. J. van der A, M. A. F. Allaart, H. J. Eskes, "Extended and refined multi sensor reanalysis of total ozone for the period 1970-2012", Atmos. Meas. Tech. 8, 3021-3035, 2015, doi 10.5194/amt-8-3021-2015, and the dataset doi 10.21944/temis-ozone-msr2; for the single-sensor fields, H. Eskes, P. van Velthoven, P. Valks, H. Kelder, "Assimilation of GOME total ozone satellite observations in a three-dimensional tracer transport model", Q. J. R. Meteorol. Soc. 129, 1663-1681, 2003, doi 10.1256/qj.02.14; and acknowledges that the GOME-2 level-2 data come from DLR / AC SAF / EUMETSAT. Pages carry "Copyright © KNMI / TEMIS". I found no licence statement for the ozone fields. The nearest thing is an answer on `https://www.temis.nl/contact.php` about another product (the UV index): use is allowed "on the condition that you inform on us how you use the data and that you add some form of credits, for example: "Copyright © KNMI/ESA; https://www.temis.nl/"", with "no guarantees on data continuity". So: usable with citation and credit as far as the pages say, but the terms are less explicit than NASA's; if the fields end up on a public page, a short note to the service saying how they are used would follow their own stated condition.

## A3. NASA GEOS-FP assimilation (exists; heavy; not downloaded)

`https://portal.nccs.nasa.gov/datashare/gmao/geos-fp/das/Y<YYYY>/M<MM>/D<DD>/GEOS.fp.asm.inst3_2d_asm_Nx.<YYYYMMDD>_<HHMM>.V01.nc4`, eight files a day, year folders 2014 to 2026, no login. HEAD requests for the 12:00 file: 2024-03-15 (45.8 MB), 2025-12-15 (45.9 MB), 2026-08-12 (93.2 MB), all 200. Format NetCDF-4. I did not download or open one; that this collection holds total column ozone (a variable named TO3) is from my memory of the product's file specification, not checked today. A thousand days at one file a day would be 50 to 90 GB. A fallback only.

## A4. Tried and not usable

- NOAA Climate Prediction Center anonymous server `https://ftp.cpc.ncep.noaa.gov/`: `long/OMPS/` holds test files of 2015 to 2018; `long/gfs_ozone/` one forecast set of January 2021; `long/tovs_grib/` ends in 2005; `SBUV_CDR/` holds zonal and overpass profiles, not a daily global grid. No current daily gridded total ozone found there.
- ERDDAP: searches for "total ozone" on three NOAA servers (`oceanview.pfeg`, `coastwatch.pfeg`, `upwell.pfeg`) gave nothing current (only reanalysis monthly means ending 2014 or 2015).
- NOAA NESDIS public tree `https://satepsanone.nesdis.noaa.gov/pub/`: no total-ozone grid found in the folders opened (`OMI/`, `GOME/`, `product/`).
- Environment Canada's ozone maps (`exp-studies.tor.ec.gc.ca`): the server did not answer. WOUDC itself was not tried beyond that (its holdings are station records, not daily global grids).
- University of Bremen's WFDOAS page: the index answered but I did not go further, having two working sources.
- The reanalyses behind a login (MERRA-2 at the Goddard data centre, Copernicus): not touched.

## A5. The sources against each other on the three days

`compare_sources.py`: every source sampled at the Suomi NPP cell centres (nearest grid point for the TEMIS fields); difference from Suomi NPP over cells filled in both.

| day | source | 25 to 65 N: mean, SD (DU) | 25 to 65 S: mean, SD (DU) |
|---|---|---|---|
| 2024-03-15 | OMPS NOAA-20 | -0.2, 4.5 | +1.1, 2.5 |
| | OMI | -4.1, 5.5 | -0.4, 3.7 |
| | TEMIS GOME-2C, 12 UTC (1.5 x 1 deg) | +4.8, 15.3 | +6.2, 8.6 |
| | TEMIS MSR-2, 12 UTC | +3.0, 13.2 | +1.8, 7.5 |
| 2025-12-15 | OMPS NOAA-20 | -0.8, 5.3 | -0.8, 2.9 |
| | OMI | -0.3, 8.5 | +1.3, 5.0 |
| | TEMIS GOME-2C, 12 UTC (1.5 x 1 deg) | +8.2, 16.5 | +5.8, 10.3 |
| | TEMIS MSR-2, 12 UTC | +4.6, 14.8 | +3.6, 9.2 |
| 2026-08-12 | OMPS NOAA-20 | -0.7, 3.0 | +0.9, 4.4 |
| | OMI | -1.1, 4.1 | +2.1, 11.2 |
| | TEMIS GOME-2C, 12 UTC (0.5 deg) | -1.0, 9.2 | +3.9, 15.8 |

The two OMPS agree to about 1 DU in the mean and 3 to 5 DU cell by cell. The TEMIS fields sit 3 to 8 DU higher on two of the days and scatter 9 to 16 DU against OMPS cell by cell. Part of that scatter is time: the TEMIS field is one instant (12 UTC) for the whole globe, the NASA grid is early afternoon local time at every longitude, and ozone patterns move with the weather. I did not separate that from the coarser grid or from model smoothing. For comparison, day-to-day ozone changes at one place have a standard deviation of 15 to 35 DU (B5), so either source resolves them, the OMPS grids better.

## A6. Which to use, and why

- **Main series: OMPS NOAA-20, v2.0.** Complete from 2024-01-01 to within three days of today in the listings, one processing version throughout (all of 2024 and 2025 reprocessed on 2026-08-12), plain text that twenty lines of Python read, the most explicit terms, and 86 to 96 per cent of mid-latitude cells filled on the test days.
- **Check and gap-filler: OMPS Suomi NPP, v2.1.** Fuller on each test day (90 to 100 per cent) and agreeing with NOAA-20 to about 1 DU, but with six days missing in July 2026 and nothing since 31 October 2026.
- **Independent, gap-free second source: TEMIS GOME-2C assimilated field.** A different satellite, a different retrieval and a model in between; it has a value everywhere, including north of 61 N in midwinter, with its own uncertainty per cell. Costs: HDF4 (the small reader is in the tools folder), a grid that changes between files, an offset of some DU against OMPS, less explicit terms. MSR-2 is the tidier product for 2024 and 2025 but has no 2026.
- OMI adds little: a quarter of the cells are empty.
- For the named ground stations in the overpass list, the station files give the nearest pixel directly, but only to early July 2026 (Suomi NPP).

A full NOAA-20 set, January 2024 to October 2026, is about 1,035 files of 203 kB (some 210 MB), and at one request every two seconds about 35 minutes. Year folders `annual_zip/` exist under `omps_nm/data/` and `omi/data/ozone/` in the Goddard tree (dated 2023 and 2025); I did not look inside.

---

# Job B. What is in print

## B1. Has anyone shown that broadband zenith twilight brightness follows total ozone?

**Short answer: not shown; twice touched; once tested on a single meter and reported as weak.** I found no paper showing, with a network of sky-brightness meters or with one, that the zenith twilight reading follows the ozone column from day to day or through the year. What exists:

1. **M. F. Aboushelib and A. B. Morcos, "Influence of light pollution and atmospheric conditions on twilight sky brightness at the Kottamia Astronomical Observatory", Scientific Reports 16, 38329, published 17 November 2026** (twelve days ago), `https://www.nature.com/articles/s41598-026-74791-y`. Read myself (the article page; saved). One SQM (model SQM-LU-DL-V) pointed at the zenith at the Kottamia observatory in Egypt (I did not find its latitude printed; the ozone overpass file for Cairo, used in B5, is at 30.1 N), November 2021 to January 2023; **monthly** means of zenith brightness as a function of solar elevation; compared with monthly aerosol optical depth and water vapour (MODIS) and monthly total ozone (AIRS, 1 degree). Their conclusion in words: "variations in aerosols contributed significantly to the observed changes in twilight sky brightness, whereas water vapor provided a secondary contribution and ozone had only a minor influence on the broadband SQM measurements"; "OTC exhibited only a weak relationship with the measured ZSB"; their Table 2 rates the influence of ozone "Low". **A measured value exists** (correlation coefficients between monthly brightness and each of the three quantities, in the paragraph after their Fig. 12): see the values file. Things to know when weighing it, all from the paper: one meter; fifteen monthly points; the months are not screened for cloud (they keep January 2022, which they say was under thick cloud); the ozone is a monthly mean; the meter is an SQM (bluer passband than the TESS-W); the site is in a region where the yearly ozone range is small (Cairo, B5). The aerosol relation they find is at solar elevations of -6 to -15 degrees, and they say it is not significant above -5 degrees. Their explanation of the weak ozone result is an argument, not a model run: "the SQM is a broadband photometric instrument that integrates light over a wide spectral range (~ 300–700 nm). Consequently, variations in ozone abundance produce only a limited effect on the integrated sky brightness". This is the only direct test I found, and it is the closest prior art to the question.

2. **J. Puschnig, S. Wallner, A. Schwope, M. Näslund, "Long-term trends of light pollution assessed from SQM measurements and an empirical atmospheric model", MNRAS 518, 4449 (2023), arXiv:2210.09177.** Read myself (the arXiv text, an earlier scout's copy at `/home/agent1/night/lit/src2/arxiv_2210.09177_flow.txt`). Twenty-six SQMs in Sweden, Germany and Austria. A penalised linear regression of sky brightness on fifteen atmospheric quantities from the Copernicus services, **one of which is total column ozone ("tco3")**. Applied to night-sky brightness, their words: "the total column of ozone leaves impact on some rural places"; "Ozone makes no difference for the modeling of our urban and intermediate sites. However, models that include ozone as a feature reduce the residual scatter of some rural sites such as ULI, GIS, GRU." The same model is then applied to twilight readings, to separate the atmosphere from the ageing of the meter: "we now also account for atmospheric changes that may impact the twilight observations ... we utilize the same atmospheric model"; "Note the strong seasonal variation of NSB during twilight and how accurate the atmospheric model is able to predict them for both the urban site and the rural site." So ozone is among the predictors of a model that reproduces the seasonal swing of twilight readings, but the paper does not say what share of the twilight swing ozone carries, gives no coefficient for it that I could find, and its ozone statement is about the night sky. I count this as a hint, not a demonstration. (Its table of which predictors survived the selection lists "tco3" for many sites; I did not find per-predictor sizes.)

3. **J. Puschnig, M. Näslund, A. Schwope, S. Wallner, "Correcting sky-quality-meter measurements for ageing effects using twilight as calibrator", MNRAS 502, 1095 (2021), arXiv:2012.04042.** Read myself (earlier scout's copy). Twilight readings at solar zenith angles of 96 to 97 degrees in Vienna, Potsdam and Stockholm show "strong seasonal NSB variations, in particular for Stockholm. It seems that the amplitude of the seasonal variation is a function of geographic latitude as well. A possible explanation for that may be the increase of snow coverage and snow depth with latitude". Ozone appears only as one of three quantities checked for a long-term trend ("no significant trend was found"). So: a seasonal swing of twilight readings in sky meters, growing with latitude, was seen and put down tentatively to snow, not to ozone. (Total ozone's yearly range also grows with latitude, B5.) A scatter figure from this paper is in the values file.

4. **R. L. Lee Jr., W. Meyer, G. Hoeppe, "Atmospheric ozone and colors of the Antarctic twilight sky", Applied Optics 50, F162 (2011), doi 10.1364/AO.50.00F162.** Abstract only (from the DataCite record of the paper's supplement, saved). Digital images of the twilight zenith and antisolar sky at Neumayer Station through several months of 2005, looking for less blue twilights when the ozone hole opens: "Our colorimetric analysis of these images shows only weak correlations between ozone concentration and twilight colors"; "spectral extinction by aerosols seems as important as ozone absorption in explaining colors seen throughout the twilight sky." This is colour, not brightness, and cameras, not photometers. No number in the abstract; the paper itself is behind the publisher's wall and was not read.

5. **The physics is old and agreed.** E. O. Hulburt, "Explanation of the brightness and color of the sky, particularly the twilight sky", J. Opt. Soc. Am. 43, 113 (1953): not read (the publisher's and an index site's pages refused automated clients); known here through A. Lange, A. Rozanov, C. von Savigny, "Revisiting the question 'Why is the sky blue?'", Atmos. Chem. Phys. 23, 14829 (2023), read myself: "Hulburt (1953) concluded that for a solar zenith angle (SZA) of 90° only 1/3 of the blue colour of the sky of the zenith is caused by Rayleigh scattering and 2/3 by absorption of solar radiation in the Chappuis bands of O3", which their own model confirms (66 per cent at 300 DU). C. N. Adams, G. N. Plass, G. W. Kattawar, "The influence of ozone and aerosols on the brightness and color of the twilight sky" (NASA contractor report, 1973, `https://ntrs.nasa.gov/api/citations/19730020661/downloads/19730020661.pdf`; journal version J. Atmos. Sci. 31, 1662, 1974, not read): read myself (report). O. S. Ugolnikov and I. A. Maslov use measured ozone profiles to take the Chappuis absorption out of their twilight colour analysis (arXiv:1607.02597, read myself: "Analysis of sky color behavior during the light period of twilight with account of ozone Chappuis absorption"), and state elsewhere (arXiv:1807.04365, earlier scout's copy) that "Due to Chappuis absorption bands of stratospheric ozone, the effective shadow of the Earth is 15-20 km higher than its geometric altitude". F. Patat, O. S. Ugolnikov, O. V. Postylyakov, "UBVRI twilight sky brightness at ESO-Paranal", Astron. Astrophys. 455, 385 (2006), arXiv:astro-ph/0604128, read myself: their data start at 6 degrees of depression, and they note that the earlier phase (0 to 6 degrees) is where "the ozone and aerosol stratospheric concentration is maximum" along the shadow boundary; no seasonal or ozone analysis.

6. **The reverse use is routine with spectrometers.** Total ozone is measured from zenith-sky twilight spectra in the Chappuis bands (the SAOZ instruments of the NDACC network): F. Hendrick and others, "NDACC/SAOZ UV-visible total ozone measurements: improved retrieval and comparison with correlative ground-based and satellite observations", Atmos. Chem. Phys. 11, 5975 (2011), read myself. Those instruments resolve the band's structure; none is a broadband meter. So "zenith twilight light carries the ozone column" is established for spectra; "a broadband sky meter shows it" is what is missing.

**Searched and found nothing more on ozone:** two web searches (thorough mode) pairing sky quality meter / SQM / TESS-W and twilight zenith brightness with ozone and Chappuis; three more on twilight zenith brightness and total ozone without naming a meter (one in thorough mode); and one naming Bará, Kocifaj, Posch, Hänel, Kyba and Puschnig with twilight and ozone. They returned only the papers above. I did not open each of those authors' papers; the claim is "no search result and no paper read mentions it", not "every paper checked". Not reached at all: G. V. Rozenberg's "Twilight" (no open copy); J. V. Dave and C. L. Mateer, J. Geophys. Res. 73, 6897 (1968) (citation confirmed, text not found open); the Abastumani twilight series of the 1940s to 1960s (one search, nothing); M. J. Koomen and others 1952 (not looked for). P. Fiorentin and others, "SQM ageing and atmospheric conditions", Sensors 25, 516 (2025) came up in a search and concerns the night sky and aerosol; not opened.

## B2. Expected size of the effect, from models

No paper gives the sensitivity of a broadband visible zenith reading at 4 to 6 degrees of solar depression to total ozone. Three published model results bracket it, and they agree with each other where they overlap.

**(a) T. Wagner and J. Puķīte, "Absolute radiance calibration in the UV and visible spectral range using atmospheric observations during twilight", Atmos. Meas. Tech. 17, 277 (2024), `https://amt.copernicus.org/articles/17/277/2024/amt-17-277-2024.pdf`. Read myself; numbers are figure readings.** Spherical radiative transfer (SCIATRAN, multiple scattering, refraction, polarisation), zenith view, US standard atmosphere with 345 DU, surface albedo 0.05, tropospheric aerosol optical depth 0.1, a background stratospheric aerosol layer. Their Fig. 4 (page 282) and Fig. A3 (pages 292 and 293) plot the ratio of zenith radiance when "O3_plus_20%" (the whole ozone profile raised by 20 per cent) to the standard, against solar zenith angle 85 to 93 degrees. My readings from 400-dpi renderings (error about 0.005), and the logarithmic sensitivity S = -ln(ratio)/ln(1.2), that is, the per cent fall in radiance for a 1 per cent rise in ozone (`theory_table.py`, output block A):

| wavelength | ratio at 85 / 88 / 90 / 93 deg | S at 85 / 88 / 90 / 93 deg |
|---|---|---|
| 500 nm | 0.982 / 0.973 / 0.964 / 0.935 | 0.10 / 0.15 / 0.20 / 0.37 |
| 540 nm | 0.960 / 0.936 / 0.918 / 0.865 | 0.22 / 0.36 / 0.47 / 0.80 |
| 580 nm | 0.936 / 0.905 / 0.875 / 0.806 | 0.36 / 0.55 / 0.73 / 1.18 |
| 620 nm | 0.943 / 0.915 / 0.888 / 0.829 | 0.32 / 0.49 / 0.65 / 1.03 |
| 660 nm | 0.972 / 0.957 / 0.941 / 0.905 | 0.16 / 0.24 / 0.33 / 0.55 |
| 700 nm (rough) | 0.983 / - / 0.975 / 0.957 | 0.09 / - / 0.14 / 0.24 |
| 460 nm (rough) | about 0.99 throughout | about 0.06 |

The sensitivity is still rising at 93 degrees, the end of their curves: between 90 and 93 degrees it grows 1.6 to 1.8 times at every wavelength. Their text: "the correct ozone total column for the day(s) of the measurements should be used (especially for wavelengths between about 500 and 650 nm)".

**(b) Lange, Rozanov, von Savigny 2023 (cited in B1), Fig. 5 (page 14834). Read myself; figure traced.** Zenith radiance spectrum at solar zenith angle 90 degrees with 300 DU and with no ozone (SCIATRAN). Tracing both curves from a rendering (`trace_lange_fig5.py`): the ratio with/without is 0.97 at 450 nm, 0.83 at 500, 0.62 at 550, 0.48 at 600, 0.58 at 625, 0.70 at 650, 0.83 at 680 nm; that is, a slant ozone optical depth of 0.72 at 600 nm. Scaled to 345 DU these give 0.22, 0.49, 0.75, 0.66, 0.35 at 500, 540, 580, 620, 660 nm, against 0.20, 0.47, 0.73, 0.65, 0.33 from (a) at 90 degrees: the two agree within the reading error (both use the same model family, so this checks my readings more than the physics).

**(c) Adams, Plass and Kattawar 1973 (cited in B1), Figs. 6, 8 and 11. Read myself; by eye from the scan.** Single scattering only, Rayleigh atmosphere with and without 0.35 cm (350 DU) of ozone. At solar zenith angle 90 degrees the zenith radiance at 0.6 micron is about 1.45e-3 without ozone (Fig. 6) and 0.70e-3 with (Fig. 8): ratio about 0.48, as in (b). At 96 degrees only the with-ozone case is plotted (Fig. 11): the zenith curve falls from about 5e-6 at 0.45 micron to about 1.7e-6 at 0.59 micron and rises to about 8e-6 at 0.74 micron. The blue-to-orange ratio (0.45 against 0.6 micron) is thus about 2.9 at 96 degrees against about 1.8 at 90 degrees (1.25e-3 against 0.70e-3 in Fig. 8) and about 1.0 with no ozone at 90 degrees (Fig. 6): the orange dip deepens with depression, as in (a) and (d), but with no without-ozone curve at 96 degrees I cannot turn it into a ratio. Their text: "The radiance for a fixed value of θ now shows a pronounced minimum near λ = 0.6μ due to the ozone absorption."

**(d) Path length.** The zenith-sky ozone air mass factor at 510 nm (the slant column the light has crossed, in units of the vertical column) is 16.2 to 16.5 at 90 degrees (Hendrick and others 2011, caption of Fig. 3: "16.20, 16.22, and 16.52" for tropical, high and middle latitudes; read myself) and rises to about 17.5 at 90, 21 at 91, 24.5 at 92, 28 at 93 and 29 to 31.5 at 94 degrees, flattening (L. Gómez-Martín and 7 others, "UV/Vis stratospheric air mass factors considering photochemistry at two Antarctic stations", Atmos. Meas. Tech. 19, 4393 (2026), Fig. 8, top left; figure reading; a spherical Monte Carlo model at 64 S). So the path through the ozone at 94 degrees is about 1.7 times that at 90 degrees, the same factor as in (a) and (c). I found no published air mass factor or with/without-ozone curve including multiple scattering beyond 94 degrees.

**For the meter's passband (my arithmetic, not a published number).** Averaging (a) over 400 to 740 nm with the twilight spectrum of (b) as weights (`theory_table.py`, block B; the values at the band's ends are my assumptions):

| | solar zenith angle 90 deg | 93 deg |
|---|---|---|
| S for a flat response | 0.24 | 0.35 |
| S for a response rising 2.5-fold from 400 to 740 nm (a silicon diode behind a flat filter, roughly the TESS-W) | 0.27 | 0.40 |
| +1 per cent ozone | 0.0026 to 0.0030 mag fainter | 0.0038 to 0.0043 mag fainter |
| +10 DU at 300 DU | 0.009 to 0.010 mag fainter | 0.013 to 0.014 mag fainter |

An independent run of the same sum from (b) alone, stretching the path by 1.7 for 94 degrees, gives S = 0.33 to 0.38 (`band_sensitivity.py`), and says the band as a whole is 0.3 mag (90 degrees) to 0.4 to 0.5 mag (path stretched 1.7 times) fainter than it would be with no ozone at all. For a depression of 5 degrees (zenith angle 95) the published curves have to be extrapolated; taking S between 0.25 and 0.45 as the honest range:

- **Through the year** (zonal-mean ozone ranges of B5): 0.04 to 0.07 mag peak to trough at 30 to 35 N, 0.06 to 0.11 at 40 to 45 N, 0.07 to 0.13 at 50 to 55 N, 0.08 to 0.15 at 60 to 65 N, 0.05 to 0.10 at 35 to 40 S; faintest when ozone is highest (March and April in the north), brightest when it is lowest (September to November).
- **From day to day**: one standard deviation of ozone about its monthly level (10 per cent in a mid-latitude winter, 5 per cent in summer, B5) is 0.03 to 0.05 mag in winter and 0.01 to 0.02 mag in summer.

Cautions on these numbers. They rest on one model family at angles up to 93 degrees and on single scattering beyond. A broadband reading is not exponential in the ozone amount (the orange saturates first and the weight moves to the blue and the far red), so S itself falls a little as ozone rises. The redder the passband's weight, the larger S up to about 620 nm; a meter with real response beyond 700 nm (weak ozone absorption, strong aerosol effect) is diluted. The models have a fixed, clean aerosol; real haze changes the spectrum that does the weighting. And the agreement in size with a 0.1 mag yearly swing is no evidence by itself: B3 lists other yearly terms of the same size.

## B3. Other things that change twilight brightness at a fixed solar depression through the year

| cause | published size | phase | source and how read |
|---|---|---|---|
| Sun's distance | perihelion 147.095, aphelion 152.100 million km: flux ratio 1.069 = **0.073 mag** peak to trough (`theory_table.py`, block E) | brightest early January, faintest early July | NASA Earth fact sheet, `https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html`, read myself; the arithmetic is mine. Exact and removable. |
| Density of the stratosphere | air density at 45 N is about 95 per cent of the standard atmosphere in January and 107 per cent in July at 30 km, and about 93.5 and 112 per cent at 40 km; at 60 N about 90 and 107 per cent at 30 km, 88 and 116 per cent at 40 km. If the singly scattered zenith light follows the density of the layer just above the Earth's shadow (its geometric height at the zenith is 8.8 km at 3 degrees and 35.1 km at 6 degrees of depression, Patat and others 2006, Table A.1, as read by an earlier scout; ozone and Rayleigh screening raise the effective height further, by 15 to 20 km according to Ugolnikov and Maslov for 96 to 98 degrees), that is **0.13 to 0.20 mag at 45 N and 0.19 to 0.30 mag at 60 N**, January to July (block G) | brightest in July, faintest in January | Handbook of Geophysics and the Space Environment (Air Force Geophysics Laboratory, 1985), chapter 14 ("Standard and reference atmospheres"), Figure 14-13 "Latitudinal density-height cross-sections for January and July", `https://www.ngdc.noaa.gov/stp/space-weather/online-publications/miscellaneous/afrl_publications/handbook_1985/Chptr14.pdf`; figure reading from contour lines 5 per cent apart, good to perhaps 2 or 3 per cent. The step from density to brightness is the classical one (the title of E. O. Hulburt, "The brightness of the twilight sky and the density and temperature of the atmosphere", J. Opt. Soc. Am., 1938, says as much; title confirmed by a search, paper not read) and is my inference here, not a number from a paper. |
| Temperature, as modelled | raising the whole temperature profile by 20 K brightens the zenith at 93 degrees by 4.7 per cent at 500 nm, 8.1 at 540, 10.6 at 580, 7.5 at 620 nm (3.8 per cent at 580 nm at 90 degrees) and slightly dims it at 700 nm: 0.003 to 0.006 mag per kelvin at 93 degrees | as temperature | Wagner and Puķīte 2024, Fig. 4 and A3, curve "T_plus_20K"; figure reading. Caution: the paper does not say how density and the ozone amount were held when temperature was changed; the wavelength pattern of this curve looks like that of an ozone decrease, so part of it may be ozone number density changing with the gas law. Do not use it as a clean density number. |
| Pressure at the ground | deep-twilight zenith brightness at two observatories differs by 0.27 ± 0.03 mag in V where the pressure ratio alone gives 0.28: "the deep twilight sky brightness is proportional to the atmospheric pressure" (depressions 5.5 to 11 degrees). In the model above, a 2 per cent pressure change moves the 85 to 93 degree radiance by 2 per cent or less | weather, weak yearly term | Patat, Ugolnikov, Postylyakov 2006, section 4, read myself (earlier scout's copy); Wagner and Puķīte 2024, curve "p_minus_2%", figure reading. Yearly swings of monthly surface pressure are of the order of 1 per cent, so about 0.01 mag. |
| Stratospheric aerosol | removing a background layer of optical depth 0.012 at 18 to 33 km changes the zenith radiance at 93 degrees by about -14 per cent at 700 nm, -10 at 660, -4.5 at 620, -2.5 at 580 nm, and by +2 to +4 per cent at 85 to 91 degrees at 460 to 540 nm | not seasonal in itself; follows eruptions and fires and their slow decay | Wagner and Puķīte 2024, curve "no_strat", AOD 0.1 panels; figure reading. Red-heavy, so it weighs more in a TESS-W than in an SQM. Larger after eruptions; the earlier notes (`/home/agent1/night/lit/scout-tonga.md`, `scout-haze.md`) cover that. |
| Tropospheric aerosol | "for visible wavelengths ... uncertainties from about 4 % at 420 nm to 10 % between about 550 and 700 nm" if the optical depth is known only to 0.05; the kind of aerosol matters as much as the amount (biomass-burning type against urban: +10 to +19 per cent at 85 degrees at 580 to 700 nm, falling to +2 or +3 per cent at 91 to 93 degrees) | summer haze, dust seasons, fires | Wagner and Puķīte 2024, abstract and Fig. 4, read myself / figure reading. Aboushelib and Morcos 2026 find aerosol the leading term in their monthly twilight means at 6 to 15 degrees of depression (B1). |
| Ground albedo and snow | albedo 0.03 or 0.1 against 0.05 changes the 85 to 93 degree zenith radiance by about 1 per cent or less at 460 to 700 nm. For snow no twilight number was found: "the high albedo of the snow ... will increase the sky brightness by a small amount at sunset. However this effect decreases with increasing solar zenith angles and is negligible once the sun has set" | winter and spring snow | Wagner and Puķīte 2024, curves "alb_0.03" and "alb_0.1", figure reading; S. L. Kenyon and J. W. V. Storey, "A review of optical sky brightness and extinction at Dome C, Antarctica", arXiv:astro-ph/0511510, read myself (they cite Anderson and Lloyd 1990, not read). Against that, Puschnig and others 2021 suggest snow for the seasonal swing of their twilight readings at 6 to 7 degrees of depression (a suggestion, no number). |
| Cloud | no model number sought; thin high cloud in the sunlit layer changes twilight greatly | winter-heavy | Wagner and Puķīte 2024 show clear and all-sky radiances separating; not quantified here. The meters' own infrared sky temperature is the usual screen. |
| The meter's temperature | see B4: 0.002 mag per degree left over in a temperature-compensated SQM | follows the meter's temperature (summer against winter); take the sign from the paper's figures: its abstract says the reported radiance falls as temperature rises, its correction formula adds 0.00212 mag per degree | B4 |

Three yearly terms besides ozone therefore have known phases: the Sun's distance (January bright), the stratosphere's density (July bright), and the instrument's temperature. Ozone's own phase (B5) is March to April faint, September to November bright. They are of similar size, so a yearly curve alone cannot assign the swing; the day-to-day test, or the difference between latitudes and hemispheres, can.

## B4. The TESS-W photometer

- **Sensor and passband.** "The sky brightness detector is a TSL237 photodiode that converts light to frequency. It is the same sensor used by the SQM photometer ... However, the bandpass of TESS is more extended to the red range because of the use of a dichroic filter"; "The SQM uses a Hoya CM500 filter for nominally limiting its effective bandpass to 400–650 nm, whereas TESS is fitted with a dichroic filter that limits it to the 400–740 nm spectral band": M. R. Alarcon, M. Serra-Ricart, S. Lemes-Perera, M. Mallorquín, "Natural night sky brightness during solar minimum", Astron. J. 162, 25 (2021), arXiv:2105.01066, appendix A.2 and Fig. 16; read myself (earlier scout's copy in `/home/agent1/night/lit/src5/`). The response curves themselves are drawn in J. Zamorano and others, "STARS4ALL night sky brightness photometer", Int. J. Sustainable Lighting (2017), Fig. 3 (sensor, filter and their product), and measured for two units in S. Bará, C. E. Tapia, J. Zamorano, "Absolute radiometric calibration of TESS-W and SQM night sky brightness sensors", Sensors 19, 1336 (2019), Fig. 1; both read myself as text (earlier copies); I did not take numbers off those curves. The datasheet's sensor response rises through the visible to a maximum near 700 nm (statement in a paper quoted in the earlier notes), so within 400 to 740 nm the red end weighs most: the orange, where ozone absorbs, is well inside the band, and so is the 680 to 740 nm stretch where ozone hardly absorbs and aerosol matters most.
- **Field of view** 17 degrees full width at half maximum, zenith (Bará and others 2019, read myself).
- **Is the reading corrected for temperature? No, as far as the open sources show.** The magnitude is "m = ZP − 2.5 log10(f − fD)" with a laboratory zero point (Alarcon and others 2021, eq. A1; Bará and others 2019), and the dark frequency "turns out to be negligible in most cases" at night temperatures. The published firmware source (the maker's public repository, version 3.2, an earlier scout's saved copy `q3_gh_cristogg_TESS-W_tess-w-v32_tess-w-v32.ino.txt`, read not run) computes `mv = ConstI - 2.5*log10(HzTSL);` in its function `HzToMag`, with no temperature term; temperature there drives only the window heater and the display. The monthly data files carry the enclosure temperature beside each reading, so a check against it is possible.
- **The sensor's own temperature coefficient.** TSL237 datasheet (two copies on a datasheet archive, earlier scout's files, lines read myself): "Temperature coefficient of output frequency", "Wavelength < 700nm, fO = 50 kHz": "± 200 ppm/°C"; dark frequency typically 0.1 Hz at 25 °C and up to 2 Hz at 50 °C (the dark-frequency figures are from the earlier scout's notes on the same datasheet, not re-read by me). Taken at face value, 200 ppm per degree is 0.0002 mag per degree, 0.007 mag over 30 degrees, sign not given; the datasheet says nothing for wavelengths above 700 nm, which the TESS-W passes to 740 nm. At twilight levels near 12 mag the meter reads about 2,400 Hz (zero point 20.44, the mean quoted by Alarcon and others 2021), so the dark frequency does not matter.
- **Published tests against temperature.** For the SQM: S. Schnitt, T. Ruhtz, J. Fischer, F. Hölker, C. C. M. Kyba, "Temperature stability of the Sky Quality Meter", Sensors 13, 12166 (2013), `https://pmc.ncbi.nlm.nih.gov/articles/PMC3821345/`, read myself. Two SQM-LU in a climate chamber under a steady lamp: "The reported radiance was found to be negatively correlated with temperature, but remained within 7% of the initial reported radiance over a temperature range of −15°C to 35°C"; their approximate correction is "SQMcorr = SQMrep − 0.042 + 2.12 × 10−3 × T" (magnitudes, T in °C as reported by the meter), with the caveat that "it is unclear whether the observed changes in radiance are due to changes in the view direction or incorrect temperature compensation". That is 0.002 mag per degree left over in a meter that does compensate: 0.06 mag over a 30-degree yearly range, the size of the effect being looked for. **For the TESS-W I found no published temperature test** (one search; the calibration and manual documents read by the earlier scouts contain none). The optical parts add their own unknowns: the edges of an interference (dichroic) filter move with temperature and with the angle of the light, which I state from general knowledge, not from a source traced today.

## B5. How total ozone varies

All numbers here are from NASA's open files, computed by `ozone_stats.py` (output saved as `scout_tools/out_ozone_stats.txt`); they are measurements summarised by me, not quotations.

**Through the year: zonal monthly means of OMPS (Suomi NPP), averaged over 2012 to 2023, DU** (`zm_month_ozone_NM.txt`):

| band | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | highest | lowest | range | range / mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30-35 N | 286 | 294 | 305 | 314 | 313 | 302 | 295 | 288 | 281 | 272 | 271 | 278 | 314 Apr | 271 Nov | 43 | 15% |
| 40-45 N | 344 | 355 | 360 | 357 | 346 | 330 | 311 | 300 | 292 | 286 | 297 | 322 | 360 Mar | 286 Oct | 74 | 23% |
| 50-55 N | 375 | 396 | 397 | 387 | 370 | 350 | 330 | 312 | 303 | 306 | 321 | 347 | 397 Mar | 303 Sep | 94 | 27% |
| 60-65 N | 388 | 403 | 410 | 406 | 382 | 348 | 325 | 309 | 304 | 310 | 321 | no data | 410 Mar | 304 Sep | 107 | 30% (winter months thinly sampled) |
| 35-40 S | 273 | 270 | 268 | 269 | 279 | 294 | 307 | 319 | 326 | 324 | 307 | 286 | 326 Sep | 268 Mar | 58 | 20% |

(25-30 N: 39 DU, 14%; 35-40 N: 58 DU, 19%; 45-50 N: 85 DU, 25%; 55-60 N: 101 DU, 28%; 30-35 S: 44 DU, 16%; 40-45 S: 69 DU, 23%.)

The shape is not a sine. By January the zonal mean at 40 to 55 N has already recovered about three quarters of the way from the autumn minimum to the spring maximum (344 against 286 and 360 at 40-45 N; 375 against 303 and 397 at 50-55 N). The months of lowest ozone are September to November. From August to December the monthly mean is below the mean of the twelve months in every northern band of the table (there is no December value at 60-65 N); July is below it north of 40 N; January is above it north of 40 N (and still below it at 30-35 N). The southern mid-latitudes run half a year out of step (highest in September, lowest in March).

**From day to day: one value a day over eight stations, OMPS overpass files, 2013 to 2025** (nearest pixel within 100 km). First number: standard deviation of the daily value about the mean of the 31 days centred on it; second: standard deviation of the change from one day to the next.

| station (latitude) | Dec-Feb | Mar-May | Jun-Aug | Sep-Nov |
|---|---|---|---|---|
| Oslo (59.9 N) | 42 DU (12.7%); 39 DU | 35 (9.5%); 31 | 21 (6.2%); 19 | 24 (8.2%); 23 |
| Belsk (51.8 N) | 37 (11.0%); 36 | 31 (8.5%); 29 | 17 (5.3%); 16 | 21 (7.1%); 21 |
| Hohenpeissenberg (47.8 N) | 36 (10.9%); 35 | 30 (8.4%); 28 | 16 (5.1%); 16 | 21 (7.3%); 21 |
| Madrid (40.5 N) | 30 (9.6%); 30 | 30 (8.8%); 27 | 14 (4.4%); 15 | 18 (6.4%); 16 |
| Boulder (40.1 N) | 31 (9.8%); 31 | 28 (8.3%); 28 | 11 (3.7%); 11 | 18 (6.6%); 18 |
| Cairo (30.1 N) | 23 (7.7%); 19 | 19 (6.2%); 18 | 6 (2.2%); 6 | 9 (3.3%); 8 |
| Buenos Aires (34.6 S) | 11 (3.9%); 11 | 14 (5.2%); 13 | 21 (7.3%); 20 | 17 (5.8%); 17 |
| Lauder (45.0 S) | 15 (5.5%); 17 | 18 (6.5%); 18 | 27 (8.2%); 26 | 20 (5.9%); 21 |

So at northern mid-latitudes the day-to-day scatter is about 10 per cent (30 to 37 DU) in winter and about 4 to 5 per cent (11 to 17 DU) in summer, and a single day's swing is as large as a third to a half of the whole yearly range. At 30 N in summer there is almost nothing to follow (2 per cent). The station's yearly ranges from the same files: Oslo 95 DU, Belsk 85, Hohenpeissenberg 83, Madrid 67, Boulder 70, Cairo 41, Buenos Aires 39, Lauder 94.

A published statement of the pattern, for citation: the WMO/UNEP ozone assessments' "Twenty Questions" (question 3, `https://www.csl.noaa.gov/assessments/ozone/2022/downloads/twentyquestions/Q3.pdf`) describe the northern spring maximum, the autumn minimum and the larger daily to seasonal variation outside the tropics; secondary (search summary), not opened.

## B6. What I could not find or reach

- Any paper showing a day-to-day relation between a broadband zenith twilight reading and total ozone. Any network study at all. Any TESS-W study of twilight.
- A published sensitivity of broadband visible zenith radiance to ozone at 94 to 96 degrees with multiple scattering; the curves stop at 93 degrees (radiance) and 94 degrees (air mass factor). A with-and-without-ozone pair at 96 degrees (Adams and others plot only the with-ozone case).
- A published response of zenith twilight radiance to snow-covered ground at 94 to 96 degrees.
- A published temperature test of the TESS-W; the datasheet coefficient above 700 nm.
- Hulburt 1953 and 1938, Rozenberg 1966, Dave and Mateer 1968, Adams, Plass and Kattawar 1974 (journal version), Lee, Meyer and Hoeppe 2011 (full text), Koomen and others 1952: not read, for the reasons given where each is named. An index site (scilit) and a figshare page answered 403 to an automated client and were left alone; the Mainz spectral atlas returned a web page in place of the ozone cross-section table, so no cross-section value is quoted here.
- NASA's Earthdata page on data use (403): the NASA terms above are from three other NASA pages.
- TEMIS: a licence statement for the ozone fields.
- Not checked today though stated: that the GEOS-FP 2-D assimilation files contain total ozone (A3).


---

Clock (shell, UTC) at the end of the work: 2026-11-29 17:36:02.
