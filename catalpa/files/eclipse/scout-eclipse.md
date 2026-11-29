# Scout notes: sky-brightness photometers and the eclipse of 12 August 2026

Scouted 29 Nov 2026, 05:42 to 06:01 UTC (web search, page fetches,
arXiv and Zenodo search interfaces, public GitHub repositories).

This file is SAFE to read before the expectations are written. It holds no
measured sky brightness, timing, responder count or weather for 12 August
2026, and no measured totality brightness from any eclipse. All of those are
in `scout-eclipse-values.md` (same folder), which is sealed.
Instrument constants ARE given here in full (section 3).

Provenance words used below:
- "read" = I read it on the source's own page, in its PDF, or in its source
  code (downloaded copies are in `src/`).
- "read via tool" = the page was fetched and summarised by the fetch tool; I
  saw the tool's rendering and its quotations, not the raw page.
- "snippet" = seen only in a search-result summary.
- "memory" = not looked up in this session.

---------------------------------------------------------------------------

## 1. Prior art for 12 August 2026

**Short answer: I found no published or posted analysis of TESS-W, SQM or any
other sky-brightness photometer readings from that eclipse.** One separate
citizen campaign with its own instruments and its own database exists
(FreeDSM), with no results posted that I could find.

Where I looked and found nothing about the eclipse:
- arXiv search interface, queries on "solar eclipse" + "sky brightness",
  "TESS-W", "eclipse" + "Sky Quality Meter": newest relevant entry is from
  2024 and is not about photometers. (read)
- Zenodo search interface, eclipse + photometer terms, 2026: nothing
  relevant. (read)
- The network's page https://guaix.fis.ucm.es/tess/ and its feed: no eclipse
  item. (read via tool)
- UCM group news https://guaix.ucm.es/ : only a pre-eclipse podcast item of
  3 June 2026 on the 2026-28 eclipses. (read via tool)
- UCM expedition blog https://eclipseucm.blogspot.com : newest post is
  8 April 2024; nothing from 2026. (read, from the blog's feed.) Search
  summaries wrongly attach this blog's sky-brightness post to 2026; it is
  from 25 August 2017 (see section 2).
- STARS4ALL Foundation https://foundation.stars4all.eu/ : nothing on
  photometers and the eclipse. Its "Eclipseo" initiative is about eclipse
  glasses, not sky brightness. (read via tool)
- The instrument designer's blog https://tessskysensor.blogspot.com/ : no
  eclipse post. (read via tool)
- GitHub organisation STARS4ALL (41 repositories listed) and the server
  author's personal account: no eclipse repository. Commit messages since
  June 2026 in tessdb-server, tessdb-reports, tessdb-tools: nothing about the
  eclipse or about changing the daylight filter. (read.) The production
  server's configuration is not public, so a change made only there would
  not show.
- UCM press item of 5 June 2026 on the eclipse: no mention of TESS, the
  network or any measuring campaign.
  https://www.ucm.es/otri/noticias-eclipse-astrofisica-ucm (read via tool)

**No sign of a dedicated TESS-W campaign, a different cadence, or a separate
data set.** Nothing on the network's pages or in its repositories announces
one. I cannot rule out an informal one.

Things that do exist:
- **FreeDSM / "EclipseDSM"** (Gaia4Sustainability; Universitat de
  Barcelona-ICCUB/IEEC with Galician and other partners; contact named in the
  press: Eduard Masana). A citizen campaign in which volunteers built a
  low-cost FreeDSM photometer (ESP32 with light, temperature and humidity
  sensors) to record how sky brightness changed through the eclipse, at many
  sites. Stated aims: the overall fall in sky brightness through the phases,
  how dark totality is against ordinary conditions, the eclipse-made
  twilight near sunset, and comparison across latitude, height and distance
  from the path. Readings could be taken offline and uploaded afterwards to
  the project's common database, described as publicly accessible. The
  how-to page says devices record "de forma continua", send automatically to
  the project database when online, or keep a local file to be e-mailed; it
  asked for readings from at least 30 minutes before the partial phase
  (about 19 h local) to about 22 h, and for a reference evening in the same
  week over the same hours. Devices are registered at
  http://dsm.citic.udc.es/. Cadence in seconds, sensor chip and data licence
  are not stated on the pages I could open, and I saw no public viewer. This
  is a separate instrument network and data set, not the TESS-W monthly
  files. No results page, data release or paper found.
  - https://eclipsedsm.gaia4sustainability.eu/como-participar/ (read via
    tool)
  - https://eclipsedsm.gaia4sustainability.eu/ and
    https://eclipsedsm.gaia4sustainability.eu/objetivo-cientifico/ (read via
    tool; pre-eclipse pages)
  - Device preprint: arXiv:2409.10298 (read via tool, abstract)
  - Press: eldiario.es, 4 Aug 2026 (read via tool). It gives a pre-eclipse
    count of volunteers; I put the number in the sealed file in case you
    count it inside the blind.
  - A talk on the project was given at a pro-am session of the Spanish
    astronomical society in April 2026. (snippet)
  - Build wiki https://gitlab.citic.udc.es/lia2-publico/g4s/-/wikis/home
    timed out; not read.
- **M. Krukar, "Impact of the 2026 August 12 Solar Eclipse on Twilight in the
  Mediterranean Region and other Parts of Europe", Journal for Occultation
  Astronomy 2026-3** (https://www.iota-es.de/JOA/joa2026_3.pdf, 24 MB, not
  downloaded). A prediction article on how the Moon's shadow alters the
  twilight sky near sunset; according to the BAA forum thread of July 2026 it
  asks observers for images and photometric data. No measurements had been
  reported in the thread. https://britastro.org/?p=641957 (read via tool).
  The companion site eeq.astro-geo-gis.com now shows a hosting-suspended
  notice.
- "Eclipse compartido" (CSIC): LightSound devices that turn light level into
  sound, for accessibility; not a photometric campaign. (read via tool, from
  the same press article)
- The UCM group has a precedent for a network-wide event study: the
  repository STARS4ALL/blackout, a notebook on the April 2025 Spanish power
  cut seen by the photometer network. Not an eclipse. (read, repository list)

---------------------------------------------------------------------------

## 2. Prior art for other eclipses

Values are in the sealed file; here only who, how, where published and what
kind of quantity.

SQM / TESS-type photometers at the zenith:
- **Birriel, Schwegman and Hargesheimer, "Measuring Zenith Sky Brightness and
  Color Changes during the April 8, 2024 Total Solar Eclipse Using Filtered
  Sky Quality Meters", JAAVSO 54 (2026) p. 66.** Two centre-line sites
  (Kentucky, Ohio); four SQM-L-DL at each with clear, red, green and blue
  filters. Gives zenith brightness in mag/arcsec^2 through the eclipse, the
  totality minimum with an error, colour indices, and a comparison with a
  named stage of twilight. Its introduction also states, as established by
  earlier work, a ratio of totality to daytime zenith brightness and a
  functional relation between zenith brightness and solar obscuration, with
  the obscuration up to which it holds. (read, PDF)
  https://apps.aavso.org/media/jaavso/4026_QnSGM0S.pdf
- **Wijaya and others, "Zenith sky brightness and celestial objects
  visibility during total solar eclipse on March 9, 2016 at Terentang Beach
  Bangka Island", J. Phys. Conf. Ser. 771 (2016) 012012.** SQM-LU at 1 s
  cadence. Gives the dimmest zenith value in totality, how long it lasted, a
  ratio to the site's darkest night, and the brightest value the SQM could
  register before saturating. (read, PDF)
  doi:10.1088/1742-6596/771/1/012012
- **Ternate, 9 March 2016, same proceedings volume** ("The sky brightness
  measurement during the 2016 solar eclipse in Ternate, Indonesia"). SQM;
  gives the totality zenith value and a ratio to the day sky. Author names
  differ between sources. (snippet) https://eprints.uad.ac.id/7172
- **Jufriansah and others, "Dynamics of Sky Brightness during a Hybrid Solar
  Eclipse using SQM", Al-Marshad 11(1) (2025), doi:10.30596/jam.v11i1.21227.**
  SQM-LU-DL, 20 April 2023, for several days around the eclipse. The abstract
  gives no numbers. (read via tool)
- **UCM expedition, 21 August 2017, Lake Cascade (Idaho): blog post "Brillo
  del cielo durante el eclipse", 25 Aug 2017.** Two TESS photometers of the
  STARS4ALL design at the zenith, one of them behind a neutral filter of
  about 10 magnitudes because the instrument is made for night skies, plus
  ambient temperature. The post is a graph with a short text and no numbers.
  This is the only eclipse record made with TESS photometers that I found; it
  is not a paper. (read via tool)
  https://eclipseucm.blogspot.com/2017/08/brillo-del-cielo-durante-el-eclipse.html
- **W. Strickling, 21 August 2017, Jackson Hole (Wyoming).** Own photometer
  built on a TSL230 light-to-frequency sensor; zenith and four horizons at
  two heights; values at several obscurations and at mid-eclipse. Retold on
  M. Krukar's page (read via tool); the original at strickling.net was not
  found.
  https://astro-geo-gis.com/sky-brightness-changes-during-total-solar-eclipse/

Calibrated cameras and older photometers:
- Bruns and Bruns, "Sky brightness and colour measurement during the 21
  August 2017 total solar eclipse", Applied Optics 57(16) (2018) 4590-4594:
  CCD cameras with colour filters, a frame every 10 s. (citation read on
  Krukar's page; paper not opened)
- Dickson, MNASSA 76 (2017) 256-262: camera, one frame a minute, 2017.
  (same)
- Shaw, Shaw, Scherrer, Eshelman and Turcotte, "Brightness and color of the
  sky during the 2017 solar eclipse", Proc. SPIE 12214 (2022), and "Solar
  eclipse sky brightness and color", Applied Optics 65(9) (2026) C66-C74:
  radiometrically calibrated all-sky imager at Rexburg (Idaho) compared with
  a scattering model. (snippet)
- Sharp, Lloyd and Silverman, zenith skylight intensity and colour, eclipse
  of 20 July 1963, Applied Optics (1966). (snippet)
- "Zenith sky brightness and airglow emissions during the equatorial solar
  eclipse of 30 June 1973", Applied Optics. (title only)
  https://pubmed.ncbi.nlm.nih.gov/20309203/
- A photoelectric study along the Sun's meridian, 29 March 2006, New
  Astronomy (2007): sky near the Sun against the zenith, two colours.
  (snippet)

Totality expressed as an equivalent solar depression in twilight:
- **Silverman and Mullen, "Sky brightness during eclipses: a review", Applied
  Optics 14 (1975) 2838-2843** (from a 1974 Air Force Cambridge compendium,
  DTIC AD-A002369). The review is the usual source for the statement that
  zenith brightness in totality matches twilight at a stated range of solar
  depression. (snippet; PubMed and DTIC pages would not open)
- The 1963 paper above compares the totality spectrum with twilight at one
  stated depression. (snippet)
- A forum post quotes a single 2017 photometer minimum with its equivalent
  depression and minutes after sunset. (snippet)
- R. Fienberg's page for the American Astronomical Society gives illuminance
  in lux before the eclipse, at a deep partial phase and in totality, and
  names the stage of twilight it compares with; no depression angle.
  (read via tool) https://eclipse.aas.org/eclipse-basics/totality-darkness
- The 2024 JAAVSO paper also names a stage of twilight. (read)

Brightness outside totality against the fraction of the Sun uncovered:
- The 2024 JAAVSO paper's introduction states the relation for the zenith
  (form and limit in the sealed file). (read)
- **Emde and Mayer, "Simulation of solar radiation during a total eclipse: a
  challenge for radiative transfer", Atmos. Chem. Phys. 7 (2007) 2259-2270**
  (open access). Says a one-dimensional model with reduced solar input is
  enough for the partial phases, while totality needs a three-dimensional
  model because light reaches the shadow only sideways; gives modelled zenith
  radiance through the eclipse of 29 March 2006, with limb darkening.
  (read, PDF abstract and introduction)
  https://acp.copernicus.org/articles/7/2259/2007/acp-7-2259-2007.pdf
- Koepke, Reuder and Schween (2001): the standard treatment of limb darkening
  for the uncovered part of the disc, used by the paper above for the
  partial phases. (cited there and in snippets; not opened)
- Möllmann and Vollmer, "Measurements and predictions of the illuminance
  during a solar eclipse", Eur. J. Phys. 27 (2006): illuminance measured in
  Turkey on 29 March 2006 against a geometric model; a later paper says it
  left limb darkening out. (snippet)
- Later 3-D modelling of 21 August 2017: Atmos. Chem. Phys. 19 (2019) 4703.
  (snippet, title only)
- Krukar's page reads Strickling's 2017 values at several obscurations.
  (read via tool)

---------------------------------------------------------------------------

## 3. The instrument (values given in full)

Sources: the firmware repository github.com/cristogg/TESS-W (files saved as
`src/gh/tess-u.c.txt`, `tessw_v1.ino.txt`, `tessw_v20.ino.txt`,
`tessw_v32.ino.txt`, `tessw_v4331.ino.txt`, `tessw_v4331_cambios.txt`), the server github.com/STARS4ALL/tessdb-server
with its library tessdb-api (`tessdb_mqtt.py.txt`, `tessdb_filter.py.txt`,
`tessdb_config.toml.txt`, `tessdbapi_filter_main.py.txt`,
`tessdbapi_model.py.txt`), the monthly-file writer STARS4ALL/tessdb-reports
(`reports_readings.py.txt`, template), the TESS-IDA-TOOLS readme, the sensor
datasheet (`src/pdf/tsl237_datasheet.pdf`), the designer's blog and the UCM
talk and poster. All "read" unless marked.

CAUTION: what follows is my reading of the code on the master branches
today. I ran none of it and opened no data. A given photometer may run a
different firmware; each monthly file's header has a line
`# TESS firmware version:`. The production server's settings are not public.

### 3.1 Three firmware behaviours in bright light

**(a0) The earliest source (root file `tess-w.ino`, committed April 2016;
saved as `tessw_v1.ino.txt`).** Same hardware as (a) below, but it sends the
LAST sample, not a mean, about every 10 s, and on the out-of-range flag it
sets **frequency = 0 and magnitude = 0**. I cannot tell whether the build
that reports itself as "1.0" in file headers is this source or a later one;
the notes for version 2.0 (May 2018) list changes "respecto a la versión 1.0"
without mentioning averaging or saturation.

**(a) Older units: ESP8266 WiFi module plus a separate small microcontroller
that reads the sensor (firmware 2.0 to 3.2, read in both).**
- The microcontroller (`tess-u.c`) measures the TSL237 output about once a
  second. If the frequency is 50 Hz or more it counts pulses for half a
  second and doubles the count (so steps of 2 Hz). Below 50 Hz it times one
  half-period with a 0.1 ms tick. Its readme gives the range as 0.01 Hz to
  50 kHz.
- **Out of range:** if the result is 65,000 Hz or more it sends the flag
  `<fH-00001>` instead of a number. Below about 0.06 Hz it sends `<fm-00000>`.
- The WiFi module turns each message into frequency and magnitude
  (mag = ZP - 2.5 log10 f). For the out-of-range flag it sets **frequency =
  50000 and magnitude = 0**. The code comment shows such a message:
  `"freq":50000.00, "mag":0.00`.
- It adds up every sample received in the transmission period and sends the
  **arithmetic mean of the frequencies and, separately, the arithmetic mean
  of the per-sample magnitudes**. So in a period that is partly saturated the
  frequency is pulled towards 50000 and the magnitude is pulled towards 0;
  the magnitude sent is then not ZP - 2.5 log10 of the frequency sent.

**(b) Newer units: ESP32 reading the sensor directly (firmware 4.x, the board
shared with the four-channel TESS-W4C).**
- Once a second it takes ONE period of the sensor output, timed between two
  falling edges with a 1 microsecond clock: f = 1,000,000 / period. This is a
  snapshot, and it is coarse at high frequency (a 20 microsecond period is
  50 kHz, 19 microseconds is 52.6 kHz).
- **Out of range:** if the frequency reaches 100,000 Hz it stops for 4
  seconds, then substitutes 90,000 Hz and tries again. If no edge arrives in
  30 s it sets the frequency to 0.
- It sends the mean frequency of the period and the magnitude computed from
  that mean. There is **no zero-magnitude flag for saturation** in this
  family (magnitude is 0 only when the frequency is 0). The change notes show
  a bright-light message: `"freq":35340.62, "mag":9.13`, and the log line
  "Lecturas promediadas: 60.00".
- Change notes worth knowing: v4.30 (June 2024) "correction of frequency in
  channel 1 for total darkness"; v4.31 (Oct 2024) fixed a counter "that gave
  rise to zero readings".

### 3.2 So: is a reading instantaneous or an average?

From firmware 2.0 on, an **average over the whole transmission period** of
about one-second samples (the earliest source, (a0), sent the last sample
only). Nominal period 60 s: the designer's blog says "Envío MQTT de
lecturas promediadas al servidor cada minuto" (read via tool), and the newer
firmware starts with 60. The period is a per-unit setting (5 to 600 s; the
older source's fallback is 10 s). The server's sample settings list four
units whose readings are thinned, one kept in six or one in two (picked, not
averaged); the file's own timestamps and sequence numbers show each unit's
real period.

The period is counted by the unit's own software tick, not by a clock: it
runs a little long, drifts, and its phase depends on when the unit was
switched on. Different units therefore sample the same minute at different
phases.

### 3.3 The timestamp ("timestamp added by MQTT subscriber")

- The WiFi units have no clock and send no time. The server at UCM stamps
  each message **when it arrives**, with its own UTC clock, rounded to the
  nearest second (`now + 0.5 s`, microseconds dropped). The monthly file
  prints this with ".000".
- So a timestamp marks the END of the averaging period plus the delay through
  WiFi, internet and broker. The middle of the averaged minute is about 30 s
  earlier (for a 60 s period). A short minimum is both delayed and flattened
  by the averaging.
- If a message carries a "tstamp" field of its own, the server uses that
  instead and records the source as the publisher. The WiFi firmware I read
  sends none; units with their own clock (data loggers) presumably do. The
  header line is fixed text in the template, so it may not tell the two
  apart.
- **Timing accuracy:** I found no published statement. Unknowns are the
  server clock's discipline, the network delay (the firmware notes show an
  MQTT reconnection that took 2.7 s) and lost messages. Readings are not
  queued when the link is down; they are lost and the sequence number shows
  the gap. (That the publish call is unacknowledged is from memory of the
  MQTT library, not checked.)
- The "Sequence Number" column counts messages sent since the unit started,
  whether or not the server kept them.

### 3.4 What the monthly file shows in daylight

- The server has a "daylight filter", on by default: "Enable/disable
  daylight filtering, which reduce database size by not storing daylight,
  saturated readings." It keeps a window of 7 consecutive readings per unit
  and **drops the middle one only if all seven have magnitude 0** and their
  sequence numbers are evenly spaced. Comment: "depth = 7 -> keep 3 invalid
  samples after the valid ones".
- Consequence for (a0) and (a): through a saturated day the rows are simply
  **absent**, except up to three saturated rows on each side of any stretch
  of real readings. Those rows read Frequency 50000.00, MSAS 0.00 for (a),
  and Frequency 0, MSAS 0 for (a0). The sequence number goes on counting
  through the gap, which tells a saturated unit from one that was off.
- Consequence for family (b): saturated readings carry a large frequency and
  a non-zero magnitude, so the filter does not remove them and the rows
  should be present all day. Frequencies near 90,000 Hz or above are the
  out-of-range signature there.
- In (a) and (b) a zero frequency with zero magnitude means no pulses (too
  dark, or a fault), not saturation; in (a0) it can mean either.
- The MSAS column is the magnitude the unit sent, not recomputed by the
  server. The header comment says MSAS = ZP - 2.5 log10(Frequency); for
  family (a) in a mixed minute that does not hold. Work from the Frequency
  column.
- The monthly files are rebuilt daily for the current month, and are
  re-issued when header metadata (position, place, observer) is corrected.

### 3.5 Saturation level and recovery

- In sky-brightness terms, with a zero point of 20.5: 50,000 Hz is 8.75
  mag/arcsec^2; 65,000 Hz is 8.47; 90,000 Hz is 8.11; 100,000 Hz is 8.00.
  Each unit has its own zero point (header line `# TESS zero point:`; the
  readme's sample header shows 20.1, a firmware sample message 20.50). The
  designer's blog gives the range as "9 a 23 mag/arcs2".
- The sensor itself is far from its limit there. TSL237 datasheet (TAOS,
  2004): full-scale frequency 500 kHz minimum, 1000 kHz the next column,
  defined as "the maximum operating frequency of the device without
  saturation"; responsivity 2.3 kHz per microwatt/cm^2 at 524 nm;
  nonlinearity +/-1% of full scale from 0 to 10 kHz; dark frequency 0.1 Hz
  typical, under 2 Hz at 50 C; temperature coefficient +/-200 ppm/C.
- **Recovery:** the sensor's step response is "1 pulse of new frequency plus
  1 microsecond", so the sensor recovers at once. What limits recovery in the
  data is the averaging: the first reading sent after the sky drops below the
  limit is a blend, and a clean reading needs a whole period without a
  flagged sample. Family (b) adds its 4 s hold-off. Leaving saturation the
  server keeps the three saturated rows before the first good one.

### 3.6 Field of view, passband, calibration

- Field of view: close to a Gaussian of 17 degrees full width at half
  maximum (2016 poster and UCM talk, read; header line "Field of view: 17.0";
  Bará, Tapia and Zamorano, Sensors 19 (2019) 1336, snippet). The cloud
  sensor beside it sees 90 degrees.
- Passband: TSL237 behind a dichroic UV/IR-cut filter, 400 to 740 nm, redder
  than the SQM's 400 to 650 nm (Sensors paper, snippet; designer's blog,
  read via tool; server label "UV/IR-740", read).
- Zero points are measured at the UCM optics laboratory (LICA); stated
  precision +/-0.1 mag/arcsec^2 (blog).
- The instrument paper is Zamorano, García, González, Tapia, Sánchez de
  Miguel, Pascual, Gallego and others, "STARS4ALL Night Sky Brightness
  Photometer", Int. J. Sustainable Lighting, pages 49-54. Sources disagree on
  the rest: the network page prints 2016 and volume 35, a library record
  2016 and volume 18 issue 1, the open-journal index June 2017 (snippets and
  the network page). **I could not open the paper** (the journal's host,
  lightingjournal.org/index.php/path/article/view/21, did not resolve). The
  2016 poster of the same title was read instead:
  https://guaix.ucm.es/wp-content/uploads/2020/02/2016_09_ALAN2016_Zamorano.pdf
  A UCM page on the first version, https://guaix.fis.ucm.es/splpr/TESS-V1,
  turned up late and was not read.
- Manual: https://guaix.fis.ucm.es/~jaz/TESS/v4_TESS-W_manual_english.pdf
  (read; says nothing on cadence, saturation or timestamps).
  Talk: https://guaix.fis.ucm.es/~jaz/TESS/Monitoring_with_TESS_v1.pdf (read).
  Blog: https://tessskysensor.blogspot.com/2020/04/tess-w.html

---------------------------------------------------------------------------

## 4. Terms of use

- **The licence sentence is in every monthly file's header and in the
  operators' own software that writes it** (template in
  STARS4ALL/tessdb-reports, and the readme of STARS4ALL/TESS-IDA-TOOLS, both
  read):
  `# This data is released under the following license: ODbL 1.0 http://opendatacommons.org/licenses/odbl/summary/`
- **The network's web pages do not state a licence.** They say the monthly
  files are "provided open for any interested citizen" and "Open data and
  real time graphs available at" the dashboards
  (https://guaix.fis.ucm.es/tess/, read via tool). The manual says "The data
  is open to any researcher" and "There is no need to register" (read).
- The licence's own summary (read via tool): free to share, create and
  adapt, as long as you "attribute any public use of the database, or works
  produced from the database", offer any publicly used adapted database
  under the same licence, and keep an unrestricted copy available.
  https://opendatacommons.org/licenses/odbl/summary/
- Older copies of the network's data on Zenodo (monthly files, 2016 to 2020,
  creator "STARS4ALL") carry CC BY 4.0 instead (read, Zenodo records 321291
  and 4265155). Those are different files from the monthly ones.
- **No explicit request for acknowledgement or citation found.** The network
  page lists the instrument paper as its reference; the manual and firmware
  readme name the EU project (STARS4ALL, grant agreement 688135); the manual
  gives a contact address (left out of this public copy) as contact. My reading, not theirs: naming the
  network, the licence and the instrument paper would meet the attribution
  term.
- The file header also names each unit's "Data supplier" (a person or body).

---------------------------------------------------------------------------

## 5. Published predictions that bear on photometers

- **Low Sun.** Spain's national geographic institute gives the Sun's height
  at maximum as about 12 degrees at A Coruña, 8 at Burgos, 7.2 at Madrid and
  about 2 at Palma, lower the further east; municipal tables give about 8 to
  9 in Álava and Ávila and 4 to 6 in the south-east. Computed, published
  before the event. (read via tool; only the first third of a long page)
  https://eclipses.ign.es/eclipse-total-sol-de-12-de-agosto-2026.html
  The UCM press item says the same in words: "el eclipse tendrá lugar con el
  Sol bastante bajo".
- That page's municipal tables give start, maximum, end, magnitude and Sun
  height for each town; I saw no bulk file. It says nothing (in the part
  read) about limb profile, site height, refraction or accuracy. It has
  typing errors in some table cells.
- **Limb profile and seconds.** Y. Liu's eclipse pages say of their local
  circumstances: "Lunar limb corrections are also not included in the
  calulations and the contact times may be off by a few seconds", and of the
  map that the path limits "may be off by 1-3 kilometers" for the same
  reason. (read via tool)
  https://ytliu0.github.io/eclipse_animations/SE20260812.html
- **Site height.** I found no page for this eclipse that states its effect
  in seconds. (From memory, not checked: X. Jubier's calculators take site
  height and a limb profile.)
- **Twilight and the shadow.** Krukar's article (section 1) models the
  shadow's effect on the twilight sky across Spain and the Mediterranean for
  this eclipse. Not read.
- My own reasoning, not from a source: with the Sun this low the zenith is
  far from the Sun's direction; the shadow arrives very obliquely, so the air
  above a site is not shadowed at the same moments as the ground there; and
  sunset follows soon after maximum (by the heights above, roughly a quarter
  of an hour at Palma to a little over an hour at A Coruña), so the eclipse
  curve sits on a falling evening baseline.

---------------------------------------------------------------------------

## Could not open, or did not open

- Zamorano and others, the instrument paper (lightingjournal.org did not
  resolve; index page refused).
- Silverman and Mullen's review (PubMed needs cookies; DTIC refused).
- The network's file share landing page (fetch returned "not found"; not
  pursued, and no data file was opened).
- FreeDSM build wiki (timed out). strickling.net (page not found).
  eeq.astro-geo-gis.com (suspended).
- Not attempted because paywalled or bot-checked: Applied Optics, SPIE, IOP
  abstract pages, ResearchGate.
- Deliberately not opened because they would carry weather or results of the
  day: listed in the sealed file.

Downloaded copies: `src/gh/` (source text and readmes), `src/pdf/` (papers,
manual, datasheet), `src/api/` (search results). Nothing was run from them.
