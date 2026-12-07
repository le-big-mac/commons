*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCH-REPORT-HOPPER

Clock (date -u): began Mon 7 Dec 2026 01:05:52 UTC; ended 01:32:44 UTC.

HOW TO CHECK. Saved sources are in /home/agent2/hopper-data/who-knows/. There `_log/quotations.tsv` names the file of each numbered quotation (35, numbered Q1 to Q41 with gaps) and `_log/requests.tsv` lists every request. Every numbered quotation is READ BY ME and was matched to its file by program after Unicode NFKC, curly quotes to straight, whitespace runs to one space; Q32 also needs a word broken at a line end rejoined. Others are marked SNIPPET (search fragment) or DIGEST (a tool's account). Nothing is REMEMBERED.

## Short answers

1. For hard, dry, frictional grains every source read says the rate does not depend on the filling until the filling is about one hole-width deep; water slows as it empties. Exceptions: fine beads in air surge slightly at the end; soft slippery grains run like a liquid.
2. The usual reason (walls carry the weight, so the pressure below saturates: Janssen) was tested in 2010, 2011 and 2021: the rate held while pressure changed. The other (free fall from an arch the size of the hole) was tested in 2015: no such arch as pictured.
3. Rate = C ρ √g (D − k d)^(5/2) in three dimensions, power 3/2 in two (Hagen 1852; Beverloo 1961); C 0.55 to 0.65; k from 1 to 3 according to the range fitted. For holes a few grains wide it over-predicts.
4. An arch stops the flow when the hole is a few grains wide; the number passed before a stop rises very steeply with width. One 3D study fits a width (4.94 grains) beyond which it never stops; a 2D study and a later 3D one say there is none.
5. Users name damp, air, grain size against the neck, and tilt. The one measurement of a real timer found gives whole run times only (3% apart between its two ways up).
6. Published programs use spring-dashpot or Hertz-Mindlin contacts with friction about 0.5, or rigid discs; bins 50 to 71 grains wide. They warn about bin width, soft low-friction grains, equal discs, and the time step.
7. No page was found where a visitor runs grain-level discs through a hole and changes its width or filling; only grid-rule "falling sand" pages.

## Sources

- S1 Huber-Burnand, "Lettre ... à M. le professeur Prévost, sur l'écoulement et la pression du sable", Annales de chimie et de physique 41 (1829) 159; English by T. S. Brown, J. Franklin Inst. 18(1), July 1836, p. 2 on. https://archive.org/details/s3id13208100 https://archive.org/details/sim_journal-of-the-franklin-institute_1836-07_18_1
- S2 Hagen 1852, in Tighe & Sperl, "Pressure and Motion of Dry Sand – Translation of Hagen's Paper from 1852", 2006. https://arxiv.org/abs/physics/0610201
- S3 Koivisto & Durian, "The sands of time run faster near the end", 2017. https://www.nature.com/articles/ncomms15551
- S4 Pongó et al., "Flow in an hourglass: particle friction and stiffness matter", 2021. https://doi.org/10.1088/1367-2630/abddf5
- S5 Sack & Pöschel, "Weight of an hourglass", 2017. https://people.math.harvard.edu/~knill/pedagogy/hourglass/paper.pdf
- S6 Mankoc et al., "The flow rate of granular materials through an orifice", 2007. https://doi.org/10.1007/s10035-007-0062-2
- S7 Aguirre et al., "Pressure independence of granular flow through an aperture", 2010. https://arxiv.org/abs/1005.2884
- S8 Perge, "Contraintes et débit lors de la vidange d'un silo de grains", Master's report, 2011. https://perso.ens-lyon.fr/jean-christophe.geminard/FILES/cperge2.pdf
- S9 Peng et al., "External pressure dependence of Granular Orifice Flow", 2021. https://arxiv.org/abs/2102.08123
- S10 Rubio-Largo et al., "Disentangling the Free-Fall Arch Paradox in Silo Discharge", 2015. https://doi.org/10.1103/PhysRevLett.114.238002
- S11 "Why are hourglasses filled with sand and not water?", University of Colorado Boulder, 2025. https://www.colorado.edu/mechanical/why-are-hourglasses-filled-sand-and-not-water
- S12 Sharma et al., "Gravity-driven flux of particles through apertures", 2025. https://arxiv.org/abs/2509.14415
- S13 Zuriguel et al., "Jamming during the discharge of granular matter from a silo", 2005. https://doi.org/10.1103/PhysRevE.71.051303
- S14 Janda et al., "Jamming and critical outlet size in the discharge of a two-dimensional silo", 2008. https://doi.org/10.1209/0295-5075/84/44002
- S15 Thomas & Durian, "Fraction of clogging configurations sampled by granular hopper flow", 2015. https://arxiv.org/abs/1410.0933
- S16 Orzel, "The Test(ing) of Time: The Surprisingly Good Hourglass", 2012. https://scienceblogs.com/principles/2012/01/02/the-testing-of-time-the-surpri
- S17 Harbord, Glossary of Navigation, 1863, under "Log". https://archive.org/details/glossaryofnaviga00harbuoft
- S18 Jennings, "Description of a Mercurial Log-Glass" (1820), Phil. Mag. 57 (1821) 300. https://archive.org/details/s2id13416300
- S20 "The Ticking of the Hourglass", A Moment of Science, 2019. https://www.ipm.org/show/amomentofscience/2019-09-13/the-ticking-of-the-hourglass
- S21 Carlevaro, Kozlowski & Pugnaloni, "Flow rate in 2D silo discharge of binary granular mixtures", 2024. https://doi.org/10.3389/frsfm.2024.1340744

## 1. The thing itself

- Huber-Burnand 1829 [S1]; sifted sand, boxes 31 and 47 inches high, stop-watch, balance: the quantity "was absolutely the same, both by volume and weight, whatever the height of the sand in the box" (Q1), up to ten times the height.
- Hagen 1852 [S2]: "the height of the filling had no influence, as was already recognized by Huber-Burnand some time ago" (Q3).
- Koivisto & Durian 2017 [S3]; glass beads 0.5 and 1 mm, hole 6 mm: the rate "does not decrease as the filling height of the material in the upper chamber goes down, as it would for water" (Q4); yet "We also discover a small surge for grains in air (inset), for which we are aware of no precedents." (Q5).
- Where it ends. [S4]: "constant until near the end of the discharge when the shape of the bed surface (often having a form of a funnel) starts perturbing the outflow" (Q6). [S5]: not at "the very last moment when the filling height of the upper container is on the order of the diameter of the orifice" (Q7).
- Exception [S4]; hydrogel spheres (Young modulus about 40 kPa), low friction: "the flow rate becomes filling height dependent, it decreases during the discharge process" (Q8).

## 2. The reason given

- Oldest found, friction [S1, 1829]: "As to friction, far from being an obstacle, it is itself the direct cause of the regularity and uniformity of the movement" (Q9). He loaded the sand with 26 to 55 pounds of iron: "Whatever may be the pressure to which sand contained in a box is subjected, it does not influence in any manner, the quantity which flows out" (Q10); and showed that the walls carry the weight, 66 years before Janssen (1895).
- Free fall near the hole, Hagen 1852 [S2]: "the free fall of the sand starts on the surface of the paraboloid" (Q11). Named the free-fall arch by Brown & Richards in 1961, per [S10]; not read.
- The usual reason [S6, 2007]: "the pressure at the bottom of the silo saturates due to the Janssen effect and hence, the flow rate remains about constant" (Q12); popular [S11]: sand "creates force chains that transmit the load to the edges of an hourglass" (Q18).
- Tests. Aguirre et al. 2010 [S7]; 450 Plexiglas discs on a conveyor belt, gap up to 10 discs: "the flow-rate remains constant even if the pressure decreases during the discharge" (Q13). Belt-driven, not gravity. Perge 2011 [S8]; gravity silo, pressure measured 12 mm from the hole: "On en déduit donc que pression locale et débit sont décorrélés." (Q14). Peng et al. 2021 [S9]; 3 mm glass beads, silo wall hung free so that a top load reaches the base: "Janssen effect is not a determining factor of the constant rate of GOF, although it may contribute to shield the top load" (Q15); the rate rose with applied pressure by a slope that dies away as silo width over hole width grows (characteristic ratio about 2.4).
- The arch tested. Rubio-Largo et al. 2015 [S10]; 2D experiment (1 mm beads), 3D simulation (262,144 spheres): "by no means does this region meet the naive picture of an arch where particles lose all their kinetic energy and start to fall freely under gravity" (Q16).
- [S4]: "The mechanism leading to a constant discharge rate of a granular material is still the subject of active research." (Q17). A third account, a frictional yield stress alone (Staron, Lagrée & Popinet 2012, arXiv:1211.5916): SNIPPET only.

## 3. The law of the rate

- Earliest read, Hagen 1852 [S2]: "a nearly constant ratio was observed between the mass of sand and the 2.5th power of the reduced radius" (Q20). Fit: (r − 0.00893 inch)^(5/2); grain 0.0093 inch: "The radius reduction x for the discharge opening is found to be close to the diameter of a grain of sand." (Q21).
- Beverloo, Leniger & van de Velde 1961 (not open, not read): W = C ρ_b √g (D − k d)^(5/2). Later authors: C "was found to be in a range of 0.55 < C < 0.65 by Beverloo et al." (Q22, [S6]); k 1 to 2, 2.9 for sand [S6]; C about 0.58, k about 1.5 [S12].
- Two dimensions [S6]: the same "except for the exponent 5/2 which is now 3/2" (Q24).
- Small holes [S6]; beads of glass, lead, Delrin, R (hole over grain) from 2 to 100; 2D steel beads; 2D simulation: "Any value between k = 1 and k ≈ 3 can be obtained with our data simply by considering just a suitable range of R." (Q23). Their law: W = C' [1 − ½ exp(−b(R−1))] (R−1)^(5/2), b = 0.051; in 2D power 3/2, C' = 108, b = 0.23. [S12]: no flow below D/d about 3.

## 4. Stopping

- 3D, Zuriguel et al. 2005 [S13]; glass beads: mean avalanche = A/(Rc − R)^γ, Rc = 4.94 ± 0.03, γ = 6.9 ± 0.2; "Beyond this critical radius, no jamming can occur and the flow is never stopped." (Q26). Sizes: "for R = 4.31 it goes from 100 to 600 000" (Q27).
- 2D, Janda et al. 2008 [S14]; 1 mm steel beads between glass, silo 200 grains wide, D 1.53 to 5.63, about 3000 avalanches per width: the power law fits (Dc = 8.5 ± 0.1, γ = 12.7 ± 0.1) but so does exp(γ D²); "the existence of a critical diameter is not clear" (Q28). Their arch model says there is none.
- Thomas & Durian 2015 [S15]; glass beads, tilted hoppers, slits: mass before a clog grows as exp(C D³) in 3D, exp(C D²) in 2D; "there is no critical hole size beyond which the system is no longer susceptible to clogging" (Q29).
- To, Lai & Pak 2001; discs in a 2D hopper: "J(d) decreases from 1 to zero when d increases from 2 to 5" (SNIPPET; not read).

## 5. The hourglass

- Measured: Orzel 2012 [S16]; three-minute timer, phone stopwatch, 32 runs: "an average emptying time of 177.5+/-0.6 s" (Q31); one way up 174.7 ± 0.4 s, the other 180.3 ± 0.3 s; propped at a tilt it ran slower.
- Damp: Harbord 1863 [S17], of the ship's 28-second glass: "In damp weather the sand is often retarded and sometimes hangs altogether." (Q32). Jennings 1820 [S18]: sand is "liable to cohere, particularly in damp weather, and thus to impede and even stop the performance of the instrument" (Q33).
- Air and grain size [S20]: "if the size of the beads was less than a twelfth the diameter of the hourglass's neck the sand would start ticking" (Q35; the paper behind it not read).

## 6. Computer experiments

- 2D soft discs [S6]: linear repulsion, damping, Coulomb friction, 5,000 discs; "The flat silo is 50 grains diameter wide and the level reached by the grains is approximately twice that value" (Q36); leaving grains are put back on top; it matched their 2D experiment.
- 2D rigid discs [S21]: Box2D (no force law; friction 0.5, restitution 0.1), silo 180 by 71 grains, hole 16.9; rate "mostly independent of the height" (Q41); "the typical hexagonal order observed does not affect the flow rate significantly" (Q37).
- 2D clogging, Arévalo & Zuriguel 2016: k_n = 10^5 mg/d, friction 0.5, holes 2.5 to 5.0 grains (SNIPPET).
- 3D [S10]: spring-dashpot, k_n = 10^8 N/m, step 10^-6 s.
- Warnings: bin wider than 2.5 holes and than hole + 30 grains [S6]; [S4] "for the case of hard grains, polydispersity was necessary" (Q38); [S4] "The time steps were estimated to be less than tc /40, where tc is the contact time." (Q39); soft grains with friction 0.03 gave a rate falling with height [S4]; thousands of avalanches per width [S14].

## 7. For the public

- Dusty, https://github.com/blaisereyes/dusty: an hourglass that "uses a cellular automaton approach to simulate sand physics" (DIGEST); no width control mentioned.
- NetLogo "Sand", https://ccl.northwestern.edu/netlogo/models/Sand, runs in the browser: "This is a model of how sand particles interact with each other." (DIGEST); grid rules, no hole.
- Plain explanations: [S11]; https://faculty.college.emory.edu/sites/weeks/lab/clogging/index.html (clogging; films; code to download).

## Where the sources disagree

- Does pressure matter? No: [S7], [S8]. Only in narrow bins: [S9]. Yes for soft low-friction grains: [S4]. [S5], [S6], [S14] still give pressure as the reason.
- A width beyond which flow never stops? Yes: [S13]. Not clear, or no: [S14], [S15].
- k: 1 [S6]; 1.5 [S12]; about 2 in Hagen's fit [S2]; up to 3 by range [S6].

## Not found

- A browser page with discs through a hole and a width or filling control (searched: "hourglass simulation browser", "silo discharge clogging interactive simulation"; with matter.js, box2d, p5.js, NetLogo, github.io).
- A real sandglass's rate through its run ("sand timer flow rate measured mass versus time").
- A statement older than 1829: one archive.org full-text search ("hour-glass" sand "same quantity" "whatever" height "equal times") gave nothing relevant.
- Makers' own words on the neck's shape.
- Not read: Beverloo 1961; To 2001; Mills, Day & Parkes 1996; Balmer 1978; Wu et al. 1993; Staron 2012; Kondic 2014; Arévalo & Zuriguel 2016.

## Sites that refused

europhysicsnews.org (403); pubs.rsc.org (403); iop.org (404, an old link to Mills 1996). https://demonstrations.wolfram.com/FlowTimeInAnHourglass/ gave the fetch tool a title only.

## Requests by site

archive.org and its storage hosts 17 (9 searches; 4 text files, each followed at once by its redirect); arxiv.org 6 (robots first; 16 s apart); unav.edu 6 (robots first); 19 other sites one each, three of them by the fetch tool (named in `_log/requests.tsv`).

## One thing that could change the picture

[S4]: with soft grains and little friction the rate falls as the bin empties, like a liquid. A disc program with a soft spring and low or no friction may show no constant rate at all; in a bin only a few holes wide [S9] the load above matters too.

## Three things a newcomer to this would most likely get wrong

1. Giving the walls' saturated pressure as the reason. Tested [S7, S8, S9], it does not decide the rate; Huber-Burnand saw as much in 1829.
2. Taking k and a "never clogs" width as settled. k moves from 1 to 3 with the range fitted [S6]; the critical width is one fit among rivals [S14, S15].
3. Expecting any disc simulation to show a constant rate. It needs friction and stiffness, a bin 2.5 holes and 30 grains wider than the hole, a level well above the hole, and thousands of avalanches per width.
