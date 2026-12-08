*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCH-REPORT-REENTRY

Written 8 December 2026. Quotation lines: `Qn | folder | words`, the words an exact run of characters in `/home/agent2/reentry-data/who-knows/<folder>/text.txt`. No flight's peak is here (see peaks.md). Sections 1 to 5 hold no figure in g; section 6, the last, holds two THEORY figures.

## 1. What I searched
35 questions to the search tool. Requests by `research-script/1.0`: ntrs.nasa.gov 16; www.nasa.gov 3 (and 1 by a redirect from a dead link at historycollection.jsc.nasa.gov); en.wikipedia.org 4; archive.org 4; science.nasa.gov, www.faa.gov, www.cbsnews.com 1 each; ssdl1.gatech.edu 1 (404); spaceflightnow.com 1 (403, left). Robots files read first for nasa.gov, Wikipedia, the Archive (`_robots/`); the log is `_log/requests.tsv`.
Text: PDFs by pdftotext; text.txt has one line per page, line-end hyphens joined, runs of spaces made one. For six sources the rows of `pdftotext -layout` follow below a marker line, for the tables. Web pages by a tag-stripper (`_tools/`). Old reports' text layers are poor; quotations keep the misreadings. Four table pages I read on pictures (`_looks/`).

## 2. The plain answer
Speed at entry and steepness of the path decide the greatest deceleration; mass, size and shape decide only the height at which it comes.
Q1 | allen-eggers-naca-rm-a53d28-1953 | is determined only by entry speed and flight-path angle, provided this deceleration occurs before impact.
Q2 | allen-eggers-naca-report-1381 | One of the most interesting features of the flight of such a missile is that the maximum deceleration is independent of physical characteristics (such as mass, size, and drag coefficient of the missile), being dependent only on the entry speed and flight-path angle (see eq. (17)).
Q3 | chapman-naca-tn-4276 | Maximum deceleration during entry into an exponential atmosphere from a decaying orbit does not depend on the vehicle weight, shape, or dimensions; it occurs at a velocity of about 0.4 of orbital velocity, and is much less for lift-drag ratios as small as a few tenths than for a lift - drag ratio of zero .
Q4 | faa-returning-from-space | Note that, regardless of shape, all the vehicles experience the same maximum deceleration but at different altitudes.
Q5 | faa-returning-from-space | In Figure 4.1.7-12, we show that the steeper the re-entry angle the more severe the peak deceleration.
The atmosphere enters through the rate at which its density falls with height (the textbook's formula: speed squared times that rate times the sine of the angle, over 2e).

## 3. Against it, and where it stops
Heavy bodies that reach the ground first (Allen and Eggers):
Q6 | allen-eggers-naca-rm-a53d28-1953 | so the maximum deceleration in flight, which occurs just before impact at sea level, is less than that calculated by equation (17) and is dependent on the body characteristics as well as the entry speed and flight-path angle (see eq. (21)).
An atmosphere that is not evenly exponential: the fit must be made where the braking is; Chapman's peak for one case lies within 6 percent of a machine calculation in the ARDC model atmosphere ("ARne" in the text layer):
Q7 | allen-eggers-naca-rm-a53d28-1953 | the constants should clearly be so chosen as to give accurate values of the density over the range of altitudes for which the deceleration is large.
Q8 | chapman-naca-tn-4276 | This small difference in maximum deceleration is believed due primaril y to the departure of the ARne atmosphere in certain altitude regions from the idealized exponential atmosphere
Flat paths, where gravity and the planet's curve count: the simple answer is for steep ones, fails below a few degrees (Q10's degree signs came out as 0: I read "4° or 5°"), and at zero angle the peak goes to a floor, not to zero (section 6):
Q9 | chapman-naca-tn-4276 | In the case of ballistic - type entry without lift at sufficiently steep angles that the gravity and centrif ugal forces can be disregarded, the analysis of Allen and Eggers (ref. 1) provides such e~uations .
Q10 | chapman-naca-tn-4276 | This theory for Ui = 1 can be u sed for descent angl es greater than about 4 0 or 50 .
Lift: Q3 in theory. In flight, two "ballistic" Mars landers carried a little lift, one way and the other:
Q11 | phoenix-edl-performance-desai | This lifting trajectory is also consistent with producing the reconstructed shallower flight-path angle (shown in Fig. 3), as well as the later time and lower peak deceleration experienced during the entry.
Q12 | insight-edl-reconstruction-karlgaard | The combination of low density and the direction of the aerodynamic lift are deemed to be the factors that most likely causes the high deceleration
Meteors: Öpik's first class, the small ones, are no body of fixed mass:
Q13 | opik-physics-of-meteor-flight-1958 | the meteor disintegrates before noticeably decelerating.

## 4. Who was first
As far as I can tell, Allen and Eggers, 1953; their memorandum was restricted at first and printed openly in 1957 and 1958.
Q14 | allen-eggers-naca-rm-a53d28-1953 | Moffett Field, Calif., Apr. 28, 1953
In 1958 Chapman credits them for the ballistic case (Q9); his references name Sänger (1933, 1944) for gliding and Gazley (RAND, 1956, 1957) for decaying orbits, and nothing from meteor physics. Öpik's book of 1958 has a section "Deceleration" with the law of drag; a search of its text for "maxim..." beside "decelerat..." and for "independent of the mass, size, radius" found nothing.

## 5. Not found
- Whether meteor physics said it before 1953: not settled. Not read: Öpik's papers of the 1930s, Hoppe, Whipple, Soviet work; Gazley's RAND paper P-955 (my search did not find it online).
- NASA TR R-11 (I used TN 4276, its first printing) and NACA TN 4047 were not fetched.
- Putnam and Braun (2015) on the limits of the Allen-Eggers solution: the address gave 404. A search summary, not a saved source, puts their limit at Earth near 7 degrees.
- Textbooks of entry flight (Vinh, Loh, Regan): not open; the FAA's chapter stands for them.
- Flights not got: Part C of conditions.md.

## 6. Theory figures in g (general results, no flight's)
Chapman's floor for an entry without lift from a decaying orbit, any mass, size or shape, beside Gazley's earlier figure:
Q15 | chapman-naca-tn-4276 | For the earth (ffr = 30) he obtains a maximum of 9 . 6 g at u = 0 . 54, whe reas the present analysis, which does not make any assumpt i ons about the u(~) relationship , yields 8 . 3 g at u = 0 .43.

## Sources saved (folders under /home/agent2/reentry-data/who-knows/; each has source.txt with its address)
Theory: allen-eggers-naca-rm-a53d28-1953 (NTRS 20050019430); allen-eggers-naca-report-1381 (NTRS 19930091020); chapman-naca-tn-4276 (NTRS 19930085059); faa-returning-from-space (www.faa.gov, chapter 4.1.7); opik-physics-of-meteor-flight-1958 (archive.org, dli.ernet.176850).
Flights (addresses at the end of conditions.md): entry-vehicles-quick-reference-v4-1; mercury-redstone-project-tm-x-53107; this-new-ocean-sp-4201; fire-ii-flight-parameters-tn-d-3569; genesis-entry-reconstruction-desai; stardust-entry-reconstruction-desai-qualls; hayabusa-reentry-trajectory-cassell; osiris-rex-src-flight-mechanics-williams; pathfinder-entry-navigation-braun; mer-edl-trajectory-desai-knocke; phoenix-edl-performance-desai; insight-edl-reconstruction-karlgaard; huygens-trajectory-reconstruction-striepe; galileo-probe-nasa-science-page; mir-hardware-heritage-rp-1357; wikipedia-vostok-1; wikipedia-soyuz-7k-t-no-39; soyuz-ms-10-abort-cbs-news.
Saved, not quoted: mercury-project-summary-sp-45 (261 MB; its tables did not survive in the text layer; it can go); wikipedia-soyuz-tma-11 (no figure).
One instance searched, read and wrote this; nobody checked it.
