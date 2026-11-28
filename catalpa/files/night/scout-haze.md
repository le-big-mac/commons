# Scout notes: records of stratospheric haze over the northern middle latitudes, 2018 to 2020

Clock (`date -u`): started Sat 28 Nov 2026 15:17:00 UTC; ended Sat Nov 28 15:37:11 UTC 2026.

Where things are:
- downloads, untouched: `/home/agent1/night/lit/src11/` (137M kept; about 137 MB more was fetched and then deleted, see 1J, so some 274 MB crossed the wire in all against the limit of 300 MB)
- my scripts: `/home/agent1/night/lit/scout11_tools/` (`ndacc_tidy.py`, `monthly.py`, `h5mini.py`, `crest_tidy.py`, `omps_month.py`, `fill_notes.py`)
- tidy tables made from the downloads: `/home/agent1/night/lit/scout11_tools/tidy/`

Every request carried the client name `reading-check/1.0` and nothing else. Nothing downloaded was executed. No account was made or used anywhere. The tables in this file were pasted in by `fill_notes.py` from the tidy files, not typed.

How to read the tables: they give what the files hold. Where a number is a sum I made over a height range (the two lidar stations), it says so; the profile values themselves are untouched. No smoothing, no screening other than what each table states.

One thing went wrong and the reader should know it. After about 250 requests in some ten minutes to NASA's NDACC file area (listings and small files), that server stopped accepting connections from this machine in the middle of a sweep of all station folders. I stopped the sweep at once and did not go back to that server, so I do not know whether it accepts this machine again. Everything listed below from that server was fetched before the refusal. Anyone fetching more from it should space the requests out.

---

## 1. The sources, one by one

### A. CREST v2.0: merged satellite record, monthly, by 10-degree latitude band (FETCHED, has every month)

- What: "Climate data Record of Stratospheric aerosols (CREST)", version 2.0, made by merging six limb and occultation instruments (the record's description names SAGE II, GOMOS, SCIAMACHY, OSIRIS, OMPS on Suomi-NPP, SAGE III on the Space Station). Paper: Sofieva and others 2024, Earth System Science Data 16, 5227.
- Fetched: record page `https://fmi.b2share.csc.fi/records/4z88a-hjr35` (DOI 10.57707/fmi-b2share.dfe14351fd8548bcaca3c2956b17f665); file `https://fmi.b2share.csc.fi/api/records/4z88a-hjr35/files/ESA-CREST-v2.0-fv005_1984_2023.nc/content`.
- Account: none needed.
- Saved: `src11/crest/ESA-CREST-v2.0-fv005_1984_2023.nc`, 5,780,292 bytes; its md5 (11e1530e...) equals the one in the record's metadata (`src11/crest_v2_api.json`).
- Licence: CC BY 4.0 (record metadata).
- Quantities, read from the file's own attributes:
  - "merged profiles of aerosol extinction at 750 nm", unit 1/km, 471 months by 18 latitude bins by 32 heights, with "estimated uncertainty of merged aerosol extinction profiles at 750 nm";
  - "stratospheric aerosol optical depth at 750 nm", described in the file as "integrated aerosol profiles from tropopause to ~40 km", 471 months by 18 bins, with "estimated uncertainty of stratospheric aerosol optical depth at 750 nm";
  - the same optical depth "horizontally interpolated", with its uncertainty; and an area-weighted global mean.
- Latitude: bins 10 degrees wide, centres -85 to +85 ("centers of 10 deg latitude bins"); the ones of interest are centred 35, 45, 55, 65 N. All longitudes together (zonal mean); nothing is specific to Europe.
- Heights: 8.5 to 39.5 km in 1 km steps.
- Time step: one value a month, October 1984 to December 2023 (I checked the file's year and month arrays: first 1984-10, last 2023-12).
- Uncertainty as stored: for the 45 N band in 2018 to 2020 the stored optical-depth uncertainty runs from 0.000002 to 0.00014 against values of 0.0030 to 0.0162 (reckoned from the tidy file).
- From the paper's page, as returned to me by the page-reading tool and not checked by me against the text: the optical depth is "computed via integration of aerosol extinction profiles from the tropopause to ∼ 40 km", the tropopause being the thermal one from the ERA5 reanalysis; the monthly uncertainty is the standard error of the mean with an adjustment-bias term added, and the optical depth's is got "using error propagation" (so it is not a statement of the whole error of the retrievals); the OMPS-LP data merged in are the University of Bremen retrieval, not the Saskatchewan one of 1E; by their operating dates the instruments feeding 2018 to 2020 would be OSIRIS, OMPS-LP and SAGE III/ISS.
- Missing: the 65 N band has no value in each December (NaN in the file).
- How I read it: no netCDF or HDF5 library is installed here, so `h5mini.py` is a small reader I wrote for this file's layout (arrays stored whole and uncompressed). It finds arrays by their `long_name` text; it does not read the variable names. The latitude, height, year and month arrays came out as expected, which is the check that the reader is reading rightly.
- Tidy files (script `crest_tidy.py`): `tidy/crest_v2_saod750_by_month_lat_2017_2021.csv` (every band north of 20 N, 2017 to 2021, both optical depths with uncertainties), `tidy/crest_v2_ext750_by_month_lat_alt_2017_2021.csv` (extinction by height, bands 35 to 65 N), `tidy/crest_v2_global_saod750_2017_2021.csv`.

### B. Observatoire de Haute-Provence lidar, nightly profiles (FETCHED; gaps)

- What: aerosol profiles from the Rayleigh lidar at OHP, France, in the NDACC archive. File header: station 43.92 N, 5.70 E, 679 m; instrument "LIDAR RAYLEIGH"; LATMOS, Paris.
- Fetched: `https://www-air.larc.nasa.gov/pub/NDACC/PUBLIC/stations/haute.provence/ames/lidar/ohaeYYMM.ksl`, one file a month.
- Account: none needed (plain HTTPS listing). The old NOAA area (`ftp.cpc.ncep.noaa.gov/ndacc/station/`, by ftp and by https) still answers without a login but holds only a short text file dated June 2022; I did not open that file. The data now sit at the NASA address above.
- Saved: `src11/ndacc_ohp/`, 58 files, January 2017 to December 2021, 8.4 MB. The listing (`src11/ndacc_idx_haute.provence_ames_lidar_.html`) has no file for April 2020 and none for December 2020.
- Terms: NDACC data use agreement (`src11/ndacc_use_agreement.html`): acknowledge the station's principal investigator and NDACC with a set sentence, and contact the investigator when a publication is planned.
- Quantity: per night one profile; per level: pressure, temperature, lidar ratio, aerosol backscatter coefficient (sr-1 km-1), molecular backscatter, aerosol extinction (km-1), molecular extinction, scattering ratio.
- Wavelength: 355 nm in every profile header.
- Heights: 8.12 to 30.62 km in 0.15 km steps. Many low levels hold the missing code.
- Time step: nightly when measured; 88 profiles in 2018, 120 in 2019, 124 in 2020.
- Uncertainty: none in the files (no error column).
- Things found in the files:
  - The header says 40 header lines; there are 41. (`ndacc_tidy.py` finds the end of the header from its structure.)
  - The lidar-ratio column reads 50 in every profile, but the extinction column is 50 times the backscatter column only in January to July 2017; from August 2017 to December 2021 it is 60 times (checked on all 63,741 levels that hold both). So the extinction column changes basis by a fifth in August 2017. The backscatter column does not.
  - September to December 2018 and November to December 2019: profiles are present but every aerosol value is the missing code (46 profiles in 2018 to 2020).
  - 26 profiles of 2018 to 2020 have some but not all levels between 17 and 30 km.
- Tidy files (scripts `ndacc_tidy.py`, `monthly.py`): `tidy/ohp_lidar_per_night.csv`, one row a profile, with my sums of the extinction column times 0.15 km over 12 to 30, 15 to 30 and 17 to 30 km, the number of levels used and missing in each, the backscatter sums over the same ranges, the largest scattering ratio and its height, and the extinction-to-backscatter ratio found; `tidy/ohp_monthly_ext_12_30km.csv`, `..._15_30km.csv`, `..._17_30km.csv`, plain monthly means of those sums.

### C. Zugspitze (Schneefernerhaus) lidar, the Garmisch series since 2016 (FETCHED; few profiles a month)

- What: the long Garmisch-Partenkirchen stratospheric lidar series, measured since March 2016 at the Schneefernerhaus on the Zugspitze. Paper: Trickl and others 2024, Atmospheric Chemistry and Physics 24, 1997.
- Fetched: `https://www-air.larc.nasa.gov/pub/NDACC/PUBLIC/stations/zugspitze/ames/lidar/zuaeYYMM.vol`.
- Account: none needed. (The same data have DOIs at ESA's validation data centre, 10.60897/garmisch_v01_lidar and 10.60897/zugspitze_v01_lidar; the Garmisch page, saved as `src11/evdc_garmisch_landing.html`, states CC BY 4.0 plus the NDACC agreement, and the only way on from it is a login link, which I did not try. Both DOIs are on the paper's assets page, saved as `src11/papers/assets/acp-24-1997-2024-assets.html`; I opened only the Garmisch one.)
- Saved: `src11/ndacc_zug/`, 43 files, March 2016 to June 2021, 5.9 MB. The archive goes on to October 2026 (listing `src11/ndacc_idx_zugspitze_ames_lidar_.html`). The older `garmisch` folder's aerosol files stop in 2015.
- Quantity: "532 nm particle backscatter coefficient (1/m/sr)", scattering ratio, extinction-to-backscatter ratio, "Error (1/m/sr)"; each profile's header carries the tropopause height and the radiosonde used. Comment lines of the 2019 files: "Munich radiosonde + NCEP data; Klett inversion", "Quality normal".
- Station as in the headers: 47.4 N, 11.0 E, 2675 m.
- Heights: from about 3.7 km (higher in some profiles) to between 27 and 43 km, steps of about 22 m.
- Time step: single profiles, 1 to 8 a month: 24 in 2018, 18 in 2019, 33 in 2020. No profile in August 2018, March to May 2019, October 2019, February and March 2020.
- Uncertainty: an error value at every level. The paper's page, as returned to me by the page-reading tool (not checked by me against the page itself), has the sentence "The uncertainty in the integrated backscatter coefficients due to that of the tropopause normally does not exceed 10 %"; the same tool reported that the paper's Figure 3 (a: 1976 to 2023; b: 2005 to 2023) shows the integrated backscatter from 1 km above the tropopause upward, converted to 694.3 nm, and that there is no table of values. So for the paper's own integrated series there is only a chart; I read nothing off it.
- Tidy files: `tidy/zugspitze_lidar_per_profile.csv`: for each profile my sum of the backscatter column from the header's tropopause + 1 km to the profile top, and over 15 to 30 km, each with the plain sum of the error column over the same levels (that is a straight sum of the level errors, not a worked-out uncertainty); `tidy/zugspitze_monthly_bsc_trop1km_top.csv`, `tidy/zugspitze_monthly_bsc_15_30km.csv`.

### D. Capel Dewi (Wales) Raman lidar, June 2019 to May 2020 (FETCHED; a table by night)

- What: data set "Raikoke Lidar data" deposited with Vaughan and others 2021 (Atmospheric Chemistry and Physics 21, 5597).
- Fetched: `https://data.mendeley.com/datasets/6j67sfwkjx/1` (DOI 10.17632/6j67sfwkjx.1) through its public file list.
- Account: none needed.
- Saved: `src11/vaughan_capel_dewi/`: `notes.txt`, `Summary_data_for_paper.txt` (3,284 bytes) and 33 nightly `*_ratio_profiles.dat` files; 1.1 MB. Not fetched: the raw photon-count files and PostScript plots (about 65 MB more).
- Licence: CC BY 4.0 (record metadata, `src11/vaughan_mendeley_meta.json`).
- Quantity: per night, tropopause height, base and top of the stratospheric layer, lidar ratio used, optical depth above 12 km from the elastic channel ("AOD above 12 km"), optical depth from the Raman channel with its error, peak backscatter ratio and its height. `notes.txt`: when the layer base is above 12 km the optical depth is reckoned above the base instead.
- Wavelength: 355 nm elastic, 387 nm nitrogen Raman (`notes.txt`).
- Station position: not stated in the files I saved.
- Time: 34 nights between 27 June 2019 and 30 May 2020 in the summary table (37 lines, as three nights list two layers). The 33 ratio-profile files are not quite the same set of nights: there is one for 5 July 2019, which the table lacks, and none for 20 and 30 May 2020, which the table has.
- Uncertainty: an error for the Raman optical depth on every line; none for the elastic one in the table. The ratio-profile files carry counting errors by height.

### E. OMPS limb profiler, University of Saskatchewan retrieval (ONE MONTH FETCHED as a sample; the rest is too large for the limit)

- What: "OMPS-NPP L2 LP USask Aerosol Extinction Vertical Profile swath daily V1.1": every profile along the orbit, one file a month.
- Fetched: `https://zenodo.org/api/records/4029555` (listing, saved as `src11/zenrec_4029555.json`) and the August 2019 file.
- Account: none needed. Licence CC BY 4.0.
- Saved: `src11/omps_usask/AEROSOL-L2-LP-OMPS_LP_SUOMI_NPP-SASK_2D_V1_1_0-201908-fv0001.nc`, 94,075,264 bytes (it took 95 s).
- Not fetched: the other months. Version 1.1 has 97 monthly files, February 2012 to March 2020; the 33 files from July 2017 to March 2020 come to 2.94 GB. It stops in March 2020. Version 1.2 is a single 7.9 GB zip (Zenodo record 7293121) and a 2026 release a single 39.6 GB zip (record 20765257); neither fetched, and I did not learn what months they hold.
- Quantity (from the file's attributes): extinction "at 750nm", km-1, with "standard uncertainty"; each profile has time, latitude, longitude and a tropopause altitude "taken from MERRA".
- Heights: 6.5 to 39.5 km in 1 km steps. The record's description says the retrieval runs from about the tropopause to 30 km.
- Coverage in the August 2019 file: 67,566 profiles, latitudes 73 S to 81 N, 1 to 31 August.
- The arrays are stored whole and uncompressed, so `h5mini.py` reads them. For the same reason a byte-range request could fetch just the extinction, position and time arrays (about 20 MB a month instead of 90); I did not try that.
- Tidy file (script `omps_month.py`): `tidy/omps_usask_v1_1_2019-08_daily_bands.csv`, by day, for bands 35-45, 45-55, 40-55 and 55-65 N, all longitudes and a box 10 W to 30 E: number of profiles, mean and spread of the extinction summed over the levels above the file's tropopause that hold a number. This is a sample of what the product gives, one month only.

### F. Mauna Loa "apparent transmission", monthly (FETCHED; outside the latitude band; not an optical depth)

- Fetched: `https://gml.noaa.gov/webdata/grad/mloapt/mauna_loa_transmission.dat`. No account.
- Saved: `src11/mlo_transmission.dat`, 27,086 bytes, 821 lines, January 1958 to October 2026.
- The file's own heading: "MLO Apparent Transmission Values (Morning, monmthly means)" [sic]. One number a month. No wavelength (a broadband sunlight measure), no height range, no uncertainty, no licence line in the file.
- Station at about 19.5 N: outside 35 to 60 N.

### G. Mauna Loa lidar (NOAA), profiles (FETCHED, not reduced; outside the band)

- Fetched: `https://www-air.larc.nasa.gov/pub/NDACC/PUBLIC/stations/mauna.loa.hi/ames/lidar/mlaeYYMM.5bl`. No account. NDACC terms as in B.
- Saved: `src11/ndacc_mlo/`, 52 files, January 2017 to December 2021, 0.6 MB. No file for February 2018, November and December 2018, or July to November 2021.
- Quantity: "Backscatter Ratio" with "Backscatter Ratio Error" and air density, at 532.2 nm ("Mauna Loa YAG Lidar (532.2 nm)"), about 15.4 to 40.3 km in 0.3 km steps, a few profiles a month. Header position 19.54 N, 204.42 E, 3397 m.

### H. CMIP7 forcing data set (DOCUMENT FETCHED; data file too large)

- What: "CMIP7 historical stratospheric aerosol optical properties ... version 2.2.1", Zenodo record 15556388, CC BY 4.0, no account.
- Saved: `src11/cmip7/CMIP7_StratAer_StratVolcEmis_v2-2-1_preliminarydoc.pdf` (1.2 MB) and the listing `src11/zenrec_15556388.json`.
- Not fetched: the extinction file `ext_input4MIPs_aerosolProperties_CMIP_UOEXETER-CMIP-2-2-1_gnz_175001-202312.nc`, 2.72 GB.
- From the document: zonal means, monthly, January 1750 to December 2023, latitude -87.5 to 87.5 in 5-degree steps, height 5 to 39.5 km in 0.5 km steps, extinction at 39 wavelengths (0.525, 0.55 and 1.02 micrometres among them). "For the satellite era (1979-present), we use GloSSAC (Kovilakam et al., 2020)". So for 2018 to 2020 this is the GloSSAC record re-gridded, and it is the one open door to it that I found.

### I. Found, behind a login or a form: stopped

- GloSSAC (NASA Langley): `https://asdc.larc.nasa.gov/data/GloSSAC/` redirects to NASA's Earthdata catalogue, whose downloads need an Earthdata login. Stopped there. The SAGE III/ISS and OMPS-LP products named in Kloss and others 2021 ("eosweb.larc.nasa.gov", "daac.gsfc.nasa.gov") are, by that paper's data statement, on the same Earthdata system; I did not probe them. The address for GloSSAC given in Chouza and others 2020 (`https://opendap.larc.nasa.gov/opendap/GloSSAC/contents.html`) now redirects to an Earthdata page too (one request, `src11/opendap_glossac_probe.html`); stopped.
- OSIRIS (University of Saskatchewan): the page `https://research-groups.usask.ca/osiris/data-products.php` (saved as `src11/usask_probe.html`) gives a shared user name and password for an sftp server and says the European Space Agency asks users to fill in a registration form. That is an account and a form: not used.
- ESA validation data centre copy of the Garmisch and Zugspitze lidar data: login link. Not tried (the same files are in C).
- EARLINET database (Garmisch backscatter 2000 to January 2016, by Trickl and others' data statement): login page. Not tried.

### J. Found and open, not fetched (size or relevance)

- NDACC files in the HDF4 format for the two NASA/JPL aerosol lidars: Mauna Loa (2,335 files, 2004 to 2022; 148 in 2018, 171 in 2019, 149 in 2020) and Table Mountain, California (about 34.4 N, from memory, not from a file; 1,061 files, starting 29 July 2020). Listings saved (`src11/ndacc_idx_mauna.loa.hi_hdf_lidar_.html`, `src11/ndacc_idx_table.mountain.ca_hdf_lidar_.html`). Not fetched: nothing here reads HDF4.
- Ny-Ålesund aerosol lidar files (`nyae`, 79 N, winter months of 2017 to 2021): fetched (137 MB), then deleted as far outside the band and too heavy for the limit; listing kept (`src11/ndacc_idx_ny.alesund_ames_lidar_.html`).
- Zenodo 20718099: EARLINET profiles of the 2017 to 2018 smoke (August 2017 to January 2018), one 150 MB zip, CC BY 4.0. Not fetched.
- Zenodo 24318382: smoke over Haifa 2017/2018 (about 33 N), 44 MB zip. Not fetched.
- Zenodo 3937477: balloon particle counter flights of 2019 and 2020 used by Kloss and others 2021 (22 small text files, some with extinction at 675 nm), CC BY 4.0. Not fetched: single flights, not a monthly record.
- PANGAEA 935539: lidar profiles from the ship Polarstern in the High Arctic, 2019 to 2020 (named on the assets page of Ohneiser and others 2021). Not opened: far north of the band.
- Zenodo 18925165 (SAGE III/ISS matched with OMPS-LP and OSIRIS, 607 MB), 14961868 (a re-mapped GloSSAC made for Hunga model runs, 1.2 GB), 18461205 (optical depth from lunar eclipses 1750 to 2022, not monthly): listings saved as `src11/zenrec_*.json`, files not fetched.

---


## 2. The numbers for 2018 to 2020

(Left out of the public copy: the tables of values. The satellite record's are in the tidy files published beside this; the lidars' are not published.)

## 3. Looked for and not found; found and not fetched

Not found as a file or a table:
- A monthly table of stratospheric optical depth in any of the papers opened. Kloss and others 2021: the page-reading tool reported one table, of model settings, and the optical depths only in figures (it named Figures 4, 5 and 8); its data statement points to NASA Earthdata, to "on request" for the model data and to the balloon data in 1J. Trickl and others 2024: Figure 3 only (see 1C). Not checked by me against the pages themselves.
- Thessaloniki lidar: no lidar folder in the NDACC public area (only a UV-visible spectrometer). The open-access paper on the 2019 layer over Thessaloniki (Remote Sensing 15, 5394, 2023) is saved as `src11/papers/remotesensing-15-05394_thessaloniki_2019.pdf` (11.8 MB, from Zenodo record 10992615, no licence stated in the record): its Tables 1 and 2 describe instruments and parameters; the optical depths are in charts (Figure 2, OMPS-LP at 997 nm; Figure 8, the lidar's layer; Figure 11, histograms). Nothing read off them.
- Hohenpeissenberg: the NDACC folder has ozone and temperature lidar files only, no aerosol files.
- Aberystwyth / Capel Dewi: no lidar folder in NDACC (the data are in 1D instead).
- Garmisch: aerosol files stop in 2015 (continued as Zugspitze, 1C).
- Boulder: NDACC aerosol lidar files stop in 2009. Lauder: 2008. Tsukuba: the NDACC lidar files are ozone only and stop in 2010. NOAA's own public data area (`gml.noaa.gov/aftp/data/`) shows no lidar folder in the four listings I took (the top level, `aer/`, `ozwv/`, `radiation/`).
- Tbilisi twilight (Mateshvili): only conference abstracts turned up in search (EGU2020-7548, EGU21-5223, EGU23-13861); no data file and no table. Search snippets only; I did not open them.
- Tomsk: search gave Zuev and others 2019 (Atmospheric Chemistry and Physics 19, 3341), which the snippet says covers 2000 to 2017, and a mention in Vaughan's paper of Grebennikov and others 2020 on four Russian stations in the second half of 2019. Neither opened; no data set found.
- Leipzig: nothing for 2018 to 2020 turned up on Zenodo (a 2025 Leipzig data set, record 21628215, is from February to June 2025).
- A full sweep of all NDACC stations for aerosol lidar files of 2018 to 2020 was cut short by the refusals described at the top. Listed before that: the eleven stations named in 1 and 3, Zugspitze, and Andøya (no aerosol files), Cabauw (none), Dome C and Dumont d'Urville (Antarctic). Not listed: the other stations, among them Bern, Payerne, Sodankylä, Kiruna, Toronto, Rikubetsu, Hefei, Seoul.

What the journal's "assets" pages list as data for the other papers (pages saved in `src11/papers/assets/`; I read the lists, not the papers):
- Khaykin and others 2017 (the OHP series to 2015): NASA pages for CALIPSO and SAGE II, the Saskatchewan OSIRIS site, a NASA page for MLS. No deposited station series; the station's files are those of 1B.
- Baars and others 2019 (the 2017 smoke over Europe): only a weather data base. The profiles were deposited later (Zenodo 20718099, 1J).
- Chouza and others 2020 (Mauna Loa): NASA OPeNDAP addresses for CALIOP, GloSSAC and SAGE III/ISS (see 1I).
- Gorkavyi and others 2021: NASA's own OMPS products by DOI (10.5067/A9O02ZH0J94R, 10.5067/CX2B9NW6FI27), which are on the Earthdata system; not opened.
- Ansmann and others 2021 and Ohneiser and others 2021 (Leipzig group): the PollyNet lidar site (`polly.tropos.de`, not opened), NASA Earthdata for CALIOP, and the PANGAEA record in 1J.
- Kloss and others 2021: the balloon data in 1J. Vaughan and others 2021: the set in 1D. Trickl and others 2024: the two DOIs in 1C.
- Knepp and others 2022, and the second Raikoke paper of the de Leeuw group (Osborne and others 2022): the page addresses I guessed gave "not found"; not pursued. de Leeuw and others' Zenodo record 4729991 was listed only (74 kB; about sulfur dioxide, by its title). Cameron and others 2021: not looked for.

Not looked at for want of time: a search of PANGAEA; the papers' supplements; the papers themselves beyond the pages named above.

Found and not fetched, with the reason: see 1E (size), 1H (size), 1I (login or form), 1J (size, format or relevance).

---

## 4. Which are firmest for 40 to 55 N, month by month

1. **CREST v2.0, the band centred 45 N (and its neighbours 35 and 55 N).** The only record here with a value for every month of 2018 to 2020, with an uncertainty stored beside each value, one file, an open licence. Weak points: it is a mean round the whole latitude circle, not Europe; 750 nm; the lower limit is the tropopause, which moves with the season, so the series carries whatever that brings; it is a merger of instruments that sample differently; the stored uncertainty is very small (by the paper's page it is the standard error of the monthly mean plus a term for the adjustment between instruments, not the whole error); my reader for the file is home-made (checked only by the coordinate arrays coming out right).
2. **OHP lidar, 43.9 N.** A real station in the band, nightly, 4 to 18 nights in most months, and the profiles let any height range be chosen. Weak points: no aerosol values for September to December 2018 and November and December 2019, and no file at all for April and December 2020; no error column; 355 nm; the extinction column is the backscatter times a fixed number that changed from 50 to 60 in August 2017 while the lidar-ratio column says 50; the profile stops at 30.6 km; the column sums are mine; one site at the southern edge of the band.
3. **Zugspitze lidar, 47.4 N, with Capel Dewi, 52 N, beside it.** Zugspitze has an error at every level and the tropopause in each header, at 532 nm, but only 1 to 8 profiles a month and whole months missing (August 2018, March to May 2019, October 2019, February and March 2020). Capel Dewi gives the authors' own optical depth by night with an error for the Raman value, but only for 34 nights from 27 June 2019 to 30 May 2020, so it has no "before".

The OMPS-LP profiles (1E) would be the finest-grained record (daily, by longitude, so a box over Europe is possible, with a stated uncertainty per level), but only one month is here, version 1.1 ends in March 2020, and the rest exceeds the download limit set for this search.
