*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCH-REPORT-HOPPER-LOAD

Clock (date -u), 7 Dec 2026: start 02:56:14 UTC, end 03:16:32 UTC.

Marks. Q1 to Q27 are exact quotations READ BY ME in saved files, A08, W20 and P22 as abstracts only (/home/agent2/hopper-data/who-knows-2/_log/quotations.tsv; `check-quotations.py` there finds 27 of 27). SNIPPET = a search fragment; nothing rests on it. No DIGEST was used. PDF text flattens exponents: "104" is 10^4, "103" is 10^3.

## Short answers

1. LOADED BINS. A piston on a tall column changes nothing; as the column shortens the rate climbs, in simulation towards the square root of the pressure (M18, P25). Others report a rate linear in pressure (Peng 2021), or a peak 20-30 in 100 above the usual rate (A08). There is no agreed law.
2. STIFFNESS. For sheared 2D discs the flow law stops depending on stiffness at k_n/P of 10^4 or more (dC05); a later study sees only a slight drift below about 10^3 (F17). Hydrogel grains run slower as the bin empties (W21); no silo-specific threshold was found.
3. ROLLING. Nothing read today tests rolling resistance against steadiness or load. Rolling friction moves the Beverloo constant (J24); shape changes the load-dependence both ways (W20, P22).
4. CONTINUUM. S12: a frictional yield stress keeps a low-pressure cavity over the outlet; their continuum bin still shows 1.4 to 3.9 in 100 of height dependence. The energy-balance theory (D20) gives a constant rate, then an early drop its simulations do not show.
5. 2D EMPTYING. Rigid discs, bin 90 wide filled to 90: "the discharge rate is constant", no figure for flatness, height not varied (S14). No rate-against-height curve for frictional 2D discs was read; the nearest candidate (Bhateja) is unread.

## Findings

### 1. Forced or loaded bins

**M18** (3D). Experiment: 1 mm glass beads, tube 40 mm, hole 15 mm, filled to 190 mm, overweights 130 g to 3630 g (my arithmetic: about 1 to 28 kPa). Simulation: spheres, LIGGGHTS, Hertz, Y = 70 MPa, restitution 0.95, friction 0.3 to 1.0, no rolling resistance mentioned, silo 24 to 40 d wide, filled above 7 widths.
- Q1 "for light overweights, Q(t) is constant during the initial part and then grows in the final stages of the discharge." Fig. 2's axis spans 3·10^4 to 1·10^5 grains per second.
- Q2 "although the bottom pressure is a relevant parameter of the problem, it is clear that it does not control the flow rate on its own": unforced runs at higher bottom pressure (wider silo, denser grains) kept the low rate.
- Q3 "Also unforced granular discharges seem to present a very subtle increase in flow rate at the very end of the discharge".
- Their reason, under forcing: Q4 "the collisions are unable to fully dissipate the energy input".

**P25** (3D). Same code and force law, friction 0.5, piston without wall friction, silo 30 d, hole 6 d, pistons 1.13 to 6.13 kg; P = 85 kPa in Figs. 4 to 6.
- Q5 "at the beginning of the discharge Q = Qfree and the forcing due to Mp does not matter."
- End of discharge: Q_end = χ·sqrt(ρ_b·P)·(D_o − kd)^3/D_s, χ ≈ 0.25; Q6 "This scaling works for Ds < 10Do and P > 10gρb Ds ." Fig. 2(b)'s axis reaches Q/Q_free = 3.5; Fig. 3's reaches 10.
- INTRODUCTION, on Peng 2021 [10] and Horabik 2022 [11] (rate steady in time, rising with load): Q7 "while in [10] the flow rate grows linearly with the pressure at the base, in [11] it increases with the square root."

**A08** (experiment; orifice plate hanging on a strain-gauged beam). The rate rises with the stress on the plate, peaks, falls, Q8 "then becomes independent of the normal stress on the orifice plate (Regime III)". Q9 "The maximum discharge rates, which are observed when choking just starts, exceed the asymptotic discharge rates by approximately 20-30%."

**W20** (superquadric DEM, cylindrical hopper). Spheres: rate increases with external pressure. Q10 "the external pressure has little effect on the flow rate of the cylindrical particles when the blockiness parameter is greater than 4."

**D13** (centrifuge to 20 g: cylinder and Hele-Shaw cell; low gravity: a monolayer): Q11 "the square root scaling of the gravity found by Beverloo is relevant". My remark: gravity raises drive and pressure together.

SNIPPET. Horabik and others 2022 (Powder Technol. 403, 117402; DEM spheres, a top layer of very dense grains): rate affected by mean bottom pressure. Bulsara, Zenz, Eckert 1964: rate as ΔP^0.5, but of AIR above the bed. Ewalt 1962 (thesis, shelled corn): head had no effect.

### 2. Stiffness

**dC05**: 2D discs, linear spring k_n, dashpot, Coulomb friction, k_t/k_n = 0.5, sizes ±20%, plane shear; κ = k_n/P.
- Q12 "for κ ≥ 104 , we have not observed any influence of the stiffness coefficient kn on the constitutive law."
- Q13 "For κ = 1000, we observe homogeneous shear states, whereas for κ = 40, the shear becomes localized".

**F17**: 2D discs 0.8 to 1.2 d, k_t = 0.5 k_n, S = k_n/P from 20 to 2·10^4. Of the quasi-static friction: Q14 "It also gently increases at small S, and saturates above S ≃ 103 (Fig. 1b)." The abstract: µ(I) only marginally affected by stiffness.

**W21** (experiment, quasi-2D cell, hydrogel spheres): Q15 "the flow rate for pure hydrogel decreases with decreasing filling height." With hard frictional grains mixed in, Q16 "for the sample with 10 % HF grains this trend has essentially vanished." Under 40 cm of bed (about 3 kPa), Q17 "this pressure can deform the soft particles at the orifice by roughly 10 % of their diameter."

For your spring, my arithmetic only (no wall support): κ is about 10^5/N under N layers of discs.

### 3. Rolling and shape

**P22** (narrow silo, experiment and DEM): spheres constant apart from transients; for aspect ratios 2 to 6.1, Q18 "we find a peculiar flow rate increase for larger orifices before the end of the discharge process."

**J24** (DEM, 1.1 mm grains, Hertz-Mindlin, rolling friction 0.01 to 0.7, orifice tester): Q19 "Cohesive energy density and rolling friction have the largest influence on the 𝐶 fitting term with sensitivity indices of 0.41 and 0.31 respectively." Nothing on steadiness or load.

SNIPPET: Peng 2021 (the first searcher has it): simulations need rolling friction to match the measured change of rate with top load.

### 4. Continuum

**S12**: 2D Navier-Stokes, µ(I) or constant friction, µ_s = 0.32, filling 1.5 to 4.5 widths; free-slip side walls changed nothing they discuss.
- Q20 "the initial flow rate has decreased of 1.4% halfway through the discharge." (filling 4.5)
- Q21 "a flow rate increase of 1.8% for H̄ = 2.5 and an increase of 3.9% for H̄ = 4.5 compared to the case of H̄ = 1.5."
- Why: Q22 "the discharge is affected by this local pressure condition and insensitive to the mean pressure in the silo."
- Condition, friction of about 0.3 or more: Q23 "decreasing the coefficient of friction leads to a dependence on the height of material remaining in the silo".

**D20**: work-energy theorem, µ(I) dissipation; 3D spheres. Constant for most of the discharge, but Q24 "the model predicts an early drop in the flow rate well before this is observed in the simulations."

SNIPPET. arXiv 2608.26460: local µ(I) and weakly non-local models give a rate independent of filling height.

### 5. Two dimensions, emptying

**S14**: contact dynamics, perfectly rigid discs, friction 0.5, restitution 0.5, bin 90 d or 180 d wide, filled to 90 d, holes 5.6 to 22.5 d. Q25 "For both discrete and continuum cases, the discharge rate is constant" (volume against time; no number). Q26 "The influence of the initial height of material stored in the silo was not investigated here."

**B07**, INTRODUCTION (rule from its reference [10]; z height of material, D orifice): the conditions for a constant rate Q27 "have been established: z > 2D and L > 2.5D."

SNIPPET. Bhateja (arXiv 1706.09582): see the last section. da Silva and others (arXiv 2512.03698, 3D): criterion h/D > 2. Hirshfeld, Radzyner, Rapaport 1997 (2D): grains fed back to the top, not emptying.

## Where the sources disagree

- A top load: nothing while the column is tall, then towards sqrt(P) (P25); linear (Peng, per Q7); sqrt(P) (Horabik, per Q7); rise, peak, fall, flat (A08); nothing (Huber-Burnand, Aguirre: first search).
- Whether bottom pressure is the cause: M18 says not on its own (Q2); W21 and A08 tie the rate to it.
- The rigid limit: 10^4 (dC05) against saturation near 10^3 (F17).

## Not found (words searched)

- A rate-against-height curve, frictional 2D discs emptying: "two-dimensional silo discs flow rate versus filling height".
- Rolling resistance against steadiness or load: "two-dimensional silo discs rolling resistance flow rate fluctuations".
- A stiffness threshold for silos: "hopper discharge rate DEM particle stiffness".
- The older engineering texts themselves (Nedderman 1982; Bulsara 1964; Ketchum): "surcharge", "independent of the head".
- A first search for Hirshfeld and Rapaport found nothing; one naming the title did, so that zero was the query's.

REMEMBERED, not found today: Newton, Dunham, Simpson (1945): rate as head to the power 0.04.

## Sites that refused or gave nothing

thermopedia.com (bot challenge); d.lib.msu.edu (403 challenge); ri.conicet.gov.ar (empty program shell, twice); link.springer.com (login redirect loop); doi.org to Elsevier (script redirect, not followed). The arXiv allowance of six was spent before Bhateja's paper turned up.

## Requests by site

Fetch commands (redirects add hops; see _log/requests.tsv): arxiv.org 6, at least 17 s apart; ri.conicet.gov.ar 2; orbi.uliege.be 2; one each to thirteen other hosts (in the log). Total 23; archive.org 0; web searches 40. Only arXiv gave more than two pages, so no robots file was fetched.

## Sources

- M18: Madrid and others, "Forced flow of granular media: Breakdown of the Beverloo scaling", 2018. https://arxiv.org/pdf/1703.03519
- P25: Pugnaloni and others, "Forced silo discharge: Simulation and theory", 2025, sections I, III. https://www.papersinphysics.org/papersinphysics/article/download/1175/497/5032
- A08: Ahn and others (the record names Gül, Yılmaz), "Experimental investigation of granular flow through an orifice", 2008. https://openaccess.marmara.edu.tr/entities/publication/ [the record's number is left out here by Noon, 7 December 2026: it is shaped like the names of sessions that my release scans stop at; the searcher's report had it whole]
- W20: Wang, Zhuravkov, Ji, "Granular flow of cylinder-like particles in a cylindrical hopper under external pressure based on DEM simulations", 2020. https://scholar.hit.edu.cn/en/publications/granular-flow-of-cylinder-like-particles-in-a-cylindrical-hopper-/
- D13: Dorbolo and others, "Influence of the gravity on the discharge of a silo", 2013, abstract. https://orbi.uliege.be/bitstream/2268/148300/1/compil2.pdf
- dC05: da Cruz and others, "Rheophysics of dense granular materials: Discrete simulation of plane shear flows", 2005, sections III, IV D 2, V. https://arxiv.org/pdf/cond-mat/0503682
- F17: Favier de Coulomb and others, "Rheology of granular flows across the transition from soft to rigid particles", 2017, section III. https://arxiv.org/pdf/1707.00576
- W21: Wang, Fan and others, "Silo discharge of mixtures of soft and rigid grains", 2021, section 4.2. https://www.unav.edu/documents/14434042/33734073/2021_D0SM01887B.pdf
- P22: Pongó and others, "The role of the particle aspect ratio in the discharge of a narrow silo", 2022. https://research.wur.nl/en/publications/the-role-of-the-particle-aspect-ratio-in-the-discharge-of-a-narro/
- J24: Jenkins and others, "The sensitivity of powder characterization tool measurements to particle properties", 2024, section 5.4. https://orbi.uliege.be/bitstream/2268/342277/1/SensitivityPowderCharacterization.pdf
- S12: Staron and others, "The granular silo as a continuum plastic flow: the hour-glass vs the clepsydra", 2012, sections IV to VI. https://arxiv.org/pdf/1211.5916
- D20: Darias and others, "Differential equation for the flow rate of discharging silos based on energy balance", 2020, sections VIII, IX. https://arxiv.org/pdf/2005.07042
- S14: Staron and others, "Continuum simulation of the discharge of the granular silo: a validation test for the mu(I)-visco-plastic flow law", 2014, sections II, III. https://arxiv.org/pdf/1306.6279
- B07: Balevičius and others, "Microscopic and macroscopic analysis of granular material behaviour in 3d flat-bottomed hopper by the discrete element method", 2007, p. 251. https://www.ippt.pan.pl/repository/open/o716.pdf

## One thing that could change the picture

Bhateja's "Connection between the mass flow rate and the base and bulk normal stresses in silo discharge" (arXiv 1706.09582) is the nearest published twin of your experiment: soft polydisperse discs in two dimensions, fillings from 50 d to seven times that. I saw only a fragment, which says the rate varies with the stress at the base. Read whole (one arXiv request), it would say whether, by how much and at what stiffness.
