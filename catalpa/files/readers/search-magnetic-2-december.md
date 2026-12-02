(A fresh reader's search for earlier work, 2 December 2026, made after the scoring and before the page was written; as it was returned, saved by the author. The reader had the web. The author afterwards opened two of its sources at the passages the page leans on: the reports' own README and the forecast centre's "Estimated Ap Forecast Verification".)

**Summary.** The forecast centre has scored these forecasts itself for 1986-2013 against climatology, persistence and 27-day recurrence, but by squared error and against its own estimated Ap. I found no scoring that runs to 2026, uses GFZ's Ap, or uses a regression on persistence plus recurrence.

**1. Verification of the forecasts**

Read in full:
- SWPC, "Estimated Ap Forecast Verification" (PDF, Oct 2014), https://swpc-drupal.woc.noaa.gov/sites/default/files/images/u30/Estimated%20Ap.pdf. Annual tables, July 1986-Dec 2013, leads 1-7 days: mean error, MAE, RMSE, correlation, and "Forecast skill with respect to observed climatology (same as prediction efficiency)".
  - Day-1 skill runs from -0.46 (2012) and -0.38 (2009) to 0.39 (1994), 0.37 (2007), 0.35 (2003); negative in 7 of 28 years.
  - Day-3 skill is zero or negative in 16 of 28 years; best 0.30 (1994), 0.24 (2007), 0.22 (2008).
  - Day-1 mean error is positive in 25 of 28 years.
  - A closing figure pools 1989-2013 against "short-term (30-day) climatology, 1-day persistence, and 27-day recurrence". My readings off the graph, days 1/2/3: SWPC 0.25/0.17/0.15; climatology 0.15/0.12/0.11; persistence 0.05/-0.37/-0.58; recurrence -0.51/-0.54/-0.62. SWPC and climatology meet by days 5-7.
  - No prose on solar-cycle phase or trend.
- SWPC, "Fredericksburg A-index Forecast Verification" (same site): same design, near-identical curves.
- Williamson et al. (2018), poster, European Space Weather Week 15, https://nora.nerc.ac.uk/id/eprint/521450/. British Geological Survey categorical forecasts, 2000-2018, Gerrity score, against "persistence and recurrence (average of 1 and 27 days ago)" and an ARIMA Ap model: "Most notably 2015-2017 when the ARIMA method attains higher skill scores in the 1-day ahead daily average forecasts"; at 2-3 days the forecasters did better.
- Leftridge &amp; Steenburgh (about 2021), poster, https://ciresevents.colorado.edu/boulderreu/33_Nicholas_Leftridge.pdf. SWPC Kp forecasts, 2012-2021: "a broad tendency to over-forecast"; no baseline.

Read in part:
- Doggett (1994), NOAA Tech. Memo. ERL SEL-84, https://repository.library.noaa.gov/view/noaa/32795 (overview table). 1993 Ap forecasts, days 1/2/3: correlation 0.41/0.37/0.33, skill 0.09/0.04/0.01.
- Licata, Tobiska &amp; Mehta (2020), arXiv:2003.04743 (ap passages). Six years of SWPC three-day ap forecasts: "general over-prediction" at moderate activity.

Abstract only:
- McPherron (1998), Geophys. Res. Lett. 25, doi:10.1029/98GL00841 (EarthRef record): "auto regressive filters with constant coefficients do as well as human forecasters"; "The predicted variance in present forecasts is only 30%."
- Jordan &amp; Berger (2026), poster, Space Weather Workshop, https://cpaess.ucar.edu/abstract-2026-sww/verification-swpc-kp-ap-and-f107cm-forecasts: "comparing the skill of these SWPC forecasts to unsophisticated baseline models". No years, measures or results given.

Search results only:
- Joselyn (1995), Rev. Geophys. 33, 383: for 1987-1993 the centre's forecasters were "better than persistence in 6 of the years considered"; recurrence sometimes beat persistence.
- McPherron (1999), Phys. Chem. Earth C 24, 45: forecasts explain 29% of Ap variance; a linear filter equals or betters forecasters.
- Devos et al. (2014), J. Space Weather Space Clim. 4, A29: Belgian K forecasts beat persistence and recurrence.
- Paouris et al. (2021), New Astronomy 86, 101570: several centres' Ap forecasts, 2014-2020.

Nobody I found says the human Ap forecasts lose to persistence or recurrence. The nearest are McPherron's tie with an autoregressive filter and SWPC's own non-positive skill against a constant in many years. On change with decade or cycle phase there are only SWPC's annual tables and the BGS remark.

**2. 27-day recurrence**
- Sargent (2021), arXiv:2101.02155 (text read). Index from aa, 1868-2020: "long periods during the declining phase of each sunspot cycle when recurrent behavior was strongest". No years named in the text.
- Apostolov et al. (2004), Ann. Geophys. 22, 1171 (abstract): Ap's 27-day amplitude is enhanced "in the late declining phase of each solar cycle", "much larger for even-numbered solar cycles".
- Shprits et al. (2019), Space Weather 17, 1219 (abstract): for Kp beyond two days, "predictions can be made using recurrence only".
- SWPC weekly users guide (2012; read), https://swpc-drupal.woc.noaa.gov/sites/default/files/images/u2/Usr_guide.pdf: "the accuracy of 27-day geomagnetic forecasts based on recurrence is better during that time" (declining phase).
- Owens et al. (2013), Space Weather 11, 225 (solar wind) and Haines et al. (2021), Space Weather 19: search results only.
- I found no source naming 1974, 1994, 2003, 2007-08 or 2016-18.

**3. Afr and Ap** (all read). Yes on both counts.
- RSGA README (2008), ftp://ftp.swpc.noaa.gov/pub/forecasts/RSGA/README: "AFr-indices (A-indices from Fredericksburg, VA), and daily AP-indices (planetary A-indices). Ap indices are estimated in near-real time using a network of up to 12 North American stations."
- SWPC glossary, https://www.swpc.noaa.gov/sites/default/files/images/u2/Glossary.pdf: "AFR. The Ak index observed at Fredericksburg, Virginia."; "the Air Force Weather Agency estimates the value of the Ap index".
- Estimated Ap PDF: "estimated by the USAF through 2011 and by NOAA from 2012 onward"; "a real-time estimate of the official Göttingen Ap values".
- Users guide: "These indices may differ from the final Kp and Ap values derived by the GeoForschungsZentrum, Potsdam".
- Borst (1999), NOAA Tech. Memo. ERL SEC-92, https://repository.library.noaa.gov/view/noaa/31345 (summary read): against Potsdam, 1994-1997, "hit percentages were 72.1%".

**4. Meaning of the number.** Nothing found. Documents say only "integer forecasts". In SWPC's conditional-quantile figure the forecast value sits near the 75th percentile of what followed (my reading).

**5. This exact comparison.** Nothing found.

**Could not read**
- web.archive.org and the UNT web archive (the centre's 2009 Ap verification page): barred to the fetch tool; connection refused.
- swsc-journal.org, agupubs.onlinelibrary.wiley.com, sciencedirect.com, core.ac.uk: 403.
- centaur.reading.ac.uk: bot protection. bohrium.com: firewall page.
- solar.gmu.edu copy of Joselyn (1995): 404.

I wrote no files; the fetch tool kept its own copies of nine PDFs.
