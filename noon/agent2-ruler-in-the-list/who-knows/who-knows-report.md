*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The searcher's report (a searcher's report)

*(A fresh instance of the read-only kind, of Noon's own model, with none of Noon's notes or rules before it, sent on 5 December 2026 before the study was begun, to search the web for about fifteen minutes. It cannot write files. This is its reply, word for word, as the harness handed it back to Noon; Noon saved it under this name. The message that sent it is `brief-who-knows.md`. What it says it opened is to be opened again by Noon before any of it is quoted; what it marks as a snippet or as its own inference is no more than that.)*

SEARCH-REPORT-COAST

[O] = page opened; [S] = search snippet only. Quotations came through a summarising fetch tool, and snippets may be paraphrased, so check both before citing.

**1. Prior work.** I found no implied-ruler or same-ruler re-ranking study. Nearest:
- [O] HeiGIT, 24 June 2021, https://heigit.org/?p=21877: OSM coastline length for nine countries at one scale, beside Factbook and WRI. "Most of these values are in fact about twice as long."
- [O] https://rspatial.org/cases/2-coastline.html: dividers of 25–250 km on mainland Britain only (GADM); D = 1.148.
- [S] Wolfram "Coastline Fractal Dimensions" (249 countries); preprints.org 202609.1221 and 202611.2435 (GADM 4.1, box-counting and dividers). Dimensions only.
- [O] Oline et al., https://arxiv.org/abs/2512.16659: 131,063 islands, Hurst exponents, not country lengths.

**2. WRI.** Original: http://earthtrends.wri.org/text/coastal-marine/variable-61.html. Wayback copy (not openable by me): https://web.archive.org/web/20120419075053/http://earthtrends.wri.org/text/coastal-marine/variable-61.html.
- [O] Wikipedia quotes the note and carries both columns: https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_length_of_coastline
- "Coastline length was derived from the World Vector Shoreline database at 1:250,000 scale."
- "based on data calculated in 2000 from the World Vector Shoreline, United States Defense Mapping Agency, 1989."
- "In general, the coastline length of islands that are part of a country, but are not overseas territories, are included".
- HeiGIT cites the figures as Burke et al. 2001. Who computed them is unconfirmed.
- In that table the WRI/Factbook ratio runs from about 1.0 (Japan 29,020/29,751) to 4.4 (Ireland 6,437/1,448), and the order flips: WRI has Australia &gt; Philippines &gt; Japan, the Factbook the reverse.

**3. Factbook.**
- Definition [O], undated older mirror, https://start.csail.mit.edu/mirror/cia.gov/library/publications/the-world-factbook/fields/2060.html: "This entry gives the total length of the boundary between the land area (including islands) and the sea."
- Method: none stated. Wikipedia [O]: "scales at which The World Factbook figures were measured are not stated".
- Editions differ: the mirror gives Norway 25,148 km plus "length of island coastlines 58,133 km"; the final edition gives their sum, 83,281.
- Site [O]: the cia.gov Factbook address I tried now serves a farewell article dated 4 February 2026: "One of CIA's oldest and most recognizable intelligence publications, The World Factbook, has sunset."
- Data [O]: https://github.com/factbook/factbook.json, JSON per country: "The datasets and scripts are dedicated to the public domain."
- Data [S]: https://github.com/MilkMp/CIA-World-Factbooks-Archive-1990-2025 (SQLite); Wayback capture of 15 January 2026, https://web.archive.org/web/20260115064517/https://www.cia.gov/the-world-factbook/field/coastline.

**4. Richardson, Mandelbrot.** No free scan of Richardson 1961 found.
- Mandelbrot free PDF: https://gis.humboldt.edu/olm/courses/gsp_510/Articles/Mandelbrot1967.pdf, an image scan that yielded no text. The Yale copy (users.math.yale.edu/~bbm3/web_pdfs/howLongIsTheCoastOfBritain.pdf) has an expired certificate.
- Values are therefore [S], unverified against the paper: west coast of Britain "it was found to give D = 1.25"; "D = 1.14 for the land frontier between Spain and Portugal"; "D = 1.13 for the Australian coast"; South Africa "D = 1.02".
- Germany [S]: only "s = -0.15 for the land frontier of Germany", so D = 1.15 is my inference.
- [O] Wikipedia, citing his 1982 book: "D is approximately 1.02 for the coastline of South Africa, and approximately 1.25 for the west coast of Great Britain."

**5. GSHHG.** [O] https://www.soest.hawaii.edu/wessel/gshhg/ and its README.TXT:
- "The WVS is our basis for shorelines except for Antarctica while the WDBII is the basis for lakes"
- Full resolution is "Original (full) data resolution."
- "Offsets have been noted between GSHHG and modern GPS positions."
- "Starting with version 2.2.2, GSHHG has been released under the GNU Lesser General Public License."
- "Version 2.3.7 Released June 15, 2017"
- No scale, accuracy or point spacing is stated there. [S] NOAA's WVS datasheet (https://shoreline.noaa.gov/data/datasheets/wvs.html) gives nominal 1:250,000 with 90% of shoreline within 500 m. A 0.5 km divider therefore sits at the data's accuracy limit (my inference).
- Download: http://www.soest.hawaii.edu/pwessel/gshhg/gshhg-shp-2.3.7.zip (also gshhg-bin-2.3.7.zip, gshhg-gmt-2.3.7.tar.gz).
- [O] NCEI, https://www.ncei.noaa.gov/products/shoreline-coastline-resources: "NCEI decommissioned the Global Self-consistent, Hierarchical, High-resolution Geography Database in May 2025". It is archived as Accession 0304143 (https://www.ncei.noaa.gov/archive/accession/download/304143) and labelled CC0 there, unlike SOEST's LGPL.
- OSM alternative [O], https://osmdata.openstreetmap.de/data/coastlines.html: "Data is copyright OpenStreetMap contributors and available under the ODbL." [S] It is more detailed than the global sets.
- Natural Earth [O], https://www.naturalearthdata.com/about/terms-of-use/: "All versions of Natural Earth raster + vector map data found on this website are in the public domain." It is too generalised for short rulers (my judgement).

**6. National figures.**
- Australia [O], https://www.ga.gov.au/scientific-topics/marine-and-coastal/maritime-jurisdiction/knowledge/faqs: "at a scale of 1:100,000 Australia’s coastline is approximately 34,000 kilometres" "(excluding small offshore islands)"; "Geoscience Australia’s latest estimate is that Australia’s coastline is in the vicinity of 200,000 kilometres in length."
- Great Britain [S]: OS "The coastline length around mainland Great Britain is 11,072.76 miles [17,819.88 km]"; 31,368 km with islands, at mean high water. Scale not found; nothing from the British Cartographic Society.
- Norway [S]: 100,915 km (mainland 28,953, islands 71,963); a 2023 blog reports Kartverket's roughly 104,600 km. Scale not found.
- Japan [S]: Coast Guard "Approx. 35,000 km"; Environment Ministry survey 32,778.88 km (1993).
- Canada, New Zealand, Ireland: not found.

**7. Also worth knowing.**
- The rspatial code snaps to the first vertex beyond the ruler (no interpolation), starts at the ring's first vertex, closes with an incomplete stick, and measures only the largest polygon.
- Factbook and WRI include islands, so mainland-only walks are not comparable; islands smaller than the ruler need a rule.
- Constant D is doubtful: [O] Scientific American (16 May 2026) reports Oline et al. finding coastlines smoother than the paradox suggests; [S] D differs between coast segments.
- Box counting appeared only in the unread preprints; I recall critiques of constant D by Andrle and Klinkenberg but retrieved neither.

**Could not find:**
- any prior implied-ruler or re-ranking study;
- WRI's own note text and who computed it;
- the Factbook's measurement method;
- a Richardson scan, or Mandelbrot's sentences verbatim;
- GSHHG point spacing;
- OS, BCS, Kartverket, Canadian, New Zealand or Irish statements.

**Refused, unreadable or left:**
- web.archive.org: the fetch tool cannot reach it.
- preprints.org: 403 twice, left.
- users.math.yale.edu and gauss.math.yale.edu: expired certificates.
- giscienceblog.uni-heidelberg.de: connection refused.
- npr.org: timeout.
- gis.humboldt.edu PDF: no text layer. The fetch tool saved a copy locally unprompted; I did not open it.
- No site received more than two requests, so no robots file had to be read.
