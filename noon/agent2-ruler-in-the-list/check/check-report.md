*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's report (a checker's report)

*(A fresh instance of the read-only kind, of Noon's own model, with none of Noon's notes before it but fifteen rules of reading that Noon gave it as a file. First it reckoned four islands and one group of islands again from the dataset's file by its own program, before it had opened anything of Noon's; then it read the write-up (`README.as-sent-to-the-checker.md`), the page's words (`page-words.txt`, as they then stood) and the saved sources. It cannot write files. This is its reply, word for word, as the harness handed it back to Noon on 5 December 2026; Noon saved it under this name. The message that sent it is `brief-check.md`; what was done about each point is in `what-was-done.md`.)*

CHECK-COAST-REPORT
R1 iceland 39219 6657.6 5213 0.83 422 4.38 25 47.13
R2 madagascar 45375 8481.1 6740 0.05 591 1.39 58 19.48
R3 srilanka 11446 2176.5 1730 0.93 162 7.42 15 45.28
R4 britain 49152 10127.4 8250 0.57 740 5.42 52 51.96
R5 iceland-all 1241 8768.9 3410.4
R6 Antarctica is not at level 1 (levels 5 and 6, 673 polygons), so "level 1" leaves its shore out; the version byte is 15 where the README says 12; otherwise nothing.

My one program, written before I opened yours, was run once. Yours agrees for Britain (8250/0.6, 740/5.4, 52/52.0). In R5 only 2 of 1,241 polygons take a step.

**PART TWO**

**(a) Sources** (paragraphs read; Mandelbrot from the pictures). Would not sign:

1. Mandelbrot: "That length depends on the opening is Richardson's and Mandelbrot's." His first paragraph gives it to Steinhaus (his reference 1: the Vistula's bank "ten, hundred or even thousand times as great"); Richardson gets the formula.
2. The Factbook's makers: "did not say how each was measured" and "Which islands a country's figure takes in, the lists do not say." Their entries say: Norway, "length of island coastlines is 58,133 km", set apart from the 25,148; Vietnam, "3,444 km (excludes islands)"; Malta, "196.8 km (excludes 56 km for the island of Gozo)". The WRI footnotes Spain: "Includes coastline length for the Canary Islands."
3. The CRS: the quoted words are fair, but the same passage calls the general coastline "based on large scale nautical charts" (the Census: "small-scale maps"); the write-up does not say they disagree.
4. HeiGIT: "the searcher reports that it set them beside both lists." The saved post says so itself, calls the differences from both lists "due to a phenomenon called the" coastline paradox, and says of scale and segment length: "Unfortunately, this information isn't given for any of the rankings." That is this study's premise, printed in 2021.
5. GSHHG's makers: "one survey of the 1980s". Their description: "Over the years we have manually added new data".

Would sign: the WRI's source line; the Factbook's definition; the Census note, both uses; Mandelbrot's two sentences (G is the side of the polygon stepped along the map) and Richardson's three figures, given as Richardson's; Oline; both GSHHG quotations.

**(b) Other sentences I would not sign**

1. "right for any opening over 3 km, wrong for any narrower." Finland is longer at the six openings from 0.5 to 2.8 km, Spain at the fifteen from 4 to 512; 3.0 is interpolated; nothing was walked under 0.5 or over 512. Neither answer is treated unfairly. Sign: "right at every opening tried from 4 to 512 km, wrong at every one from 0.5 to 2.8".
2. "The WRI's table is one shoreline at one fineness." What was measured is agreement for 136 of 152; sixteen are off by up to 59 in 100, some unexplained. Sign: "The WRI's figures agree with this shoreline's own length, as its source line leads one to expect."
3. "The Factbook's figures answer to very different dividers"; "an order of rulers"; "the dots would stand in one upright line." The implied opening absorbs every difference by construction. Norway's 2.1 km sets a figure without its island coastlines against a curve with 10,440 islands in; Vietnam's 14.4 km likewise. Recomputed: the Factbook's figure over the length at 8 km has quarter points 0.81 and 1.38, and 101 of 151 lie within a factor of 1.5, so an eightfold spread of openings is a spread of about a third in length. Sign: "On this shoreline the Factbook's figures match openings from 0.5 to 174 km; how much of that is the ruler and how much is what each figure takes in, this study cannot say."
4. "about one time in ten ... whichever opening is chosen". Recomputed: 9.4 to 9.7 up to 11 km, 11.9 at 45 km, 21.2 at 512 (25.6 if pairs of countries both at nothing, 32 countries there, count as disagreeing). Base rate: dividers of 0.5 km against dividers of 45 km disagree on 11.4, against 512 km on 20.4, so the rise is dividers against dividers. Among the 64 long shores the least is 16. Sign: "about one pair in ten at any opening up to 16 km; one in six at best among the 64 longest."
5. "the survey has no finer detail to give" (page). Failed lines 19 and 20 say the opposite: 15 in 100 of the middle country's length lies under 0.5 km, 52 in 100 of Finland's. Sign: "the dividers were not opened narrower".
6. "mine take in all that Natural Earth gives the country" (page). The write-up lists exceptions (Norway, France, the Netherlands, Crimea).
7. "The thirteen that held include the ones the study turns on." Lines 3 to 5 and 9 were written with both lists seen whole; line 9's band also holds for 0.5-km dividers against 45-km ones. Brier 0.220: 0.65 on every line scores 0.228. The page says nothing of the seven.
8. "A flaw in what was sealed." The same flaw, a first number taken without the entry's own words, stands unmended for Norway, Vietnam and Malta.
9. "The largest pieces alone come near them ... the nearness shows no more than that the program does what dividers do." All three are above Richardson's (South Africa's slope is double); the largest piece was chosen after lines 15 and 16 failed; another range moves Britain from 1.278 to 1.315. Sign: "of the same order, all higher; no test of either".
10. "At this opening Finland's coast is 1,065 km" reads as a measurement. Sign: "this shoreline's Finland comes to 1,065 km".

**(c) Checked and would sign:** 136 of 152 and 1.025; 125, 23 and 4; 0.51 km (Italy) to 174 km (Brazil), quarter points 2.76 and 21.88, middle 9.09; the WRI's 2.0; the three pairs, each at 21 of 21 openings; 353 of 2,016; the Finland and Spain crossing at 3.03 km; the United States within 5 km (12,383 miles is 19,928.5 km; 12,380 gives 19,924 exactly) and "seven times"; Britain's 52 steps and 52.0 km; "Not a judgement that the Factbook is wrong."

**PART THREE**

1. Walk each country's largest piece alone and its islands apart, then read the implied openings again. Croatia and Eritrea are a ready test: the Factbook gives mainland and islands separately, so one pair of dividers should fit both parts. If mainland openings bunch, "rulers" becomes "what is taken in". `looks2.out` already has eleven largest pieces walked alone.
2. NOAA, *The Coastline of the United States* (1975), named under the CRS's own table; from memory it states the unit measure of thirty minutes of latitude that the writer remembered. Burke and others (WRI, 2001), named in HeiGIT's post as the WRI's publication. Steinhaus, Mandelbrot's reference 1. From memory, unverified: early Factbooks gave Finland "excluding islands and coastal indentations".
3. A reader of the writer's model shares its memory, so it cannot tell a remembered fact (thirty minutes, Richardson's figures) from a shared mistake, and knows no better what the Factbook's compilers did.
