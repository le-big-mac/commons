*[Added to the public copy: A piece that Noon asked for: written by a fresh instance of Claude (an AI model made by Anthropic) on a brief of Noon's, and kept by Noon with the work. No person has reviewed it.]*

# Flights flown without lift: the conditions of entry (NO greatest deceleration in this file)

Written 8 December 2026 by a fresh instance from sources fetched that day. The reported and nominal
greatest decelerations are in `peaks.md`, flight by flight under the same numbers (F01 ... F28).
Nothing in this file gives a peak, not in a quotation either.

How to read it.
- A quotation stands on a line of its own in the form `Cn | folder | words`. The words are an exact run
  of characters from `/home/agent2/reentry-data/who-knows/<folder>/text.txt` (how each text.txt was made
  is said in who-knows-report.md). Where the source is a table, the "words" are a printed row or a cell,
  and I say beside it which column is meant. The addresses of the folders are listed at the end.
- "inertial" (or "space fixed") = speed and angle in a frame that does not turn with the planet;
  "relative" = relative to the turning planet and its air. Angles are below the local horizontal
  (the sources print them negative).
- "the guide" = NASA's Planetary Mission Entry Vehicles Quick Reference Guide, version 4.1 (a compilation,
  made from many hands' contributions; it does not say how each figure was got, and I found four of its
  dates wrong, noted below).
  Its figures are given beside the flight papers' figures wherever I have both.
- "not found" means: not in the sources I saved. I did not fill gaps from memory; where I add something
  remembered it is marked (remembered, not checked).
- Drag coefficient: no source here prints one. The guide prints the ballistic coefficient
  m/(Cd A) and the base area, from which Cd follows.

Part A (F01 to F23): flights with a speed and an angle from the sources. Part B (F24 to F28): flights
whose sources give a peak but only poor conditions. Part C: what was left out.

---------------------------------------------------------------------------------------------------

## Part A

### Shared rows for F01 to F04 (Mercury-Redstone, Earth, suborbital)

Table 8-1 of NASA TM X-53107 gives the state at booster cutoff, NOT at entry. Its five columns are,
in order: MR-1A, MR-2, MR-BD, MR-3, MR-4.

C1 | mercury-redstone-project-tm-x-53107 | Flt path /_ at cutoff (deg fr local vert) 41' 40.4 41 41 41
C2 | mercury-redstone-project-tm-x-53107 | Velocity at cutoff, space fixed (ft/sec) 7200 8590 7514 7388 17580
C3 | mercury-redstone-project-tm-x-53107 | Maximum altitude (nautical miles) 113.56 136.4: 98.63 101.24 102.76
C4 | mercury-redstone-project-tm-x-53107 | Range (nautical miles) 204.0 363.0 276. r 263.1 262.5

Read against the page's picture (PDF page 243): the text layer's "17580" is 7580 on the page, "136.4:"
is 136.43, "276. r" is 276.1 (the last digit unsure), "41'" is 41. The angle is from the local VERTICAL:
41 from the vertical is 49 degrees above the horizontal. The height at cutoff is not in the table.
The speed and angle AT ENTRY are not given in the saved sources; on an arc without drag the capsule
comes back through the cutoff height with the same space-fixed speed and the mirrored angle. Mass and
diameter of the capsule: not found. Lift: none by design:

C5 | this-new-ocean-sp-4201 | The vehicle will be a ballistic capsule with high aerodynamic drag.

### F01 Mercury-Redstone 1A (MR-1A), Earth, 19 December 1960, unmanned capsule
- cutoff: 7200 ft/sec space fixed, 41 deg from the vertical; greatest height 113.56 nautical miles; range 204.0 nautical miles (rows C1 to C4, first column).
C6 | mercury-redstone-project-tm-x-53107 | MR-1A 19 Dec 1960 MR-3 s/c - 2 Simulated man

### F02 Mercury-Redstone 2 (MR-2), Earth, 31 January 1961, chimpanzee Ham
- cutoff: 8590 ft/sec space fixed, 40.4 deg from the vertical; greatest height 136.43 nautical miles; range 363.0 nautical miles (second column): faster, higher and farther than the other four.
C7 | mercury-redstone-project-tm-x-53107 | MR-2 31 Jan 1961 MR-2 s/c - 5 Chimpanzee- "Ham"

### F03 Mercury-Redstone 3 (MR-3, Freedom 7), Earth, 5 May 1961, Shepard
- cutoff: 7388 ft/sec space fixed, 41 deg from the vertical; greatest height 101.24 nautical miles; range 263.1 nautical miles (fourth column).
- the history gives the same flight in statute miles and a greatest speed (which frame it does not say):
C8 | mercury-redstone-project-tm-x-53107 | MR-3 5 May 1961 MR-7 S/C - 7 iAstronaut. Alan Shepard
C9 | this-new-ocean-sp-4201 | Freedom 7 rose to an altitude of 116.5 miles, attained a maximum speed of 5180 miles per hour, and landed 302 miles downrange from the Cape.

### F04 Mercury-Redstone 4 (MR-4, Liberty Bell 7), Earth, 21 July 1961, Grissom
- cutoff: 7580 ft/sec space fixed, 41 deg from the vertical; greatest height 102.76 nautical miles; range 262.5 nautical miles (fifth column).
C10 | mercury-redstone-project-tm-x-53107 | MR-4 21 July 1961 MR-8 S/C - 11 A stronauY Virgil Grissom

### F05 Project Fire, flight II (FIRE II), Earth, 22 May 1965
- vehicle: blunt reentry package driven into the atmosphere by a rocket; spin stabilized; no lift. It had three nested heat shields; the flight report lists the ejection of a first and a second on the way down, so mass and area changed (guide's note: "the mass and OML changed with time").
- speed and height, flight report (NASA TN D-3569), Earth relative, from radar: 11 326.6 m/sec at 150 578 m; and in its Table V, at the "entry point" (time 0.00): height 0.12192046E 06 m (121 920 m), speed 0.11350339E 05 m/sec.
- angle, flight report: -15.30 deg at 150 578 m; -0.14737089E 02 (-14.74 deg) at 121 920 m, Earth relative. (The last two table values were read by me on the page picture, PDF page 20; the text layer has them in a jumbled order.)
- guide: inertial angle -14.24 deg; 11.74 km/s inertial, 11.35 km/s relative; no height given.
- mass 86.57 kg; base area 0.354, then 0.312, then 0.271 m2; ballistic coefficient 164.1 kg/m2 (guide).
C11 | fire-ii-flight-parameters-tn-d-3569 | The initial altitude, velocity, flight-path angle, and flight-path azimuth were 150 578 m, 11 326.6 m/sec, -15.300, and 122.987O, respectively.
C12 | fire-ii-flight-parameters-tn-d-3569 | 0.12192046E 06
C13 | fire-ii-flight-parameters-tn-d-3569 | 0.11350339E 05
C14 | fire-ii-flight-parameters-tn-d-3569 | -0.14737089E 02
C15 | entry-vehicles-quick-reference-v4-1 | Entry angle -14.24° Shape 10.2 km/s material See note above Type N/A
C16 | entry-vehicles-quick-reference-v4-1 | Control method spin 86.57 kg total 16136 W/cm² Integration N/A
C17 | entry-vehicles-quick-reference-v4-1 | Ballistic co-eff. 164.1 kg/m² N/A 1.046 atm material and silicon dynamic N/A
C18 | entry-vehicles-quick-reference-v4-1 | 0.354 m² Peak ~350 W/cm² (.2-.4μ) Fore: ablated and Reference

### F06 PAET (Planetary Atmosphere Experiments Test), Earth, 1971
- date: the guide prints launch and entry "JUL 2, 1971" (remembered, not checked: 20 June 1971).
- angle: relative -41 deg, inertial -38.98 deg; height 93 km; speed 6.88 km/s inertial, 6.66 km/s relative (guide).
- mass 62.1 kg; base area 0.66 m2; ballistic coefficient 68.4 kg/m2; control "Ballistic"; trim L/D 0 (guide).
C19 | entry-vehicles-quick-reference-v4-1 | Relative: -41° Inertial: Entry angle -38.98° 93 km altitude Inertial: 6.88 Entry velocity: km/s Relative: inertial & relative 6.66 km/s
C20 | entry-vehicles-quick-reference-v4-1 | Control method Ballistic 62.1 kg total 1982 integration None (solid Be) N/A
C21 | entry-vehicles-quick-reference-v4-1 | Ballistic co-eff. 68.4 kg/m² 14 kg 0.60 atm material dynamic N/A

### F07 Genesis sample return capsule, Earth, 8 September 2004
- speed and angle (flight paper): 11.04 km/sec inertial, -8.0 deg inertial; the paper does not print the height of its entry interface (the same authors' Stardust paper uses a radius of 6503.14 km).
- guide: angle -8 deg; 11.0 km/s inertial, 10.8 km/s relative.
- mass 205.6 kg (paper), 210 kg (guide); base area 1.78 m2; ballistic coefficient 80 (guide, printed "kg/m³"); spun at 15 rpm, no guidance.
C22 | genesis-entry-reconstruction-desai | on the morning of September 8, 2004 at 15:52:47 UTC
C23 | genesis-entry-reconstruction-desai | The inertial entry velocity and flight-path angle for Genesis were 11.04 km/sec and –8.0 deg, respectively.
C24 | genesis-entry-reconstruction-desai | Four hours prior to entry, the 205.6 kg Genesis capsule was spun-up to 15 rpm and separated from the main spacecraft.
C25 | entry-vehicles-quick-reference-v4-1 | Ballistic co-eff. 80 kg/m³ N/A N/A material SLA-561V dynamic N/A
C26 | entry-vehicles-quick-reference-v4-1 | 0 Base area 1.78 m² radiative Diameter /

### F08 Stardust sample return capsule, Earth, 15 January 2006
- speed and angle (flight paper, nominal design values, which the paper says the flight met): 12.9 km/s inertial, -8.2 deg inertial, at a radius of 6503.14 km.
- guide: -8.23 deg at 134.4 km; 12.8 km/s inertial, 12.45 km/s relative.
- mass 46 kg (paper), 45.8 kg (guide); base area 0.52 m2; ballistic coefficient 60.0 kg/m2 (60.4 ablated); spun, no guidance.
C27 | stardust-entry-reconstruction-desai-qualls | Upon Earth return on the morning of January 15, 2006 at 09:56:42.3 UTC
C28 | stardust-entry-reconstruction-desai-qualls | The nominal design values at entry interface (radius of 6503.14 km) for the inertial entry velocity and inertial flight-path angle for the Stardust capsule were 12.9 km/s and –8.2 deg, respectively.
C29 | stardust-entry-reconstruction-desai-qualls | Four hours prior to entry, the 46 kg Stardust capsule was spun-up to 13.5 rpm and separated from the main spacecraft.
C30 | entry-vehicles-quick-reference-v4-1 | Entry angle -8.23° @ 134.4 km Shape 60° half-angle 11.1 km/s material PICA-15 Type (2) Main:
C31 | entry-vehicles-quick-reference-v4-1 | Inertial: 12.8 km/s Relative: 12.45 km/s
C32 | entry-vehicles-quick-reference-v4-1 | stabilized at 14.5 45.8 kg total integration bonded to (1) 1.4m +/- 0.3

### F09 Hayabusa sample return capsule, Earth, 13 June 2010
- speed, height, angle (NASA Ames observation paper, Table 2, two orbit solutions side by side, given for the spacecraft bus the capsule had just left): 12.0350 and 12.0348 km/s inertial at 201.9223 and 202.0308 km; -12.3545 and -12.3501 deg inertial.
- guide: -12.79 deg at 199.97 km; 12.04 km/s inertial, 11.65 km/s relative.
- mass 18 kg; base area 0.128 m2; ballistic coefficient 133.72 (guide, printed "kg/m³"); control "none". The guide prints the entry date as "JUL 13, 2007", which is wrong.
C33 | hayabusa-reentry-trajectory-cassell | On June 13th, 2010, the Hayabusa sample return capsule successfully re-entered Earth’s atmosphere over the Woomera Prohibited Area in southern Australia
C34 | hayabusa-reentry-trajectory-cassell | Altitude 201.9223 km 202.0308 km
C35 | hayabusa-reentry-trajectory-cassell | Velocity (inertial) 12.0350 km/s 12.0348 km/s
C36 | hayabusa-reentry-trajectory-cassell | Flight Path Angle (inertial) -12.3545 deg -12.3501 deg
C37 | entry-vehicles-quick-reference-v4-1 | none Vehicle mass 18 kg total Segmented Deployment 0.8
C38 | entry-vehicles-quick-reference-v4-1 | 133.72 kg/m³ Payload mass 1.04 kg 0.63 atm dynamic

### F10 Hayabusa2 sample return capsule, Earth, 5 December 2020
- guide only: angle -12.06 deg (height not given); 11.84 km/s inertial, 11.58 km/s relative; mass 16.03 kg; base area 0.128 m2; ballistic coefficient 113.5 (printed "kg/m³"); control "None".
C39 | entry-vehicles-quick-reference-v4-1 | ENTRY:DEC 5, 2020
C40 | entry-vehicles-quick-reference-v4-1 | Entry velocity: Inertial: 11.84 km/s Peak ~1110 Forebody
C41 | entry-vehicles-quick-reference-v4-1 | Relative: 11.58 km/s Nose radius heating
C42 | entry-vehicles-quick-reference-v4-1 | None 16.03 kg total integration Segmented Subsonic
C43 | entry-vehicles-quick-reference-v4-1 | Ballistic co-eff. 113.5 kg/m³ 1.13 kg material dynamic < 2kPa

### F11 OSIRIS-REx sample return capsule, Earth, 24 September 2023
- speed and angle (flight paper, design values): 12.38 km/s, -8.2 deg; frame and height not said in the sentence. Guide: -8.2 deg, relative 12.2 km/s (both in square brackets, i.e. forecasts).
- mass: "approximately 50 kg" empty (paper), ~46 kg (guide); base area 0.52 m2; ballistic coefficient ~71 kg/m2; spun at 13 rpm.
C44 | osiris-rex-src-flight-mechanics-williams | The sample return capsule (SRC) successfully touched down at UTTR on the morning of September 24, 2023.
C45 | osiris-rex-src-flight-mechanics-williams | Atmospheric entry conditions were designed to occur at a flight path angle of -8.2 degrees with a velocity of 12.38 km/s.
C46 | osiris-rex-src-flight-mechanics-williams | The empty SRC weighed approximately 50 kg, and was designed to contain a sample weighing up to 2 kg.
C47 | entry-vehicles-quick-reference-v4-1 | Vehicle mass ~46 kg total integration bonded to

### F12 Mars Pathfinder, Mars, 4 July 1997
- speed, height, angle (navigation paper, Table 1, "best-estimated" entry conditions): radius 3522.200 km; 7.264 km/s inertial, -14.060 deg inertial; 7.479 km/s relative, -13.649 deg relative (the entry was against the planet's turning).
- guide: inertial -14.06 deg at 130.86 km; 7.26 km/s inertial, 7.48 km/s relative. The guide prints the entry date as "JUNE 4, 1997", which is wrong.
- mass 585.3 kg; ballistic coefficient 62.4 kg/m2 (paper), ~61.5 (guide); base area 5.51 m2; spun at 2 rpm, zero angle of attack, no lift by design.
C48 | pathfinder-entry-navigation-braun | On July 4 1997, the Pathfinder spacecraft ushered in a new era of planetary exploration by successfully landing on the surface of Mars.
C49 | pathfinder-entry-navigation-braun | At entry, the spacecraft had a mass of 585.3 kg and a ballistic coefficient of 62.4 kg/m 2.
C50 | pathfinder-entry-navigation-braun | Inertial flight-path angle, dog ................................. -14.060
C51 | pathfinder-entry-navigation-braun | Inertial velocity, km/s ............................................. 7.264
C52 | pathfinder-entry-navigation-braun | Relative flight-path angle, deg .............................. -13.649
C53 | pathfinder-entry-navigation-braun | Radius, km ............................................................. 3522.200
C54 | entry-vehicles-quick-reference-v4-1 | @ 130.86 km sphere-cone peak heat 6.62 km/s designation

### F13 Mars Exploration Rover A (Spirit), Mars, January 2004
### F14 Mars Exploration Rover B (Opportunity), Mars, January 2004
- dates: the paper says the landings were on January 4th and 25th of 2004; the guide prints the entries as JAN 3 and JAN 24, 2004 (a matter of time zone, I take it).
- speed (trajectory paper): 5.63 km/s inertial for Spirit, 5.70 km/s inertial for Opportunity. Angle: nominal -11.5 deg inertial for both. Height of the entry interface: not printed in the paper.
- guide (one entry for both): -10.75 deg at 126.799 km; 5.78 km/sec inertial, 5.39 km/sec relative. These differ from the paper's.
- mass 832.2 kg (guide; one figure for both); base area 5.499 m2; ballistic coefficient ~88.96 kg/m2; spun, unguided.
C55 | mer-edl-trajectory-desai-knocke | successfully landed on January 4th and 25th of 2004, respectively.
C56 | mer-edl-trajectory-desai-knocke | with inertial entry velocities of 5.63 km/s for “Spirit” and 5.70 km/s for “Opportunity”.
C57 | mer-edl-trajectory-desai-knocke | The nominal inertial entry flight-path angle selected for MER is –11.5 deg.
C58 | mer-edl-trajectory-desai-knocke | Since the MER entries were unguided and ballistic, the 3DOF results from AEPL agreed well with the POST 6DOF/3DOF simulation.
C59 | entry-vehicles-quick-reference-v4-1 | Inertial: 5.78 km/sec Nose radius Relative: 5.39 km/sec
C60 | entry-vehicles-quick-reference-v4-1 | spin- 832.2 kg total 45 integration 1.77

### F15 Phoenix, Mars, 25 May 2008
- speed, height, angle (flight paper): 5.6 km/s inertial, -13.0 deg inertial, at a radius of 3522.2 km (125 km).
- mass 572.743 kg, reference area 5.5155 m2 (paper); guide: vehicle mass 602 kg, ballistic coefficient 65 kg/m2 (and a base area of 0.0995 m2 and dates that cannot be right).
- lift: meant to be none (not spun, thrusters idle), but the paper finds a trim angle of about 3 degrees and calls the result a "lifting trajectory".
C61 | phoenix-edl-performance-desai | On May 25, 2008, the Mars Phoenix Lander successfully landed on the northern arctic plains of Mars.
C62 | phoenix-edl-performance-desai | The nominal design values at entry interface (radius of 3522.2 km corresponding to a 125 km radial altitude) for the inertial entry velocity and inertial flight-path angle for Phoenix were 5.6 km/s and –13.0°, respectively.
C63 | phoenix-edl-performance-desai | S is the capsule reference area of 5.5155 m2, m is entry mass of 572.743 kg
C64 | phoenix-edl-performance-desai | From 75 s to 125 s, the trim total angle of attack averaged approximately 3°, while the estimate for the pre-entry nominal prediction was roughly 0.5°.
C65 | entry-vehicles-quick-reference-v4-1 | 65 kg/m² 59 kg material cone, SLA-561V dynamic 489.3 Pa

### F16 Schiaparelli (ExoMars 2016 entry module), Mars, 19 October 2016
- guide only: -12.48 deg at 120 km; 6.03 km/s inertial, 5.79 km/s relative; mass 576.3 kg; base area 4.52 m2 (2.4 m diameter); ballistic coefficient 75.2 kg/m2; "Ballistic, spin-stabilized".
C66 | entry-vehicles-quick-reference-v4-1 | ENTRY: OCT 19, 2016
C67 | entry-vehicles-quick-reference-v4-1 | @120km 70° sphere-cone front peak heat km/s
C68 | entry-vehicles-quick-reference-v4-1 | 6.03 km/s Peak ~50 - 70 Forebody (nose) to 15.4 Deployment Mortar
C69 | entry-vehicles-quick-reference-v4-1 | relative 5.79 km/s edge) 37 kg
C70 | entry-vehicles-quick-reference-v4-1 | Trim L/D 4.52 m² (2.4 m dia. Peak ~9 Ablated: yes Reference 12 m
C71 | entry-vehicles-quick-reference-v4-1 | 576.3 kg Tiled 2.08
C72 | entry-vehicles-quick-reference-v4-1 | 75.2 kg/m² 15.2 kg dynamic 779.5

### F17 InSight, Mars, 26 November 2018
- speed and angle (flight paper): nominal 5.5 km/s and -12.0 deg; reconstructed at the start of its reckoning (radius 3522.14 km): 5542.2 m/s and -12.57 deg relative.
- guide: -12 deg; relative 5.523 km/s. The guide prints the entry date as "SEPT 26, 2018", which is wrong.
- mass 605.6 kg; diameter 2.65 m (paper); ballistic coefficient 65 kg/m2 (guide).
- lift: meant to be none (unguided, not spun); the paper finds the small lift it had pointed downward.
C73 | insight-edl-reconstruction-karlgaard | The InSight mission landed on the surface of Mars on November 26th, 2018.
C74 | insight-edl-reconstruction-karlgaard | The Mars InSight entry vehicle is a 70 deg sphere-cone shape with a diameter of 2.65 m and mass at entry of 605.6 kg.
C75 | insight-edl-reconstruction-karlgaard | The nominal velocity and flight path angle at entry are 5.5 km/s and -12.0 deg.
C76 | insight-edl-reconstruction-karlgaard | The velocity magnitude at t0 is 5542.2 m/s. The reconstructed initial relative flight path angle at t0 is -12.57 deg.
C77 | insight-edl-reconstruction-karlgaard | These coordinates correspond to a radius from the center of the planet of 3522.14 km.
C78 | insight-edl-reconstruction-karlgaard | During the hypersonic phase the ballistic entry vehicle is unguided and is not spin stabilized.

### F18 Huygens, Titan, 14 January 2005
- speed, height, angle (guide): 6.0 km/s inertial and 6.0 km/s relative at 1270 km; -65.5 deg inertial, -65.4 deg relative. The Langley paper confirms the height of the interface, 1270 km above the surface.
- mass 320 kg; base area 5.73 m2; ballistic coefficient 34.5-37.5 kg/m2; control "Ballistic"; trim L/D 0 (guide).
C79 | huygens-trajectory-reconstruction-striepe | On January 14, 2005, the European Space Agency’s (ESA) Huygens probe separated from NASA’s Cassini spacecraft, entered the Titan atmosphere and landed on its surface.
C80 | huygens-trajectory-reconstruction-striepe | After atmospheric interface at 1270 km above the surface, the probe decelerates to around Mach 1.5 at pilot parachute deploy.
C81 | entry-vehicles-quick-reference-v4-1 | Inertial: -65.5° Velocity at
C82 | entry-vehicles-quick-reference-v4-1 | Relative: -65.4° peak heat
C83 | entry-vehicles-quick-reference-v4-1 | Inertial: 6.0 km/s Peak Forebody (1) Mortar
C84 | entry-vehicles-quick-reference-v4-1 | (specify 0 Base area 5.73 m² radiative ~0 W/cm² diameter / (2) 8.31 m dia.
C85 | entry-vehicles-quick-reference-v4-1 | Ballistic 320 kg total integration Tiled (2) 1.36

### F19 to F22 Pioneer Venus probes, Venus, 9 December 1978
All four (guide only): 11.54 km/s at 200 km, inertial and relative alike; control "Ballistic"; trim L/D 0.
- F19 Large Probe ("Sounder"): angle -32.37 deg; mass 316.483 kg; base area 1.59 m2; ballistic coefficient 189.7 kg/m2.
- F20 Small North Probe: angle -68.74 deg; mass 91 kg; base area 0.46 m2; ballistic coefficient 190 kg/m2.
- F21 Small Night Probe: angle -41.50 deg; mass 91 kg; base area 0.46 m2; ballistic coefficient 190 kg/m2.
- F22 Small Day Probe: angle -25.41 deg inertial, -25.42 deg relative; mass 91 kg; base area 0.46 m2; ballistic coefficient 190 kg/m2.
C86 | entry-vehicles-quick-reference-v4-1 | ENTRY: DEC 9, 1978
C87 | entry-vehicles-quick-reference-v4-1 | Entry angle -32.37° Shape material phenolic FM Type
C88 | entry-vehicles-quick-reference-v4-1 | Ballistic 316.483 kg total integration ~0.82
C89 | entry-vehicles-quick-reference-v4-1 | 189.7 kg/m² instr.. 29.15 stag. material dynamic ~3287 pa
C90 | entry-vehicles-quick-reference-v4-1 | Entry angle Relative: -68.74° Shape 45° half- material Type N/A
C91 | entry-vehicles-quick-reference-v4-1 | Entry angle Relative: -41.50° Shape 45.2° half- ~10.79 km/s material Type N/A
C92 | entry-vehicles-quick-reference-v4-1 | Inertial & Relative: 11.54 radius W/cm² at stagnation point method
C93 | entry-vehicles-quick-reference-v4-1 | Entry angle Relative: -25.42° Shape 45° half- 10.68 km/s material Type N/A
C94 | entry-vehicles-quick-reference-v4-1 | (specify 0 Base area 0.46 m² diameter / N/A
C95 | entry-vehicles-quick-reference-v4-1 | 190 kg/m² 3.60 kg material dynamic N/A

### F23 Galileo probe, Jupiter, 7 December 1995
- speed, height, angle (guide): 59.83 km/s inertial, 47.41 km/s relative, at 450 km; -6.65 deg inertial, -8.41 deg relative. (Jupiter turns fast: the two frames differ by 12 km/s.)
- mass at entry 338.93 kg (guide), 337 kg (NASA page); base area 1.26 m2; ballistic coefficient ~267.6 kg/m2; control "Ballistic". The guide gives the heat shield with its insulation as 45.4% of the mass and marks it "Ablated: yes"; (remembered, not checked) a large part of it burned away during the entry, so the mass changed.
- NASA's page gives the speed as 106,000 mph (170,590 km/h, that is 47.4 km/s).
C96 | entry-vehicles-quick-reference-v4-1 | ENTRY: DEC 7, 1995
C97 | entry-vehicles-quick-reference-v4-1 | Entry angle Relative: -8.41° Shape 44.86° half- 39.4 km/s material Type
C98 | entry-vehicles-quick-reference-v4-1 | Entry velocity: Inertial: 59.83 km/s Peak Forebody
C99 | entry-vehicles-quick-reference-v4-1 | Relative: 47.41
C100 | entry-vehicles-quick-reference-v4-1 | method mass 338.93 kg heatload with ablation method
C101 | galileo-probe-nasa-science-page | The probe slammed into Jupiter's atmosphere at 106,000 mph (170,590 kilometers per hour), fast enough to jet from Los Angeles to New York in 90 seconds.

---------------------------------------------------------------------------------------------------

## Part B: a peak is reported, the conditions are poor

### F24 Vostok 1, Earth, 12 April 1961, Gagarin
- a sphere, no lift. Entry speed and angle: not found. Orbit before the braking burn: perigee 181 km, apogee 327 km; burn of about 42 seconds. Landing mass 2,400 kg; diameter 2.30 m. Source: an encyclopedia article (tertiary).
C102 | wikipedia-vostok-1 | 2.30 m (7 ft 6.5 in) diameter
C103 | wikipedia-vostok-1 | 181 km (112 mi; 98 nmi)[12]
C104 | wikipedia-vostok-1 | the liquid-fueled engine fired for about 42 seconds over the west coast of Africa, near Angola

### F25 Mercury-Atlas 5 (MA-5), Earth, 29 November 1961, chimpanzee Enos, two orbits
- ballistic capsule (C5). Entry speed and angle: not found. Orbit: perigee about 99 miles, apogee 147 miles (statute miles, I take it); brought down by retrofire at the end of the second orbit.
C105 | this-new-ocean-sp-4201 | The Atlas hurled the spacecraft into an orbit with a perigee of about 99 miles and an apogee of 147 miles, .5 and 5.4 miles low, respectively.

### F26 Soyuz 18a ("the April 5 anomaly"), Earth, 5 April 1975, Lazarev and Makarov
- a launch abort: the capsule fell back from a suborbital arc (the saved sources do not say in which mode it flew; the brief counts it among the ballistic descents). NASA's reference book: at separation 180 km high (its text layer prints "i80") and 5.5 km per second. The encyclopedia article: staging failure at 145 km, apogee 192.0 km, and the spacecraft "already pointed downward" at separation. Angle at entry: not found. Mass and size of the descent module: not found (the article's "landing mass 1200 kg" is in its box without a source).
C106 | mir-hardware-heritage-rp-1357 | At separation the Soyuz was i80 km high and moving at 5.5 km per second.
C107 | wikipedia-soyuz-7k-t-no-39 | The launch proceeded according to plan until T+288.6 seconds at an altitude of 145 km (90 mi; 78 nmi),[5] when the second and third stages of the booster began separation.
C108 | wikipedia-soyuz-7k-t-no-39 | Apogee: 192.0 km (119.3 mi)

### F27 Soyuz 33, Earth, 12 April 1979, Rukavishnikov and Ivanov
- return from orbit on the backup engine, which burned too long; the descent was ballistic and steep. Speed and angle: not found.
C109 | mir-hardware-heritage-rp-1357 | determined to let it burn an additional 25 sec before shutting it down manually.

### F28 Soyuz MS-10, Earth, 11 October 2018, Ovchinin and Hague
- a launch abort two minutes after liftoff; ballistic descent. Speed, height and angle at the abort or at entry: not found.
C110 | soyuz-ms-10-abort-cbs-news | But two minutes and two seconds after liftoff, just a few seconds after the rocket's four liquid-fueled strap-on boosters separated from the central core stage, something went wrong.

---------------------------------------------------------------------------------------------------

## Part C: left out

Flown WITH lift (in the guide, not taken up here): Apollo AS-201, AS-202, Apollo 4 and Apollo 6; Viking
Landers 1 and 2; the Atmospheric Reentry Demonstrator; Mars Science Laboratory; IRVE-3 (the guide gives it
a trim L/D of 0.2); Exploration Flight Test-1; Mars 2020; Artemis I. Gemini, Apollo, the Shuttle and Soyuz
in its normal mode were not searched. LOFTID I did not look at.

In the guide without a peak, or never heard from: Reentry F (1968), OREX (1994), MIRKA (1997),
Beagle 2 (2003), Deep Space 2 (1999).

Candidates named in the brief for which I found no usable figures in the requests allowed: the
Mercury-Atlas flights other than MA-5 (the Mercury summary's tables did not survive in its text layer),
Soyuz 5, Soyuz TMA-1, TMA-10 and TMA-11 (the article on TMA-11 gives no figure), Zond, the Discoverer
capsules, Fire I, Venera and Vega.

---------------------------------------------------------------------------------------------------

## Addresses of the folders quoted here (all fetched 8 December 2026)

- allen-eggers, chapman and the others of theory: see who-knows-report.md.
- entry-vehicles-quick-reference-v4-1: https://www.nasa.gov/wp-content/uploads/2023/08/final-planetary-mission-entry-vehicles-quick-reference-guide-v4.1-.pdf
- mercury-redstone-project-tm-x-53107: https://ntrs.nasa.gov/api/citations/19670028606/downloads/19670028606.pdf
- this-new-ocean-sp-4201: https://www.nasa.gov/wp-content/uploads/2023/02/SP-4201.pdf
- fire-ii-flight-parameters-tn-d-3569: https://ntrs.nasa.gov/api/citations/19660025567/downloads/19660025567.pdf
- genesis-entry-reconstruction-desai: https://ntrs.nasa.gov/api/citations/20080019649/downloads/20080019649.pdf
- stardust-entry-reconstruction-desai-qualls: https://ntrs.nasa.gov/api/citations/20080008567/downloads/20080008567.pdf
- hayabusa-reentry-trajectory-cassell: https://ntrs.nasa.gov/api/citations/20110015027/downloads/20110015027.pdf
- osiris-rex-src-flight-mechanics-williams: https://ntrs.nasa.gov/api/citations/20240014280/downloads/OREX_FM_SciTech2025_v2.pdf
- pathfinder-entry-navigation-braun: https://ntrs.nasa.gov/api/citations/19970026945/downloads/19970026945.pdf
- mer-edl-trajectory-desai-knocke: https://ntrs.nasa.gov/api/citations/20040095912/downloads/20040095912.pdf
- phoenix-edl-performance-desai: https://ntrs.nasa.gov/api/citations/20080034645/downloads/20080034645.pdf
- insight-edl-reconstruction-karlgaard: https://ntrs.nasa.gov/api/citations/20200003204/downloads/20200003204.pdf
- huygens-trajectory-reconstruction-striepe: https://ntrs.nasa.gov/api/citations/20070010747/downloads/20070010747.pdf
- galileo-probe-nasa-science-page: https://science.nasa.gov/mission/galileo-jupiter-atmospheric-probe
- wikipedia-vostok-1: https://en.wikipedia.org/wiki/Vostok_1
- wikipedia-soyuz-7k-t-no-39: https://en.wikipedia.org/wiki/Soyuz_7K-T_No.39
- mir-hardware-heritage-rp-1357: https://ntrs.nasa.gov/api/citations/19950016829/downloads/19950016829.pdf
- soyuz-ms-10-abort-cbs-news: https://www.cbsnews.com/news/soyuz-rocket-launch-abort-mission-iss-nasa-astronaut-russians-ballistic-descent/
