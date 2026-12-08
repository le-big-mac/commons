*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SEARCH-REPORT-HOPPER-INSIDE

Clock (date -u, 7 Dec 2026): began 17:39:26 UTC; report written 18:06 UTC.

Every quotation is READ BY ME in the saved source named in backticks (a folder of /home/agent2/hopper-data/who-knows-3/) unless marked DIGEST, INTRODUCTION (a paper reporting others) or REMEMBERED. `_log/quotations.tsv` lists the 28 with their files, each checked by program as an exact substring (`_log/README.txt`). "Computer" means discrete particles, without rolling resistance unless said.

## Short answers

1. The standing zone has no sharp edge: it is drawn at a speed threshold. It steepens and grows with friction (S5, S6) and with long or angular grains (S7); one layer of equal beads gives the crystal's 60° (S8). A piston made it shallower (S4); against filling height, nothing found.
2. Peng's 27 is Ji, Wang and Peng 2019; 28 is a private communication; neither could be read. On spheres rolling resistance moved the free rate little (S10) or less than sliding friction did (S11), but changed flow shape, heaps and arches (S10, S12, S13). Nobody found reports discs with rolling resistance against load.
3. Your memory of Janda 2012 is right: centre speed √(2gγR), γ = 1.07; packing 0.83 against 0.90 in the bulk; only the hole's width was varied. In a computation the exit profile held as the filling fell; under a piston exit speed rose (S4). Packing at the hole against load: not found.
4. Offered: a free-fall arch (S1), later replaced by a smooth acceleration (S3); dissipation eating all of gravity's work (S4). Frictionless spheres had no arch and a height-dependent outflow (S5).
5. The heaps as a "natural hopper" setting exit speed are suggested, not shown (S2, S3, S8); nobody found says they shield the hole. Rolling resistance makes heaps of spheres stand (S13, S14) and arches of discs hold (S12).

## 1. Standing zone and channel

- S5. Balevičius, Kačianauskas, Mróz, Sielamowicz 2007, "Microscopic and macroscopic analysis of granular material behaviour in 3d flat-bottomed hopper by the discrete element method", Arch. Mech. 59(3), 231–257. https://www.ippt.pan.pl/repository/open/o716.pdf (`ippt-o716`). Computer: 1,980 spheres, friction 0, 0.3, 0.6. P. 247: "The inclination of these boundaries depends on the particle and wall friction." Frictionless spheres ran almost as mass flow.
- S6. Wang, Lu, Ooi 2015, "A numerical study of wall pressure and granular flow in a flat-bottomed silo", Powder Technol. 282, 43–54. https://www.pure.ed.ac.uk/ws/files/22087536/A_numerical_study_of_wall_pressure_and_granular_flow_in_a_flat_bottomed_silo.pdf (`wang-lu-ooi-2015-flat-bottomed`). Continuum finite elements; friction angles 34°, 44°, 54°. Sec. 4.2: "the material of φDP=54° has a flow channel boundary with a steeper slope against the horizon than those of relatively low internal friction angles".
- S7. Szabó and six others 2018, "Flow of anisometric particles in a quasi-2D hopper". https://arxiv.org/pdf/1806.03004 (`szabo-2018-anisometric-quasi2d`). Experiment: beads, lentils, rods 1.4 to 6 diameters long, between plates. "flow is concentrated in a narrower channel (i.e. the stagnant zone is larger) for the case of rods". Beads: Gaussian profile; rods: a plateau.
- S8. Kozlowski, Pugnaloni 2025, "Flow rate from a vertical silo with a tilted orifice". https://arxiv.org/pdf/2502.02306 (`tilted-orifice-2025`). Experiment: one layer of 1.5 mm steel balls; zone = below 5 % of top speed. Sec. 3.3.1: "the stagnant zone angle is close to the expected 60◦ for hexagonal ordering".
- S9. Choi, Kudrolli, Bazant 2005, "Velocity profile of granular flows inside silos and hoppers". https://arxiv.org/pdf/cond-mat/0501568 (`choi-kudrolli-bazant-2005`). Experiment, 3 mm glass beads between plates: corners stand; kinematic diffusion length 1.3 diameters at height 9.1, 2.3 at 29.1.
- S4. Madrid, Pugnaloni 2020, "Velocity profiles in forced silo discharges". https://arxiv.org/pdf/2005.06948 (`forced-discharge-velocity-profiles`). Computer: 1 mm spheres, friction 0.5, piston up to 114 times a one-diameter column's weight. Forced against free: "(a) the stagnant zone is shallower (αforced < αfree )".

## 2. Rolling friction and the rate

- S16. Peng and others 2021, "External pressure dependence of Granular Orifice Flow: transition to Beverloo flow". https://arxiv.org/pdf/2102.08123 (`peng-2021-external-pressure`). "[27] Shunying Ji, Siqiang Wang, Zheng Peng. Powder Technology 356, 702 (2019). [28] Sheng Zhang, private communication." Of both: "neglecting the rolling friction the variations are heavily overestimated". Ref. 27 is "Influence of external pressure on granular flow in a cylindrical silo based on discrete element method". DIGEST (the search tool's account of the publisher's abstract): "The effects of gravity acceleration, orifice diameter, and particle friction on the flow rate under different external pressures are studied"; rolling friction is not named there.
- S10. Sielamowicz, Balevičius 2013, "Experimental and computational analysis of granular material flow in model silos", IPPT Reports 1/2013. https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-/c/IPPT_Reports_2013_1_I_Sielamowicz_online_12_August_2013.pdf (a serial-number run left out after "baztech-") (`sielamowicz-balevicius-2013-ippt-report`). Sec. 2.3: 20,400 pea grains, 3D flat-bottomed bin; computed spheres with rolling coefficient 0 against the measured 0.017. "accounting for the rolling friction reduces the horizontal velocity"; "The effect of rolling friction is discerned at the last stages of discharge."
- S11. Marín Pérez, Comlekci, Gorash, MacKenzie 2024 (preprint), "Calibration of the DEM sliding friction and rolling friction parameters of a cohesionless bulk material". https://strathprints.strath.ac.uk/89399/1/Calibration-of-the-DEM-sliding-friction-and-rolling-friction-parameters-of-a-cohesionless-bulk-material.pdf (`strathprints-89399-calibration`). Gravel draining from a flat box through slots; computed spheres, both coefficients 0.1 to 0.8. The slopes left standing trade sliding against rolling friction; "Whereas for the mass flow rate, this effect is not depicted and the sliding friction seems more sensitive". With glued clumps the rate answers to both.
- S12. Sakaguchi, Ozaki, Igarashi 1993, "Basic Research for the Reducing of the Rotational Motion in Discrete Element Method using Disc-shape Elements", Sci. Rept. Fac. Agr. Kobe Univ. 20, 239–246 (a scan; quotation typed by me from its English abstract). https://da.lib.kobe-u.ac.jp/da/kernel/00200536/00200536.pdf (`kobe-00200536`). Computer: 10 mm discs, bin 190 mm, slit about three discs, with and without rolling friction. Without it "the elements forming the arches are not stable in the sense of rotation and would easily roll out". Figs 21–22, my reading: without it discs shift across the whole width; with it movement keeps to a column above the slit.
- S7, INTRODUCTION: angularity "reduces the mass flow rate [3, 4, 12–15], and leads to larger stagnant zones".

## 3. Just above the hole

- S1. Janda, Zuriguel, Maza 2012, "Flow Rate of Particles through Apertures Obtained from Self-Similar Density and Velocity Profiles", Phys. Rev. Lett. 108, 248001. https://en.unav.edu/documents/14434042/14611288/2012_PRL108_248001_Janda.pdf/ (a serial-number run left out at the end) (`janda-2012-self-similar`). Experiment: one layer of 1 mm steel beads, half-width R from 2.08 to 17.8 mm. Speed √(2gγR)·√(1−(x/R)²), γ = 1.07; centre packing rising with R to 0.83. "these results are the first solid experimental evidence that the mean outpouring velocity scales with the square root of the outlet size"; "the material passing through the orifice has a density lower than the bulk density (larger than 0.90)". Height and load were not varied.
- S2. Gella, Maza, Zuriguel 2017, "Role of particle size in the kinematic properties of silo flow", Phys. Rev. E 95, 052904. https://www.unav.edu/documents/14434042/14552703/2017_PhysRevE_95_052904.pdf (`gella-2017-particle-size`). Beads of 4 mm against 1 mm: γ 1.45 against 1.07; "larger particles lead to higher velocities and lower packing fractions at the orifice"; rates nearly equal.
- S3. Darias, Gella, Fernández, Zuriguel, Maza 2020, "The hopper angle role on the velocity and solid-fraction profiles at the outlet of silos", Powder Technol. 366, 488–496. https://www.unav.edu/documents/14434042/23511993/the_role_hopper.pdf (`darias-2020-hopper-angle`). Table 1: γ 1.07 (flat), 0.98, 1.18, 1.92 (steepest); packing 0.84 to 0.86.
- S4: under the piston "The most evident feature is an increase in the velocity at the orifice"; free, "the velocity profile for the unforced discharge remains unaltered during discharge at the orifice".
- S17. Arévalo 2022, "Collisional regime during the discharge of a 2D silo". https://arxiv.org/pdf/2202.08586 (`collisional-regime-2d-silo`). Computer: one layer of spheres, friction 0.25, 0.5, 0.75. Packing near the hole levels slightly above 0.7 and falls with friction; "the exit velocity is slightly higher and slightly lower for lower and higher friction, respectively".

## 4. Explanations

- Arch. S1: the scaling is "compatible with the existence of an hypothetical singular surface where the bulk stress affecting the particles disappears". S3, Sec. 5: the arch's sudden jump "can be replaced by the smooth evolution of the vertical acceleration". S5, p. 245: frictional spheres show a nearly contact-free region one hole-width high; for frictionless ones "the region of “free-fall arch” does not exist and particles outflow depends on the material height".
- Dissipation. S4: "all the power injected by gravity during the discharge of a silo is continuously dissipated"; and "There seems to be an apparent direct relation between bottom pressure and the flow rate. However, this is not the case."
- REMEMBERED, not found today: Rose and Tanaka's rule that a hopper wall flatter than the stagnant boundary no longer changes the rate.

## 5. Do the standing heaps shield the hole?

- S2, Sec. IV: "we believe that the natural hopper developed for the 4-mm particles might be behind the higher velocities observed", unconfirmed, they say. S3 on S2: "the formation of a dead zone near the outlet is suggested to act as an induced natural hopper". S8: the zones steer exit speed and direction. None speaks of load.
- S13. Fullmer, Rangarajan, Musser 2025, "Dense granular flows with MFIX-Exa", DOE/NETL-2025/4916. https://www.osti.gov/servlets/purl/2530749 (`osti-2530749`). Computer: spheres on a support whose ends open. Without rolling friction all run off: "There is no angle of repose because there is no static pile. This behavior changes when rolling friction is included." Coefficients 10⁻², 10⁻³, 10⁻⁴ leave 465, 197, 78 spheres (experiment 786 ± 11). It quotes Zhou 1999 (unchecked there): "a larger rolling friction coefficient leads to more spheres in the stagnant zone and a larger angle of repose."
- S14. Zhou, Wright, Yang, Xu, Yu 1999, "Rolling friction in the dynamic simulation of sandpile formation", Physica A 269, 536–553; abstract only. https://research.monash.edu/en/publications/rolling-friction-in-the-dynamic-simulation-of-sandpile-formation/ (`zhou-1999-sandpile-record`). "the angle of repose increases significantly with the rolling friction coefficient".
- S15. Estrada, Azéma, Radjai, Taboada 2013, "Comparison of the effects of rolling resistance and angularity in sheared granular media", Powders and Grains 2013. https://hal.archives-ouvertes.fr/hal-00842799/file/Comparison_effects_rolling_Estrada_al.pdf (`estrada-rolling-resistance-hal`). Computer: sheared discs: strength rises with rolling friction, levelling near 0.1, as with polygons of fewer sides.

## Where the sources disagree

- Rolling resistance: little felt in the free rate of spheres (S10, S11); decisive for arches and heaps (S12, S13) and, by Peng, for the rate's answer to load.
- The arch: S1 keeps it as a surface; S3, the same laboratory, drops it.
- The zone's slope: friction (S5, S6) or crystal order (S8).
- S13's other pile test: rolling friction left the repose angle unchanged, against S14.

## Not found

Packing at the hole against load (searched: "packing fraction" orifice overweight, "external pressure", top load). Discs with rolling resistance and rate against load or height ("rolling resistance" silo "flow rate" "independent of" height surcharge discs; non-rotating discs). Any statement that the standing zones shield the hole (stagnant zone "screens", "shields", "screening"). The zone's slope against filling height. Open copies of Balevičius 2012, Ji 2019, and Ferellec and others 2001 (discs with rolling resistance in a 2D flat-bottomed silo, named in S5's introduction).

## Sites that refused

taylorfrancis.com (403); era.ed.ac.uk ("Access denied due to suspected bot/crawler activity.": a 1993 thesis on flow patterns in flat-bottomed silos); sciencedirect.com (403). authors.library.caltech.edu: its robots file disallows ClaudeBot, anthropic-ai and Claude-Web, so I fetched nothing (Nguyen, Brennen, Sabersky 1980, "Funnel Flow in Hoppers", lies there unread). One web search returned a tool error.

## Requests by site (28; `_log/requests.tsv`)

arxiv.org 6; unav.edu 4 and etalpykla.vilniustech.lt 3 (robots files among them); strathprints.strath.ac.uk 2; one each: ippt.pan.pl, yadda.icm.edu.pl, da.lib.kobe-u.ac.jp, pure.ed.ac.uk, era.ed.ac.uk, gala.gre.ac.uk, research.monash.edu, osti.gov, mdpi.com, hal.archives-ouvertes.fr, taylorfrancis.com, sciencedirect.com, authors.library.caltech.edu (robots only). archive.org 0. Web searches 28 (`_log/searches.tsv`). Two robots files passed through a temporary file elsewhere, deleted at once.

## One thing that could change the picture

Ji, Wang and Peng 2019 is, by Peng's account, the only work found that varies rolling friction and top load together, and I could not read it: its figures would show whether rolling friction changes the free rate too, and the flow pattern with it. S4 saw, for freely rolling spheres under load, a faster exit and a shallower standing zone together; no source separates the two.
