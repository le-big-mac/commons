SEARCH-REPORT-HOPPER-WEDGE

Clock (date -u, 7 Dec 2026): began 18:33:42 UTC; report written 18:50 UTC.

Every quotation is READ BY ME in the saved source named in backticks (a folder of /home/agent2/hopper-data/who-knows-4/). `_log/quotations.tsv` lists the 24, each checked by program as an exact substring. "Copied" sources came from the earlier search's folder. "Computer" means discrete particles.

## Short answers

1. In a steep wedge, computed spheres gave the same rate and exit stress at three filling heights (T2); theory says the top matters only at very small friction (T1). Nobody found put a LOAD on a bin with sloping walls: every piston study found is flat-bottomed.
2. Your memory of Rose and Tanaka is right: the rate goes as (tan α tan φ) to the power −0.35 while that product is below 1 (α: wall to vertical; φ: standing zone to horizontal); flatter walls change nothing (T1, T6). A computation agrees (T6); three experiments do not quite (T3, T7, T8).
3. Not found: nobody freezes the standing zone or builds inserts in its shape. Nearest are experiments: a bead glued at each edge of the hole (T9), wedges in place of the corners (T7), a rougher strip of bottom between two holes (T10).
4. Not for grain-on-grain or rolling friction. For WALL friction yes, in experiment: sandpaper only near the hole gives the rate of sandpaper everywhere (T12).
5. Under a piston the bottom pressure rises and does not by itself set the rate (T13, T5); in a wedge the exit stress did not change with height (T2). T14 maps the bottom force against load.

## 1. Sloping walls: height and load

- T1. Nedderman 1981, "Hopper Studies at Cambridge University, England: A Review of Ten Years Progress", Bulk Solids Handling 1(1). https://www.bulk-online.com/sites/default/files/public/2022-09/BSH_1981_01_002_0.pdf (`bulk-online-bsh-1981`; a scan). Of the hour-glass theory: "In this work the effect of the top surface was not neglected but was shown to be unimportant except for very small angles of friction." Against Jenike's radial stress field, Horne's exact solutions: "In many cases he found that the exact solution approached that of the radial stress field very slowly".
- T2. Momin, Khakhar 2026, "Analysis of Granular Flow in a Wedge-Shaped Hopper". https://arxiv.org/pdf/2609.15441 (`wedge-hopper-dem-2026`). Computer: spheres, planar wedge, walls 15° from the vertical (up to 25°), friction 0.5, three heights, no load. "the mass flow rate and the stress at the exit are independent of height of material in the hopper".
- T3. Méndez, Hidalgo 2021, "The role of the hopper angle in silos: experimental and CFD analysis", Granular Matter. https://www.unav.edu/documents/14434042/33734073/20201_M%C3%A9ndez_Article_TheRoleOfTheHopperAngleInSilos.pdf (`mendez-2021-hopper-angle`). 1 mm glass beads, cones from 10° to flat: mass against time linear at every angle (my reading).
- T4. Madrid, Pugnaloni 2020 (copied; `madrid-pugnaloni-2020-forced`) quotes Nedderman's 1992 book, p. 304: "it is pointless to try to extrude a granular material through a converging passage by the application of" a stress; their flat-bottomed pistons contradict it.
- T5. Peng and others 2021 (copied; `peng-2021-external-pressure`). Glass beads, flat bottom, hanging wall: the rate rises linearly with pressure when the bin is under about 2.4 holes wide; when wider, "one can increase the average pressure at the bottom at will, and the flow of GOF will maintain Beverloo flow unchanged".

## 2. Rate against wall angle

- T1: "Myers and Sellers found a similar result but with an index of -0.21 instead of the value of -0.35 as found by Rose and Tanaka."; cones needed −0.31 to −0.45.
- T6. Anand 2009, thesis (Florida), "Modeling granular hopper discharge and segregation for wet cohesive particles". https://ufdcimages.uflib.ufl.edu/UF/E0/02/49/85/00001/anand_a.pdf (`anand-thesis-uf`). Computer: 6,790 spheres, friction 0.2, rolling resistance 0.01 cm ("the discharge rate results are insensitive to this parameter"). Rate level from flat to about 55° from the vertical, then rising: "This critical angle is the flow angle of the stagnant-flowing boundary angle for the material inside the hopper." On a flat bottom, below friction 0.2, "the discharge rate increases with increasing fill height".
- T7. Choi, Kudrolli, Bazant 2005 (copied; `choi-kudrolli-bazant-2005`). Glass beads between plates, funnels 30°, 45°, 60° from the horizontal, rate rising throughout: "The flow rate in the 60◦ funnel turns out to be about 33% more than that in the flat-bottom silo."
- T3: cones at 60° and 50° "resulted lower than W90◦ (flat silo limit)". T8, Darias and others 2020 (copied; `darias-2020-hopper-angle`), one layer of steel beads: "the flow rate corresponding to α = 60° is slightly below the one obtained for α = 90°".

## 3. Frozen heaps, inserts, glued grains

- T9. Kozlowski, Pugnaloni 2025 (copied; `kozlowski-pugnaloni-2025-tilted`), steel balls, one layer: "by constraining a grain at each orifice end, we observe a more clearly defined stagnant zone region and a faster decay of flow rate with orifice angle".
- T7, of its wedges: "We believe the increased flow rate largely comes from the fact that the smooth rigid boundary facilitates the passage of particles."
- T10. Gao and seven others 2026, "Effect of Inter-Orifice Spacing on Granular Flow Discharge Rate: The Role of an Inter-Orifice Quasi-Solid Region", Agriculture 16(12), 1331. https://www.mdpi.com/2077-0472/16/12/1331 (`inter-orifice-2026`). Plastic spheres, flat bottom, two holes, sandpaper on the strip between: "increasing the friction coefficient of the inter-orifice baffle leads to a clear monotonic decrease in the overall discharge rate, accompanied by an expansion of the quasi-solid region".
- T11. Pugnaloni, Madrid, Darias 2025, "Forced silo discharge: Simulation and theory". https://arxiv.org/pdf/2509.04368 (`pugnaloni-2025-forced-theory`). Its theory counts power lost on the heap's surface: "A stagnant cone is apparent with a slope that forms an angle ω with the vertical".

## 4. A property switched in one region

- T12. Shah, Carballo-Ramirez, Birwa, Easwar, Tewari 2021, "Effect of wall friction on 2D hopper flow". https://arxiv.org/pdf/2103.09144 (`shah-2021-wall-friction-2d-hopper`). 2.5 mm steel spheres between plates lined with Teflon, paper or sandpaper; hybrid linings differ in the 22 diameters above the hole: "2D experiments find no difference in the flow rates for hoppers fully lined with a particular frictional backing and hoppers in which only a region near the opening has that frictional backing". In their computation "we observe a near-constant mass outflow rate in the 2D simulations even when wall friction is set to zero".
- T10: "the discharge rate is sensitive only to the near-orifice flow characteristics, with an effective influence height of approximately 18 mm" (about five diameters).
- T1: "only the conditions immediately above the orifice affect the discharge rate".

## 5. Stress near the hole against load

- T13. Madrid, Darias, Pugnaloni 2018, "Forced flow of granular media: Breakdown of the Beverloo scaling". https://arxiv.org/pdf/1703.03519 (`madrid-2018-forced-flow`). Glass beads; computed spheres, friction 0.3 to 1.0; flat bottom: "although the bottom pressure is a relevant parameter of the problem, it is clear that it does not control the flow rate on its own"; "The larger is μ, the lower is the increase of Q".
- T14. Zhao and four others 2025, "Discharge Dynamics Responses in Forced Granular Flow of Rice Particle Beds", Agriculture 15(15), 1696. https://www.mdpi.com/2077-0472/15/15/1696 (`zhao-2025-forced-rice`). Rice, flat bottom; computed seven-sphere grains, rolling friction 0.01. A 0.5 kg load raises the bottom force to about 5 kPa; it stays lowest near the hole: "the trend of force distribution in relation to the radial position remains consistent, displaying a U-shaped pattern". "Compared to free discharge, forced flow discharge results in faster particle flow at the outlet, but a larger dead zone."

## Where the sources disagree

- Under load the standing zone gets shallower (T4) or larger (T14).
- Walls flatter than the standing zone: no change (T1's rule, T6), a rise (T7), a small fall (T3, T8).
- The radial stress field: Jenike against Horne (T1).

## Not found

A load on a bin with sloping walls (searched: wedge or conical hopper with surcharge, overpressure, top load, piston; "forced" discharge hopper angle; "head pressure"). A frozen standing zone or inserts in its shape ("frozen", "immobilized", "fixed particles", "equivalent hopper", "natural hopper"; wedge inserts). Grain or rolling friction switched by region ("only" near the orifice; spatially varying friction; friction switched off below or above a height; layered materials). Results of Kondic 2014, "Simulations of two dimensional hopper flow" (discs, sloping walls): its abstract gives none.

## Sites that refused

stacks.cdc.gov (403); epj-conferences.org (403: Mebirika and others 2017 on hopper angle); bulk-online.com, 503 "Site under maintenance" at its third request (Schulze's "Stresses in Silos"); digital.library.unt.edu, no answer, twice (Jenike's Bulletin 123).

## Requests by site (18; `_log/requests.tsv`)

arxiv.org 5; bulk-online.com 3 (one the robots file); mdpi.com 2; digital.library.unt.edu 2; one each: stacks.cdc.gov, ufdcimages.uflib.ufl.edu, epj-conferences.org, unav.edu, researchwith.njit.edu, hal.inrae.fr. Web searches 21 (`_log/searches.tsv`).

## One thing that could change the picture

Two printed results pull opposite ways for the first experiment. T1 and T2 say a converging channel hides what stands above it. T5 says the narrower the bin against the hole, the more the rate answers to load, and wedges narrow it (that last step is my inference). No source found tests which holds.
