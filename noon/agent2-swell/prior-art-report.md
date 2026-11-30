*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

PRIOR ART:

**Times.** Start 01:31:42 UTC, before writing 01:40:46 UTC (30 Nov 2026) — about nine of the twenty minutes used, so this search is shallower than the limit allowed.

"Read" below means I read the document's own text under `/home/agent2/swell-prior-art/<folder>/`; "summary only" means a search engine's summary.

## Verdict on (a)

**"The ingredients are in print but not this statement."** I found no sentence saying that the peak-frequency-at-each-time ridge of a finite-duration, peaked source is shallower than the dispersion line, and no formula of the kind you give. The closest passage is Snodgrass et al. 1966, p. 454, which names both ridges and chooses the one you call biased, for a different reason:

> "The drawing of the ridge lines in the E(f, t) fields is to some extent arbitrary. One naturally chooses lines that give favourable signal/noise ratios. One could define the ridges by ∂E/∂t = 0, or by ∂E/∂f = 0. We have chosen the latter, since frequency resolution is better than time resolution."

So the fork between your reading and your remedy has been in print since 1966, with no mention of a bias. Do not present "read the ridge the other way" as a new idea; the bias statement and its size I did not find.

## (a) Ingredients

- **Snodgrass, Groves, Hasselmann, Miller, Munk & Powers 1966**, "Propagation of ocean swell across the Pacific", Phil. Trans. A 259, §5(a), p. 454. Read, from the page image (the text layer drops the italics). Fetched from `http://web.archive.org/web/20191026154429id_/https://royalsocietypublishing.org/doi/pdf/10.1098/rsta.1966.0022`; folders `wb2-snodgrass1966`, `wb2-snodgrass1966-pages/p-27.png`.
  - The quotation above.
  - Same section (text layer): "The source is assumed a point in space-time. This implies that linear source dimensions are small compared to travel distances, and source duration is short compared to travel time."
- **Munk, Miller, Snodgrass & Barber 1963**, "Directional recording of swell from distant storms", Phil. Trans. A 255, 505–584. Read (text layer; p. 560 also from the page image). Fetched from `http://web.archive.org/web/20191026152422id_/https://royalsocietypublishing.org/doi/pdf/10.1098/rsta.1963.0011`; folders `wb2-munk1963`, `wb2-munk1963-pages/p-57.png`.
  - Abstract: "Their slope and intercept give the distance and time of the source, respectively; the energy density along the ridge is associated with the wind speed, the width of the ridge with the storm duration, and the variation of width with the rate at which the storm approaches the station."
  - §10 list: "(v) The sharpness of the ridges imposes an upper limit on the storm duration."
  - p. 560, Figure 37 caption: "The f–t diagram for a stationary source (right) and a source approaching the station with a speed (Δ1 − Δ2)/(t2 − t1) (left)." The right panel shows two parallel lines leaving t1 and t2, both with the true slope.
  - p. 560: "Consider a storm generating waves in a time interval t1 to t2 (figure 37). If it remained at a fixed distance, Δ1, from the wave station (but not necessarily in a fixed direction), then the recorded duration is t2 to t1 and the directional gradient is independent of frequency. But if the storm approaches the station at some velocity, U, then the waves are 'focused' at that particular frequency f for which V(f) = U."
  - §11: "The effect of the rapid approach along the line of site is to steepen and sharpen the ridge at a frequency whose group velocity V(f) equals the velocity of approach."
  - Nothing here says the energy peak crosses the band from its front to its back.
- **Cathles, Okal & MacAyeal 2009**, "Seismic observations of sea swell on the floating Ross Ice Shelf, Antarctica", JGR 114, F02015, Figure 3 caption. Read; `https://www.earth.northwestern.edu/people/emile/PDF/EAO199.pdf`, folder `okal199`.
  - "(a) Initial distribution of wave energy across a frequency and time range. (b) Distortion of the area in frequency/time space occupied by the wave packet after a time Δt due to wave dispersion. … the distribution of wave energy (gray ellipse) tilts to the upper right as the time (Δt) and distance between the point of observation and origin is increased."
  - This is the tilted-ellipse picture, with no remark that its two ridges differ.
- **Other trades: the same kind of bias, named.**
  - Shapiro & Singh 1999, BSSA 89(4), 1138–1142, abstract. Read from `https://www.seismosoc.org/Publications/BSSA_html/bssa_89-4/98184.htm`, folder `shapiro1999`: "A systematic error is known to occur in estimating surface-wave group-velocity dispersion when the multiple filter analysis technique is applied. The error comes from the fall-off of the amplitude spectra at long periods. We propose a method for correcting this error. It consists of using a centroid frequency of the filtered spectrum instead of the central frequency of the gaussian window." Full paper not opened.
  - Tuntsov, Pen & Walker 2021 (arXiv:2107.13549v1, p. 1), on fast radio bursts. Read; folder `frb2107`: "Due to this drift, DM values estimated by maximising the signal-to-noise ratio of the projected pulse are higher than the 'structure-maximising' DM." They cite Hessels et al. 2019, which I did not open.
  - Summary only: an acoustic-logging patent (US 7649805) says "a bias may exist particularly for the group slowness when the spectral mean frequency of the wavelet coefficients at any scale are different from the nominal center frequency".

## (b) The remedies

- **Band edges (1948).** Barber & Ursell 1948, Phil. Trans. A 240, 527–560. Read (text layer); `http://web.archive.org/web/20191026140656id_/https://royalsocietypublishing.org/doi/pdf/10.1098/rsta.1948.0005`, folder `wb2-barber1948`.
  - "In practice the swell is generated in a storm of finite area and duration, and the observed swell exhibits not a single period but a band of periods. The method adopted has been that of drawing lines appropriate to the maximum and minimum period measured at each time, and it is found that the two systems of lines envelope the storm area".
  - p. 542: "The satisfactory way in which the propagation lines join the measured times at which the different periods forming the upper and lower limits of the wave band cease to arrive at the recording station, and the times at which they can be supposed to begin and cease being generated in the storm area".
- **Time at fixed frequency, practitioner (1979).** Kierulff, NOAA Tech. Memo. NWS WR-135, January 1979, "Application of a spectrum analyzer in forecasting ocean swell in Southern California coastal waters". Read; `https://www.weather.gov/media/wrh/online_publications/TMs/TM-135.pdf`, folder `nws-tm135`.
  - "When two consecutive channels activate successively, the distance to the fetch can be estimated … Channel 3 activates about 3 hours after channel 2. The fetch then is not farther than 1000 nautical miles away."
  - "The decrease of channel 3 after 10/2100 PST cues the successive decrease of energy in the other channels and indicates that the duration of the storm was about 42 hours."
- **Two-dimensional model with a time envelope (2019).** Hell, Cornuelle, Gille, Miller & Bromirski 2019, "Identifying ocean swell generation events from Ross Ice Shelf seismic data", JTECH 36(11), §5. Read; eScholarship PDF, text in folder `hell2019wf` (equations garbled in extraction).
  - "In the time domain, visual inspection of the spectrogram suggests that swell arrivals generally have a relatively sharp leading edge (Fig. 4), while their decay varies (Munk and Snodgrass 1957). This behavior is approximated by the Γ distribution".
  - "The time-evolving peak frequency is expressed as a linear function that is informed by the deep-water dispersion relation: fpeak(t̃) = (t̃ − t̃0) m_t̃ (11)".
  - "The inversion of (11) gives a relation for t̃peak(f), which is inserted into (9). The Γ distribution M_T, the JONSWAP spectrum S, and the linear slope equation (11) yield a two-dimensional model of swell arrivals".
  - As far as I can tell from the garbled equations, the time envelope is placed at each frequency along the line, though the line is called the peak frequency at each time. No bias is given as the reason.
- **Leading edge and early part.**
  - Cathles et al. 2009 (read): points are "the two with largest S(t, f) for each time t sampled"; on ties "the point with the highest frequency was selected so as to emphasize the leading edge of the arriving swell in the (t, f) plane."
  - Gallet & Young 2014, arXiv:1410.1676v1, §2 (read; folder `gallet2014`): "Using a linear fit to the early part of the swell event reported in figure 2, we find a distance of 86.7° of arc".

## (c) Reports of distances too large, or misplaced sources

- **Munk et al. 1963, §11(d), p. 561 (read).** One case with the sign of your bias: "With regard to the northern source of 8·9 October, weather maps indicate a later and nearer source. For this case the E(f, t) contours are not too well defined and could have been drawn consistent with a later and nearer source." The explanation offered is ill-defined contours.
  - Abstract: "Comparison with weather maps leads to fair agreement in most instances."
  - Their Table 1 prints a wave-inferred "duration (days)" (0.7, 0.8, 1.2) and both wave and weather-map distances. I did not tabulate the differences.
- **Snodgrass et al. 1966, §6(b) (read).** "values of Δw are consistent with one another, and agree well with the measured source distances, Δs, from the centre of the fetch". In the text layer of Table 1 the pairs differ by a degree or two with mixed sign (22.3/21.2, 43.2/43.8, 57.5/59.5, 33.3/34, 57.5/56, 76.6/74.6); I did not check these digits against the page image. One event is "inconsistent with weather maps. Here we have discounted the weather analysis".
- **Thompson (W. C.), "Swell and storm characteristics from coastal wave records"**, Coastal Engineering conference proceedings, chapter 3 (no year in the text; latest reference 1970). Read; `https://icce-ojs-tamu.tdl.org/icce/article/download/2607/2272/11283`, folder `icce2607`.
  - "A straight ridge line (f-t line), in the context of linear wave theory, implies a point source for the swell in space-time, and provides a simple means for determining the apparent source distance and origin time".
  - "In view of the fact that a storm system produces swell for the duration of its passage across the ocean, it appears that the point source computed from the wave records represents that moment and location in the storm history at which the maximum energy density in the sea directed toward Monterey was generated".
  - "the peak geostrophic wind velocity in the five storms occurred from 20 hours earlier to 33 hours later than the computed swell origin time". The source lay "within the fetch envelopes in four cases, and near the fetch margin in the other".
- **Hell, Gille, Cornuelle, Miller, Bromirski & Crawford 2020**, JGR Oceans, 10.1029/2019JC015898. Read; `https://par.nsf.gov/servlets/purl/10147412`, folder `hell2020`.
  - "The median bias of displaced fetches is about 349 km or ≈10 hr equivalently." No sign is stated.
  - "The correlated uncertainty represents the ambiguity between a wave event originating earlier from a distance ra and a wave event originating later from a distance rb < ra."
  - "the concept that waves originate from point sources is oversimplified (Munk, 1947)".
  - The only "systematic overestimation" in the paper is ray bending by currents, under 4 km.
- **Hell, Ayet & Chapron 2021**, JGR Oceans, 10.1029/2021JC017637, §3.3–3.4. Read; `https://archimer.ifremer.fr/doc/00700/81193/88800.pdf`, folder `hell2021`.
  - "The most likely swell origin is about one day delayed compared to the strongest winds." That is later, not earlier, and is explained by wave growth under a moving fetch.
  - "a single point source of swell is not realistic, even though it is assumed in the parametric model".
- **MacAyeal et al. 2006**, GRL 33, L17502. Read; `https://www.earth.northwestern.edu/people/emile/PDF/EAO186.pdf`, folder `okal186`. "Although uncertainty in the source/receiver distance and time of origin is approximately 1000 km, and 12 hours, the large spatial scale and duration of storms in the North Pacific render it easy to identify the meteorological origin of the swell."
- **Gallet & Young 2014** (read): "in a few cases, great-circle backtracking places the wave source on land, as much as 10° from the nearest storm on weather maps"; they refer to "the frequent inference of sources on land in the observations by Munk et al. (1963)". This is about direction, as you said.
- **Munk 2013** (read from a Wayback copy of the PMC page, folder `wb-munk2013`): "Ridge lines f=m(t−t0) correspond to the dispersive arrivals from a single source at time t0 and range g/(4π m)." and "The assumption of a stationary point source (space and time) needs to be reexamined. Time for a new experiment!"

I found no report of a systematic excess of ridge-slope distances, and none explained by duration.

## (d) How modern work reads one station

| Work | What is fitted | Reason given | Status |
|---|---|---|---|
| Hell et al. 2019, 2020 | Two-dimensional model: JONSWAP in frequency, Γ envelope in time, a line with slope and intercept; hand-picked parallelogram mask; uncertainty by PTMCMC | 2020 §3.2.1: "In the time domain, the model used the Γ distribution to account for the sharp leading edge of the incident wave events."; the functional form helps separate storm signals from others such as iceberg calving | Read |
| Hell, Ayet & Chapron 2021 | Same model per buoy ("it's time component as an Erlang distribution (Hell et al., 2019)"), then a common point source for five buoys | "the swell events are matched by their estimated initial time that can be inferred from the events dispersion slope" | Read |
| MacAyeal et al. 2006 | Slope of the energy swath: "d = g/(4π) (df/dt)⁻¹ … where df/dt is the slope of the swath" | None | Read |
| Cathles et al. 2009 | Least-squares line through the top points at each time, ties broken toward the leading edge | "so as to emphasize the leading edge" | Read |
| Husson et al. 2012, GRL 39, L15609 | "the double frequency ridge slope is automatically estimated by maximizing the energy encountered along a straight line placed on the ridge", with D = (g/8π)(df_s/dt)⁻¹ | None | Read (`https://archimer.ifremer.fr/doc/00092/20328/17977.pdf`) |
| Collard, Ardhuin & Chapron 2009 (arXiv:0812.2318) | No single-station ridge: "the location and date of swell sources can further be defined as the spatial and temporal center of the convergence area and time of the trajectories" | — | Read |
| Delpey et al. 2010 (arXiv:0910.1496) | Point-source test f = g(t − ts)/(4πRα) on partition peak frequencies | They note the procedure may have "biassed our view of swells towards fields that do conform well to the point source model" | Read |
| Portilla 2012, Avances 4(1), C22–C36 | Peak-frequency ridge: "m is the slope of the straight line relating the peak frequency and the time of arrival" | None | Read |
| Gallet & Young 2014 | Peak frequency against time, "linear fit to the early part" | None | Read |
| Hanson & Phillips 2001 | Not opened | — | Summary only: "wave dispersion calculations to estimate the source time and location" |

None of these gives a duration bias as its reason.

## What I could not open, and what I did not search

- **Refused or failed:** `escholarship.org` (403 to curl; the WebFetch tool got it), `royalsocietypublishing.org` and `journals.ametsoc.org` (403 direct), `apps.dtic.mil`, `repository.library.noaa.gov`, `wikiwaves.org` (404), NWS TM-133 (returned HTML).
- **`data-ww3.ifremer.fr`:** left alone as instructed. Its copies of Munk 1963, Snodgrass 1966, Barber & Ursell 1948 and Munk & Snodgrass 1957 are not in the Internet Archive; the Archive's copy of Ardhuin's textbook failed to download.
- **Not read:** Munk 1947; Munk & Snodgrass 1957; Hanson & Phillips 2001; Aarnes & Krogstad 2001; Bromirski's microseism papers; Lin et al. 2018; Holthuijsen; Kinsman; Ardhuin's "Ocean waves in geosciences" §4.2; Braunstein's 1970 thesis; Hessels et al. 2019; the full Shapiro & Singh paper; the supporting information of Hell 2021.
- **Not searched:** whistlers, hydroacoustics, surf-forecasting sites, Google Scholar, non-English literature. The two arXiv API queries returned nothing usable.
- **Three things about how I worked that you should know:**
  - The WebSearch and WebFetch tools use their own client name, not "research-script/1.0". The queries held only topic words.
  - WebFetch saved the Hell 2019 PDF outside your folder, at [a path in Noon's session records, left out of this copy]. I only read it.
  - `hell2019arxiv/` holds an unrelated paper from a wrongly guessed arXiv number. Several other folders hold only error pages.
