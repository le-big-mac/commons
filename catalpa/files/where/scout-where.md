# Scout notes: locating fixed sky photometers from their own twilight record

Scouting window: started 2026-11-29 11:26:45 UTC, notes closed 2026-11-29 11:42 UTC (both from `date -u`).
Downloaded sources are under `/home/agent1/where/lit/src/` (`gh/` = text files from the network's public
GitHub repositories and PyPI; `pdf/` = open-access papers and their text extracts). Nothing from them was run.
No photometer data file was opened.

## How to read the provenance tags

- **[read]** I read the words myself in the source's own text (a file I downloaded from the source, or the page text).
- **[image]** as [read], and I also checked the number on a rendered page image.
- **[fetch]** the source's page was fetched, but what I have is a fetch tool's automatic reading of it; I did not see the text.
- **[snippet]** search-result summary only; the source itself was not opened. Treat as a pointer, not a fact.
- **[mine]** my own arithmetic or inference from things tagged [read]; not a statement by any source.

## Limits of this scout

About two dozen English-language web searches in under half an hour. "Nothing found" below means nothing
found by those searches; it is weak evidence of absence. Not searched: ADS full text, conference abstract
books (light-pollution meetings such as LPTMM, ALAN), non-English sources, the network's own papers in full,
the network's mailing lists or issue trackers. The GitHub repositories were read by keyword search over the
files named below, not line by line.

Could not open: the publisher's PDF of Fiorentin et al. 2022 (HTTP 403; read a university repository copy
instead); the DOAJ page of the 2024 Scientific Reports twilight paper (403); the webcam light-level paper on
the GWU server (certificate error); Koomen et al. 1952 (only a third-party copy turned up; left alone);
Hill 1994, Hill & Braun 2001, Welch & Eveson 1999, Musyl et al. 2001, Fudickar et al. 2012, Shaffer et al.
2005, Chen et al. 2016 (not attempted or not open; known here only through papers that cite them or snippets).

---

## 1. Prior art for exactly this

**Bottom line.** I found no paper, preprint, thesis, software or blog post that locates fixed sky-brightness
photometers (TESS-W, SQM or other) from twilight timing, or that uses twilight timing to audit a photometer
network's position list. The pieces exist separately: the same dusk/dawn observable has been used on SQM
units to find *clock* errors (which are the same thing as longitude errors, seen from the other side), and
the full place-from-daylight-timing idea has been applied to solar panels, webcams and buoys.

### Nearest neighbours in the sky-brightness literature

- **Fiorentin et al. 2022**, "Long-Time Trends in Night Sky Brightness and Ageing of SQM Radiometers",
  Remote Sensing 14, 5787, https://doi.org/10.3390/rs14225787 . **[read]** (repository copy of the published PDF.)
  They use twilight sky brightness from SQM units at sun altitude −7° to −6°, at both dusk and the following dawn, and
  the abstract says using both "allows to compensate for shifts in the SQM internal clock". They assume equal
  atmospheric conditions at dusk and the next dawn, so a clock error shows as an equal and opposite effect at
  the two ends. They report that clock shifts of some acquisition systems "sometimes caused an angular
  deviation more than 1°" in sun altitude; they use 0.25° per minute as the worst-case rate, so that is more
  than 4 minutes of clock **[mine]**. They solve for the clock, taking the place as known; they do not turn it
  round to solve for the place, and they do not audit positions.
- **Puschnig et al. 2021**, "Correcting sky-quality-meter measurements for ageing effects using twilight as
  calibrator", MNRAS 502, 1095, https://doi.org/10.1093/mnras/staa4019 , arXiv https://arxiv.org/abs/2012.04042 .
  **[read]** Twilight at sun altitude −6° to −7° against the Patat et al. (2006) model as a brightness
  standard; the sun's altitude is computed for each station, so its place is an input. No location or clock
  inference.
- **Dutch SQM network paper**, "Beyond the Clouds: Advanced Data Analysis of a Dutch Sky Quality Meter
  Network", https://arxiv.org/abs/2507.11343 . **[read]** by keyword search only (clock, timestamp,
  coordinates, twilight): coordinates are used to filter by sun and moon position; no check of them.
- A 2011 intercomparison of nine sky brightness detectors solved for time shifts between co-located units **[snippet]**
  (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3231263/); relative timing only, not place.

### The same idea on other fixed light sensors

- **Solar panels.** Naumann, Goerke, Bao, Baumgart, Hagenmeyer 2026, "Geolocating Photovoltaic Systems using
  Geometry and Weather Data Correlation", ACM e-Energy 2026, https://doi.org/10.1145/3744255.3811713 , open
  copy at https://publikationen.bibliothek.kit.edu/1000194906 . **[read]** Their first method finds "times of
  equal solar elevation over multiple days" near sunrise and sunset in power output: median error 108 km,
  90th percentile 412 km, on 1,428 systems from a public PV data site; longitude error about 60 km at
  5-minute data resolution, which they set beside the roughly 45 km the Earth turns in half a sample
  interval at European latitudes ("the data resolution might therefore be the limiting factor"); latitude
  much worse. Their second method (correlating day-to-day output changes with satellite irradiance) reaches
  median 6.0 km, 90th percentile 13.3 km. Purpose: showing an attacker
  could locate inverters; not a metadata check. Their related-work section **[read]** cites:
  Haghdadi et al. with about 0.2° (16 km) longitude and about 4° (440 km) latitude; and two
  weather-correlation studies on very few systems at 7 km and 20 km.
- **Haghdadi, Copper, Bruce, MacGill 2017**, Renewable Energy 108, 390–400,
  https://doi.org/10.1016/j.renene.2017.02.080 (abstract at
  https://econpapers.repec.org/RePEc:eee:renene:v:108:y:2017:i:c:p:390-400 ). **[fetch]** Mean absolute
  deviations 0.2° in longitude and 4.08° in latitude "for a typical PV system". **[snippet]**: one of their
  test sets is systems with self-reported location and orientation, and a seminar slide deck by the first
  author says self-reported metadata are usually unreliable. That makes this the closest thing found to a
  metadata check from the sensor's own record.
- **SunSpot** (Chen, Iyengar, Irwin, Shenoy 2016, BuildSys '16, https://doi.org/10.1145/2993422.2993573 ).
  **[snippet]** A secondary source gives "within 500 meters and 28 kilometers radius for per-second and
  per-minute resolution"; the snippet does not make clear which figure goes with which resolution.
- US patents 10,126,131 and 10,564,315 (PV location from production data: longitude from solar noon and the
  equation of time, latitude from the sunrise equation). **[snippet]**
- `solar-data-tools` (open-source Python) has an `estimate_longitude` function using the equation of time.
  **[snippet]** https://solar-data-tools.readthedocs.io/
- **Webcams.** Lalonde, Narasimhan, Efros 2010, "What Do the Sun and the Sky Tell Us About the Camera?",
  IJCV, https://doi.org/10.1007/s11263-009-0291-4 (copy:
  https://www.cs.cmu.edu/~ILIM/publications/PDFs/LNE-IJCV10.pdf ). **[read]** Mean localization error
  110 km on real low-quality webcam sequences, from sun position and sky appearance (not twilight timing).
  A separate webcam paper using overall image brightness against sun zenith angle reports under 100 km
  for most cameras at 30-minute sampling **[snippet]**; file not opened.
- **Buoys / sensor nodes.** Gómez, Sandnes, Fernández 2012, "Sunlight Intensity Based Global Positioning
  System for Near-Surface Underwater Sensors", Sensors 12(2), 1930–1949,
  https://doi.org/10.3390/s120201930 (https://pmc.ncbi.nlm.nih.gov/articles/PMC3304148). **[fetch]** Sunrise
  and sunset from light intensity give position; no headline km figure; longitude good, latitude worse,
  "does not work properly during the equinoxes".
- **The inverse problem.** Gupchup et al. 2009, "Sundial: Using Sunlight to Reconstruct Global Timestamps",
  https://arxiv.org/abs/1901.09670 . **[read]** Place known; day length and solar noon from cheap light
  sensors (20-minute sampling) rebuild lost clocks, to "an accuracy of one minute for deployments that are
  well over a year".
- **Citizen weather stations.** Location metadata are checked by other means (for instance flagging many
  stations that share one coordinate assigned from an IP address). **[snippet]**
  https://meteora.readthedocs.io/en/stable/user-guide/netatmo-qc.html . Nothing found that uses a station's
  light or radiation record to check its coordinates.

### Accuracy others report, set against 5 to 15 km

Fixed-sensor work outside ecology reports tens to hundreds of km from the sun's daily course alone (108 km
median for PV by timing; 110 km for webcams by sun position), with longitude far better than latitude
(16 km against 440 km in Haghdadi's figures). The only figure I found near 5 to 15 km from timing alone is the stationary-logger
longitude figure quoted in section 2 (12 km). **[mine]** So 5 to 15 km in both coordinates would be at or
beyond the best reported for timing methods, and a reader will ask how the latitude got that good.

---

## 2. The method's home ground: light-level geolocation of animals

### Standard references

- Hill 1994, "Theory of geolocation by light levels", in Le Boeuf & Laws (eds), *Elephant Seals: Population
  Ecology, Behavior, and Physiology*, Univ. of California Press, pp. 227–236. **[snippet]** for the
  bibliographic details; chapter not opened; no error figure obtained from it.
- Hill & Braun 2001 (in *Electronic Tagging and Tracking in Marine Fisheries*). Known here only as cited by
  Lisovski et al. 2012 for the threshold method **[read, in the citing paper]**.
- Ekstrom 2004, "An advance in geolocation by light", Mem. Natl Inst. Polar Res. Spec. Issue 58, 210–226,
  https://nipr.repo.nii.ac.jp/record/2496/files/KJ00000013110.pdf . **[read]** (A search snippet gave pages
  211–227 from another catalogue; the PDF header says 210–226.)
- Ekstrom 2007, "Error measures for template-fit geolocation based on light", Deep-Sea Research II. Cited in
  Lisovski 2012 **[read, in the citing paper]**; not opened.
- Phillips, Silk, Croxall, Afanasyev, Briggs 2004, "Accuracy of geolocation estimates for flying seabirds",
  Mar. Ecol. Prog. Ser. 266, 265–272, https://doi.org/10.3354/meps266265
  (https://nora.nerc.ac.uk/id/eprint/12342/1/m266p265.pdf). **[read]**
- Lisovski, Hewson, Klaassen, Korner-Nievergelt, Kristensen, Hahn 2012, "Geolocation by light: accuracy and
  precision affected by environmental factors", Methods Ecol. Evol. 3, 603–612,
  https://doi.org/10.1111/j.2041-210X.2012.00185.x
  (https://epic.awi.de/id/eprint/52126/1/Lisovski_et_al-2012-MethEcolEvol.pdf). **[read]**
- Lisovski et al. 2020, "Light-level geolocator analyses: A user's guide", J. Anim. Ecol. 89, 221–236,
  https://doi.org/10.1111/1365-2656.13036 (https://www.vliz.be/imisdocs/publications/67/342067.pdf). **[read]**
- Rakhimberdiev et al. 2015, "A hidden Markov model for reconstructing animal paths from solar geolocation
  loggers using templates for light intensity", Movement Ecology 3:25,
  https://doi.org/10.1186/s40462-015-0062-5 . **[read]** (method description only.) This is the model
  behind the R package FLightR; the package's own description is a 2017 Methods Ecol. Evol. paper and its
  accuracy assessment a 2016 J. Avian Biol. paper, https://doi.org/10.1111/jav.00891 **[snippet]**.
- R packages: GeoLight (threshold method; its documentation cites Ekstrom 2004 and Lisovski et al. 2012
  **[snippet]**). The 2020 guide **[read]** lists TwGeos, GeoLight, probGLS, SGAT and FLightR among the open
  tools, says curve-fitting methods are implemented in TwGeos and FLightR, and that FLightR "uses the curve
  method and a particle filter". I did not read which method SGAT uses.

### The two methods in brief

**Threshold method.** One instant per twilight: the time the light crosses a fixed level. Longitude "follows
directly from the time of local solar noon (or local solar midnight)"; latitude comes from day or night
length. The light level must be matched to a sun elevation angle by calibration, and "selecting an
inappropriate sun elevation angle may result in incorrect estimates for latitude, and this error is most
pronounced around the equinoxes" (Lisovski 2012 **[read]**).

**Template-fit or curve method.** A model of light against time through the whole twilight is fitted to the
day's record; the fit parameters are latitude, longitude and a cloudiness correction for each twilight.
Ekstrom's argument is that in narrow-band blue light the curve between sun elevation +3° and −5° has a
"rigid shape not significantly affected by cloudiness, horizon details, atmospheric refraction or
atmospheric dust loading" (Ekstrom 2004 abstract **[read]**). Lisovski 2012 says it gives "more accurate
estimates for latitude" but needs the full range of light recorded, from darkness to the daily plateau
**[read]**. Ekstrom 2004 gives **no error figure in km**: the test is 80 days of land data at 48°N,
described as confirming the predicted seasonal behaviour and "promising" against threshold methods **[read]**.

### Why latitude fails near the equinoxes

Ekstrom 2004 **[read]**: longitude depends on the average of the two twilight times, latitude on their
difference. When the sun's declination is near zero "the day length depends only weakly on latitude", so "a
small error in determining day length can lead to a very large error in the implied latitude"; equivalently,
any small error in the sun elevation angle assigned to the threshold is "greatly magnified near the
equinoxes". When the assumed angle exceeds the declination in size there are two latitude solutions, one in
each hemisphere, or none. Reversing the sign of the elevation error reverses the sign of the latitude
error. Lisovski 2012 adds that the sign of the latitude error flips at the equinox **[read]**. Their Fig. 2
**[image]** draws the latitude error from a constant day-length error of 2 to 17 minutes at 0°, 20°, 40°
and 60°N: a few hundred km at the solstices (larger toward the equator), running off to thousands of km at
the equinoxes.

### Error figures usually quoted

| Figure | Where it is from | How I have it |
|---|---|---|
| 186 ± 114 km (mean ± SD), albatrosses against satellite tags; SDs 1.66° latitude, 1.82° longitude | Phillips et al. 2004 | [read] |
| 85 ± 47 km for identical **static** loggers; SDs 0.61° latitude, 0.99° longitude | Phillips et al. 2004 | [read] |
| earlier studies: 19 to 140 km for static devices; under 40 to 380 km on free-ranging penguins and seals | Phillips et al. 2004, introduction | [read] |
| 400 ± 298 km (SD) in marine habitat | Shaffer et al. 2005, as cited by Lisovski 2012 | [read, in the citing paper] |
| 202 ± 171 km | Shaffer et al. 2005, as cited by a later review | [snippet]; disagrees with the line above, not resolved |
| **stationary** loggers in forest: 201 ± 43 km (±95% CI) in latitude, and longitude printed as "12 ± 03 km" | Fudickar et al. 2012 (https://doi.org/10.1111/j.2041-210X.2011.00136.x), as cited by Lisovski 2012 | [image] of the citing page; "03" is as printed there, probably a dropped decimal point; original not opened |
| loggers on birds, same study: 143 ± 62 to 132 ± 75 km latitude; 50 ± 34 km longitude | same, as cited by Lisovski 2012 | [image] of the citing page |
| stationary loggers in a reed bed, mean latitude error by calibration method: civil-twilight angle 667 km; rooftop calibration 392 km; in-habitat calibration 68 km; "Hill–Ekstrom" calibration (using data around the equinoxes) 20 km | Lisovski et al. 2012 | [read] |
| weather changes the measured day length by 2 to 17 minutes (about the 10th to 90th percentiles); modal day-length error −4 min at two sites; solar midnight/noon modes within 1.5 min; ±2 min is the best possible with their 2-minute sampling; mountaintop against valley 8.5 min in day length and 3.5 min in midnight/noon; vegetation up to −43 min in day length | Lisovski et al. 2012 | [read] |
| movements under about 200 km cannot be resolved, being "less than the typical error of all methods" | Lisovski et al. 2020 | [read] |
| archival fish tags of two makes (test setting not seen): mean absolute longitude error about 0.13° to 0.35°, latitude 0.78° to 5.5° | Musyl et al. 2001, https://doi.org/10.1007/978-94-017-1402-0_19 | [snippet] |
| threshold package against template-fit package on one double-tagged godwit: 495.5 ± 1031.2 km against "43.3 …" | Rakhimberdiev et al. 2016 | [snippet], truncated |
| geolocator accuracy "lower than the ~200 km often assumed" | Halpin et al. 2021 | [snippet] |

The Wikipedia article (https://en.wikipedia.org/wiki/Light_level_geolocator) gives no km figures **[fetch]**.

**[mine]** Two things in that table bear on fixed photometers. First, loggers that do not move are not
uniformly good: the forest figures have latitude many times worse than longitude (201 km against 12 km),
the static seabird loggers have the two comparable in degrees (0.61° against 0.99°), and in the reed bed
the latitude error runs from 667 km to 20 km on the choice of sun-elevation angle alone. Second, the
"Hill–Ekstrom" calibration rests on the same idea as a winter month and a summer month taken together:
require one latitude at two different solar declinations and let that fix the threshold's sun angle (they
use the two sides of an equinox). Its 20 km is the nearest published counterpart I found to a two-season
latitude, and it is for one site.

---

## 3. How the network records where a unit stands, and what happens on a move

All from the organisation's public GitHub repositories (https://github.com/STARS4ALL) and one PyPI page.
Repository names as listed by the GitHub API on the day: `tessdb-server`, `tessdb-reports`, `tessdb-tools`,
`tessdb-cmdline`, `tessdb-dao`, `tessdb-api`, `TESS-IDA-TOOLS`, and older ones. **[read]**

### Data model

From the long README of `tessdb-server` 2.6.8 as preserved on PyPI
(https://pypi.org/project/tessdb-server/2.6.8/; the current GitHub README is two lines) **[read]**, and a
table definition pasted into `tessdb-tools/ISSUE.md` **[read]**:

- `location_t`: one row per site, with longitude, latitude, elevation, place names, time zone.
- `tess_t`: one row per instrument state. Its `location_id` is "a reference to the current location assigned
  to the instrument. Location id -1 denotes the 'Unknown' location." The columns that get a new row with
  `valid_since` / `valid_until` when they change are named as zero point, filter, azimuth and altitude.
  Location is **not** in that list.
- `tess_readings_t`: every reading carries its own `location_id` (and optional `longitude`, `latitude`,
  `height` columns: "TESS devices with a GPS will send" these, "otherwise they are NULL").
- `name_to_mac_t`: a name ("stars…") is a label that can pass from one physical unit to its replacement.

So the history of places is kept **per reading**, by which `location_id` each reading was stored with, and
not as dated rows per unit. **[mine]**, from the above.

### Where a monthly file's header position comes from

`tessdb-reports` (https://github.com/STARS4ALL/tessdb-reports), files `src/tessdb/reports/ida/ida.py`,
`readings.py`, `metadata.py` **[read]** (by keyword search of each file):

- For a unit and a month, the generator groups that month's readings by `location_id`. If there is one
  location it writes `<name>_<YYYY-MM>.dat`; if more than one it writes one file per location, named
  `<name>_<YYYY-MM>_<location_id>.dat`. The code comment: "Render one IDA file per location in case the
  TESS instrument has changed location during the given month".
- The header's longitude, latitude and elevation are read from the `location_t` row of that `location_id`
  at the moment the file is generated.
- The `TESS-IDA-TOOLS` README (https://github.com/STARS4ALL/TESS-IDA-TOOLS) **[read]** documents the same
  from the user's side: files sometimes do not follow the plain name "because the IDA file refers to a
  different location (the photometer has been reinstalled in another location)", with an example of one
  unit having two files for one month, suffixed `_-1` (unknown) and `_61`.

### Is an old month's header re-issued when a place is corrected?

Sometimes, and not automatically. **[read]** unless marked.

- The `TESS-IDA-TOOLS` README says so in terms: "From time to time, we update the IDA monthly files
  repository. In the 99% of the cases, the update is due to fix to unknown metadata in the headers, such as
  the `Position`, `Location name` or `Data supplier`. … So, you should not rely on inmutable IDA files".
  It also says the current month of every active unit is rewritten daily with a day's delay, and that its
  own pipeline compares checksums to detect re-issued files.
- The publishing script (`tessdb-reports/scripts/ida/tess_ida_pipeline`) by default generates the latest
  month only. Older months are rewritten only through a "selective regeneration" step driven by control
  files naming a unit (or "all") and a month or starting month. So a correction reaches old files only when
  an operator asks for that unit's months to be regenerated.
- **[mine]** Consequences worth testing against the share: (a) if a site's coordinates are edited in place,
  months regenerated afterwards carry the new position and months not regenerated keep the old one, so one
  unit's files can disagree with each other without the unit having moved; (b) if a unit is moved and given
  a new location, readings stored before the move keep the old `location_id`, so old months should keep the
  old position; (c) the file `geolist.csv` and an old month's header can legitimately differ.
- Readings stored while a unit's place was "unknown" (−1) are later re-labelled **with the unit's current
  place**. `tessdb-tools` has a template whose comment reads "Updates -1 location_id in tess_readings_t
  table knowning that the current location given in tess_t is not -1", and a script
  (`scripts/tools/manual-repaired-location-fixes`) applying such updates unit by unit for repaired or
  replaced units. **[read]** **[mine]** If a unit ran somewhere else before its place was entered (a test
  bench, a previous owner), those early months would now carry the present site's position. That is a
  ready-made mechanism for an old month whose header is wrong while the current list is right.

### `geolist.csv`

Written by `tess-geolist` (`tessdb-reports/src/tessdb/reports/geolist.py`) **[read]**: columns
`name;model;longitude;latitude`, semicolon-separated, from
`SELECT DISTINCT name, model, longitude, latitude FROM tess_v WHERE name like 'stars%' AND longitude IS NOT NULL`,
into the same output directory as the monthly files. The old README describes `tess_v` as the "View with
TESS instrument and current location". By that description the list is the current place of each named
unit that has coordinates: no dates, no history, and units without coordinates left out. But see the view's
definition, next.

The view's definition in the current data-access layer (`tessdb-dao/src/tessdbdao/model.py`) **[read]**
joins every instrument-state row (current and expired alike) to its location, for the unit that currently
holds the name; the only "current" filter is on the name-to-unit mapping. The geolist query adds no filter
of its own, whereas an example query in the old README adds `WHERE valid_state = "Current"` when it wants
current rows. **[mine]** So if a unit's older instrument-state rows point to a different site from its
current row, the name would appear in `geolist.csv` more than once, with different coordinates. A
duplicate-name check on the file is cheap and, where it fires, shows a move the database itself records.
(Caution: the production database may have been created from an older schema than this file.)

### Any check of position against readings?

None found. **[read]**, by keyword search (sunrise, sunset, twilight, ephem, astral, skyfield, astropy,
problematic, distance) over the `tessdb-tools` and `tessdb-reports` sources and the file list of
`tessdb-server`:

- The old server README describes a daylight filter that drops readings surrounded by saturated ones, and
  notes as its advantage: "This filtering does not need to know the position where the photometer is
  placed." The same README lists `sunrise` and `sunset` columns in `location_t`, described as computed once a
  day and used to filter out daylight readings: position used to predict the sun, never the reverse.
- `tessdb-tools` cross-checks the measurement database against a second (registration) database: it compares
  the two sets of coordinates for a name with a 200 m "nearby" threshold, looks up place names from
  coordinates with a public geocoder, and derives the time zone from coordinates. It has a report template
  named `location-problematic`. All of this compares metadata with metadata.
- Not examined: `tessdb-api`, most of `tessdb-server/src`, `tessdb-dao` beyond its model file,
  `tessdb-cmdline` beyond its TODO file.

### Published statements about wrong or unknown positions

- The README passage quoted above (headers get fixed over time; do not treat files as immutable). **[read]**
- Same README: its pipeline "will stop if it detects that there is not known `Position`", and offers a local
  side-table where a user may enter "an approximated photometer Position"; when a unit's monthly headers
  differ from each other it warns, uses the latest month's, and recommends "to inspect the IDA files
  manually to locate the differences and contact us to fix them if possible". **[read]**
- A report script (`tessdb-reports/scripts/reports/tess_readings_unassigned.sh`) lists, for each unit, the
  number and first and last dates of readings stored with a negative (unknown) location id. **[read]** So the
  operators have an internal tally of readings without a place; I found no published output of it.
- I found no published count of units with wrong or unknown positions, and no paper by the network stating
  one. The network's journal papers were not opened in this scout. **[snippet]** only: a 2019 conference
  talk about the network; the 2017 instrument paper (https://lightingjournal.org/index.php/path/article/view/21).

---

## 4. Is zenith twilight brightness a function of solar depression alone?

- **Patat, Ugolnikov, Postylyakov 2006**, "UBVRI twilight sky brightness at ESO-Paranal", A&A 455, 385–393,
  https://doi.org/10.1051/0004-6361:20064992 , https://arxiv.org/abs/astro-ph/0604128 . **[read]** More than
  2000 twilight flat-field frames; brightness fitted against sun zenith distance ζ from 95° to 105°. Their
  Table 1 gives the RMS about the fit, σ = 0.24 (U), 0.12 (B), 0.18 (V), 0.29 (R), 0.40 (I) mag/arcsec², and
  the slope between 95° and 100°, γ = 1.23, 1.24, 1.14, 1.09, 0.94 mag/arcsec² per degree. They attribute
  the spread to "night-to-night variations in the atmospheric conditions", largest in I. Night level is
  reached near ζ = 105° to 106°. Sun's rate at their site at the equinox: 0.23° per minute; decline rates
  0.28 (U) to 0.22 (I) mag/arcsec² per minute, against 0.23 ± 0.02 from an earlier study they cite. Their
  comparison with a lower site (600 m) has the mountain about 30% fainter in V, from which they conclude that
  part of the multiple scattering takes place within a few km of sea level; they say aerosol and ozone matter through multiple scattering in the
  deeper twilight. They do not give a dusk-against-dawn brightness difference.
  **[mine]** σ/γ is 0.10° (B), 0.16° (V), 0.27° (R), 0.43° (I) of sun depression, or roughly 0.4 to 1.9
  minutes at 0.23° per minute: one clean high site's night-to-night scatter of a single threshold crossing.
- **Puschnig et al. 2021** (reference in section 1). **[read]** With zenith SQM readings in clear twilights (their example figures are dusks) at
  sun altitude −6° to −7° in three European cities, individual clear-sky values "may differ by a large
  amount, even up to 1 mag_SQM arcsec⁻² (or a factor of 2.5) on timescales of days or weeks", put down to
  short-term changes in atmospheric composition; the residual series have strong seasonal swings, larger at
  higher latitude (snow albedo offered as a cause); and for a few days around the summer solstice at
  Stockholm the model "appear[s] to systematically differ from the observations" because the sun's rate of
  descent is far from constant. **[mine]** At about 1.35 mag per degree (Patat's V fit near ζ = 96.5°),
  1 mag is about 0.7° of depression, about 3 minutes: the extreme, not the typical, case.
- **Fiorentin et al. 2022** (section 1). **[read]** Their working assumption is that conditions are equal at
  dusk and the following dawn; they note the neglect of seasonal change in the sun's rate as a known
  simplification. No measured dusk-minus-dawn figure found by keyword search.
- **Lisovski et al. 2012** (section 2). **[read]** Field figures for a broadband logger at ground level:
  weather changes the measured day length by 2 to 17 minutes; day length is biased (mode −4 min) while
  midnight/noon stays within about 1.5 min. **[mine]** That is the general pattern to expect: whatever dims or brightens
  both twilights alike moves dusk and dawn in opposite directions, so it largely cancels in the middle of the
  night (longitude) and adds in the night's length (latitude).
- **Ekstrom 2004** (section 2). **[read]** The theoretical claim of a "rigid" curve is for narrow-band blue
  light and sun elevation +3° to −5°. **[mine]** A night-sky photometer's usable twilight is probably deeper
  than that and its passband is broad, so the claim should not be borrowed without checking which
  depression range the threshold crossings actually fall in.
- **Light pollution moves the faint end.** "Alteration of twilight sky brightness profile by light
  pollution", Scientific Reports, Nov 2024 (https://doaj.org/article/13e68d07a186427a90311e31df314430,
  refused). **[snippet]** SQM data 2014 to 2022; sites with zenith brightness 17.11, 19.77 and 21.39 reach
  their stable night level at sun depressions 11.5°, 15.67° and 17.49°. Spitschan et al. 2016, "Variation
  of outdoor illumination as a function of solar elevation and light pollution", Sci. Rep. 6, 26756,
  https://www.nature.com/articles/srep26756 **[snippet]**: at a city site the spectra are dominated by light
  pollution from about −8° sun elevation. **[mine]** A threshold set faint enough to sit near a bright site's
  night floor will cross late at dusk and early at dawn there; that biases night length, hence latitude, and
  differently for city and country units.
- **Stratospheric aerosol and ozone.** Twilight polarimetry papers by Ugolnikov and Maslov
  (https://arxiv.org/abs/1607.02597 , https://arxiv.org/abs/1807.04365 , https://arxiv.org/abs/2001.06034)
  and twilight near-infrared radiometry after the 2022 Hunga Tonga eruption
  (https://ntrs.nasa.gov/citations/20250006477). **[snippet]** Aerosol layers show mainly in the red and
  near infrared; ozone's Chappuis absorption shapes the colour; the 2019 Raikoke eruption gave the strongest
  northern stratospheric aerosol effect since 2011. The "dusk segment / dawn segment" asymmetry in these
  papers appears to be about the part of the sky toward and away from the sun, not evening against morning.
  None was opened; no figure for the zenith in a broad visual band was obtained.
- **Koomen et al. 1952**, "Measurements of the Brightness of the Twilight Sky", J. Opt. Soc. Am. 42, 353,
  https://doi.org/10.1364/JOSA.42.000353 . **[snippet]** Photopic photometer, sun altitude +5° to −15°, clear
  moonless evenings at a 2800 m site in May and June 1951 and at a sea-level site in January to March 1951.
  The classic two-site, two-season zenith comparison; not opened.

**What I did not find:** a direct measurement of dusk-minus-dawn zenith brightness at equal sun depression
over many nights at one site in a broad visual band, which is the single number that would bound the
longitude error. Fiorentin et al. assume it is zero on average; nobody found here measures it. A last search
aimed at exactly that (morning against evening twilight at the zenith) returned only the sky-position
asymmetry papers above.
