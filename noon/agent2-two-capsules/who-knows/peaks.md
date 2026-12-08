# The greatest deceleration reported for each flight of conditions.md

Written 8 December 2026. DO NOT OPEN BEFORE THE SEAL: this file holds the reported and the nominal peaks.
Flight numbers F01 ... F28 are those of `conditions.md`.

How to read it.
- A quotation stands on a line of its own in the form `Pn | folder | words`; the words are an exact run of
  characters from `/home/agent2/reentry-data/who-knows/<folder>/text.txt`. Where the source is a table the
  words are a printed row; I say which column is meant. Addresses: the list at the end of conditions.md.
- Kinds, as the sources allow me to tell them:
  MEASURED = from an accelerometer on board, said so by the source;
  RECONSTRUCTED = from a trajectory fitted after the flight to tracking or to on-board data;
  NOMINAL = a figure from before the flight (prediction, plan);
  COMPILED = printed in NASA's Quick Reference Guide v4.1 ("the guide") without a word on how it was got;
  NARRATIVE = given in a history, an encyclopedia or a news report without a word on how it was got.
- All figures in Earth g.

## The figures at a glance

| flight | reported greatest deceleration, g | kind | nominal / other figures |
|---|---|---|---|
| F01 MR-1A | about 11.4 to 12.0 (printed as 0.4 to 1.0 above 11.0) | NARRATIVE (project report) | NOMINAL 11.0 |
| F02 MR-2 | 14.7 | NARRATIVE (history) | "up to 15" (project report); NOMINAL about 12 |
| F03 MR-3 | 11.6 | NARRATIVE (history) | "less than 12" (same history); NOMINAL 11 |
| F04 MR-4 | not found | | NOMINAL 10.96 |
| F05 FIRE II | 74.3 | RECONSTRUCTED (trajectory computed from radar data, table in the flight report) | COMPILED ~77.2 |
| F06 PAET | 76 | COMPILED | |
| F07 Genesis | 27.0 | RECONSTRUCTED | NOMINAL 27.2 (3-sigma ±1.84); COMPILED ~25.7 |
| F08 Stardust | 32.89 | RECONSTRUCTED | NOMINAL 32.86 (3-sigma ±3.64); COMPILED 32.89 |
| F09 Hayabusa | ~53.36 | COMPILED | |
| F10 Hayabusa2 | 46.3 | COMPILED | |
| F11 OSIRIS-REx | not found | | NOMINAL 32; COMPILED ~32 |
| F12 Mars Pathfinder | 16 | stated in the navigation team's paper; method not said | COMPILED 16 |
| F13 MER Spirit | 5.6 | RECONSTRUCTED | NOMINAL 5.9 (3-sigma 5.5 to 6.3); COMPILED ~4.78 (one figure for both rovers) |
| F14 MER Opportunity | 6.3 | RECONSTRUCTED | NOMINAL 6.4 (3-sigma 5.9 to 7.0); COMPILED ~4.78 |
| F15 Phoenix | 8.5 | MEASURED | NOMINAL 9.3; COMPILED 9.3 (the nominal) |
| F16 Schiaparelli | 8.15 | COMPILED | |
| F17 InSight | 8.13 | MEASURED and RECONSTRUCTED (on-board unit, filtered) | NOMINAL: 99% prediction 8.1; COMPILED 8.13 |
| F18 Huygens | 12.36 | COMPILED | |
| F19 Pioneer Venus Large | 286.4 | COMPILED | |
| F20 Pioneer Venus North | 465.9 | COMPILED | the guide's note: "466 g" |
| F21 Pioneer Venus Night | 353.7 | COMPILED | |
| F22 Pioneer Venus Day | 227.7 | COMPILED | |
| F23 Galileo probe | ~228 | COMPILED; NASA's page: 228 | the same NASA page, lower down: 350 |
| F24 Vostok 1 | about 8 | NARRATIVE (encyclopedia) | the pilot's own report: "over 10" |
| F25 MA-5 | 7.8 | NARRATIVE (history) | |
| F26 Soyuz 18a | up to 21.3 | NARRATIVE (encyclopedia) | "up to 12-18" (NASA reference book); expected 15 |
| F27 Soyuz 33 | up to 10 | NARRATIVE (NASA reference book) | |
| F28 Soyuz MS-10 | 6.7 | called out by the commander during the descent (news report) | "nearly seven" (same report) |

Three things to hold against these figures.
1. The guide is a compilation and disagrees with the flight papers in places (MER: ~4.78 against 5.6 and 6.3;
   Genesis: ~25.7 against 27.0; FIRE II: ~77.2 against 74.3; Phoenix: it prints the pre-flight 9.3, not the
   measured 8.5). Where the guide is the only source (F06, F09, F10, F16, F18 to F23) I cannot say whether
   the figure was measured or reckoned.
2. Only F15 and F17 are said in so many words to come from an accelerometer on board. F07 and F08 had no
   accelerometer data: their "reconstructed" peaks come from the pre-flight simulation re-run with the drag
   scaled to meet the radar track, so they are close kin of the nominal figures.
3. F05's figure is the largest value in a table printed every half second; the true peak lies between rows.

## Flight by flight

### F01 MR-1A
P1 | mercury-redstone-project-tm-x-53107 | the predicted 128 miles and resulted in a capsule re-entry deceleration approximately
P2 | mercury-redstone-project-tm-x-53107 | 0.4 to 1.0 g above the predicted 11.0 g maximum. The capsule also traveled 20 miles
(P1 and P2 are two printed rows that follow one another.) How it was got: not said.

### F02 MR-2
P3 | this-new-ocean-sp-4201 | His peak reentry g was 14.7, almost 3 g greater than planned.
P4 | mercury-redstone-project-tm-x-53107 | and 124 miles farther downrange than planned. Despite re-entry forces up to 15 g's as
P5 | this-new-ocean-sp-4201 | stone was about 11 to 12 g.
(P5 is the tail of "normal reentry for the Mercury-Redstone was about 11 to 12 g".) How it was got: not said.

### F03 MR-3
P6 | this-new-ocean-sp-4201 | As the reentry loads began to build up to a peak Df 11.6 g, the oscillations also increased moderately.
P7 | this-new-ocean-sp-4201 | Shepard experienced a peak stress of 6 g during booster acceleration and less than 12 g on reentry.
P8 | mercury-redstone-project-tm-x-53107 | minutes of weightlessness and 11 g re-entry forces was used for all remaining flights.
("Df" is the text layer's misreading of "of".) How it was got: not said.

### F04 MR-4
P9 | this-new-ocean-sp-4201 | with the astronaut feeling a maximum acceleration load of 6.33 g and deceleration of 10.96 g.
This is the plan ("was to reach"). The flown figure: not found in the saved sources.

### F05 FIRE II
P10 | fire-ii-flight-parameters-tn-d-3569 | -0.74316791E
P11 | entry-vehicles-quick-reference-v4-1 | ~77.2 g fraction, 1339 W/cm² thickness & N/A
P10 is the mantissa of the largest entry in the column "Accelerations, g units" of the flight report's
Table V; on the page picture (PDF page 25, the report's page 23) the entry reads -0.74316791E 02 at flight
time 1650.25 s, 32.50 s after the entry point, height 0.38283413E 05 m, speed 0.67284304E 04 m/sec. The
neighbouring rows read -0.74252745E 02 (32.00 s) and -0.73322076E 02 (33.00 s). The text layer has the
mantissas and the exponents apart, so the quotation is the mantissa alone. The table is the output of a
three-degree-of-freedom trajectory program started from radar data (quotation C11 in conditions.md), not an
accelerometer reading. In P11 the cell is the first, "~77.2 g" (row "Peak deceleration").

### F06 PAET
P12 | entry-vehicles-quick-reference-v4-1 | 76 g thickness & N/A

### F07 Genesis
P13 | genesis-entry-reconstruction-desai | The maximum deceleration obtained from the BET is 27.0 Earth g as compared to 27.2 Earth g from the nominal pre-flight predicted entry trajectory.
P14 | genesis-entry-reconstruction-desai | For the estimate of the hypersonic portion of the flight, only two data sets were available, namely the final navigation state vector at entry interface and tracking data from the UTTR radar tracking stations.
P15 | entry-vehicles-quick-reference-v4-1 | ~25.7 g fraction, ~18% heating thickness &
BET = best estimated trajectory. The paper gives the 3-sigma spread of the pre-entry Monte Carlo as ±1.84 Earth g.

### F08 Stardust
P16 | stardust-entry-reconstruction-desai-qualls | The maximum deceleration calculated from the BET was 32.89 Earth g as compared to 32.86 Earth g obtained from the nominal pre-entry predicted trajectory.
P17 | stardust-entry-reconstruction-desai-qualls | Since, there were no on board accelerometer or gyro sensor data from which to perform a “traditional” trajectory reconstruction for the Stardust capsule entry, a Best Estimated Trajectory (BET) was calculated.
P18 | entry-vehicles-quick-reference-v4-1 | 32.89 g 22% thickness &

### F09 Hayabusa
P19 | entry-vehicles-quick-reference-v4-1 | ~53.36 g fraction, inc. 43% 2 cm
The NASA Ames paper I saved marks "Peak Deceleration" in a list of events but prints no figure. (A search
summary, not a saved source, quoted a Hokkaido University paper as giving "about 50 G"; not fetched.)

### F10 Hayabusa2
P20 | entry-vehicles-quick-reference-v4-1 | 46.3 g fraction, heating thickness & 2 cm

### F11 OSIRIS-REx capsule
P21 | osiris-rex-src-flight-mechanics-williams | During the hypersonic and supersonic phases of flight, the vehicle was expected to experience a peak heating of 720 W/cm2 and peak deceleration of 32 g’s [5].
P22 | entry-vehicles-quick-reference-v4-1 | ~32 g 0.22 Peak stag. [1200 thickness & [1.397 cm] Parachute
Both are expectations from before the flight. A flown figure: not found.

### F12 Mars Pathfinder
P23 | pathfinder-entry-navigation-braun | and a peak deceleration of 16 g approximately 70 and 78 sec after encountering the Mars atmosphere.
P24 | entry-vehicles-quick-reference-v4-1 | 16 g fraction, heating thickness & 1.27 cm polyester,
P23 is the end of a sentence that begins with the peak heating rate (the two times belong, as I read it, to the two peaks);
the paper's figure of events beside it is labelled "(reconstructed data)". (Remembered, not checked: the
later reconstruction paper of Spencer and others, 1999, gives 15.9 from the accelerometers; I did not get it.)

### F13 MER Spirit and F14 MER Opportunity
P25 | mer-edl-trajectory-desai-knocke | Peak Acceleration Earth g 5.9 5.5-6.3 5.9 5.5-6.3 5.6
P26 | mer-edl-trajectory-desai-knocke | Peak Acceleration Earth g 6.4 5.9-7.0 6.4 5.9-7.0 6.3
P27 | entry-vehicles-quick-reference-v4-1 | ~4.78 g fraction, 3.6% heating W/cm2 thickness & Band: polyester fabric
P25 is a row of the paper's Table 3 (Spirit), P26 of its Table 4 (Opportunity). The columns are: mean and
3-sigma range of the six-degree-of-freedom Monte Carlo, the same of the three-degree one, and "Reconstructed"
(the last figure). The paper speaks of "preliminary atmosphere reconstruction estimates" and says both
rovers met thinner air than forecast in the region of the peak.

### F15 Phoenix
P28 | phoenix-edl-performance-desai | Analysis of the accelerometer data revealed that Phoenix experienced a peak deceleration of 8.5 Earth G occurring at 123 s after entry interface.
P29 | phoenix-edl-performance-desai | In comparison, the pre-entry nominal peak deceleration predicted was 9.3 Earth G occurring at 121 s after entry interface.
P30 | entry-vehicles-quick-reference-v4-1 | [9.3 Earth G’s] fraction, heating thickness & Kevlar structural
The paper finds the lower and later peak consistent with a small trim angle, that is, with some lift.

### F16 Schiaparelli
P31 | entry-vehicles-quick-reference-v4-1 | 8.15 g fraction, inc. 0.11 thickness &

### F17 InSight
P32 | insight-edl-reconstruction-karlgaard | In particular the observed peak deceleration was 8.13 g’s whereas the 99% prediction was 8.1 g’s.
P33 | insight-edl-reconstruction-karlgaard | The peak deceleration during entry is 8.13 g.
P34 | entry-vehicles-quick-reference-v4-1 | 8.13 g fraction, 0.85 heating thickness & Kevlar structural
The paper puts the high peak down to thin air and to lift pointing downward; the requirement was "below 13 g’s".

### F18 Huygens
P35 | entry-vehicles-quick-reference-v4-1 | 12.36 g fraction, 12.2% thickness & TPS, 17 kg w/
P36 | huygens-trajectory-reconstruction-striepe | The maximum error during this peak deceleration period was +/- 0.6 m/s2 (or less than 0.5%); most of the error in this region was less than 0.2 m/s2 (or 0.2%).
The Langley paper shows the accelerometer's record in figures but prints no peak. P36 is the nearest it
comes: 0.6 m/s2 being less than 0.5% puts the peak above 120 m/s2 (12.2 g). That sum is mine.

### F19 to F22 Pioneer Venus
P37 | entry-vehicles-quick-reference-v4-1 | 286.4 g 8.83% Aft Peak stag. thickness &
P38 | entry-vehicles-quick-reference-v4-1 | 465.9 g fraction, 12.9% heating rate thickness & N/A
P39 | entry-vehicles-quick-reference-v4-1 | Pioneer-Venus "North Probe" experienced 466 g which was greatest for a successful probe.
P40 | entry-vehicles-quick-reference-v4-1 | 353.7 g fraction, 12.9% thickness & N/A
P41 | entry-vehicles-quick-reference-v4-1 | 227.7 g fraction, 12.9% thickness & N/A
P37 Large Probe; P38 and P39 North; P40 Night; P41 Day.

### F23 Galileo probe
P42 | entry-vehicles-quick-reference-v4-1 | ~228 g fraction, 45.4% heating thickness & Dacron
P43 | galileo-probe-nasa-science-page | It endured a maximum deceleration of 228 Gs about a minute after entry when temperatures scaled up to 28,832 degrees Fahrenheit (16,000 degrees Celsius).
P44 | galileo-probe-nasa-science-page | At maximum deceleration, as the craft slowed from 106,000 mph to 100 mph (160 kilometers per hour) it experienced a force 350 times Earth's gravity.
P43 and P44 stand on one page of NASA's and do not agree; P44 is in its "Trivia" box. (A search summary, not
a saved source, gave 250 as the design figure.)

### F24 Vostok 1
P45 | wikipedia-vostok-1 | he experienced about 8 g during reentry. (Gagarin's own report states "over 10 g".)[43]

### F25 MA-5
P46 | this-new-ocean-sp-4201 | Apparently reentry, reaching a peak of 7.8 g, had not hurt him.
For comparison, the same history's planning figures for the capsule:
P47 | this-new-ocean-sp-4201 | a normal Mercury-Atlas reentry (about 8 g) and the worst Mercury-Atlas reentry (about 16 g)

### F26 Soyuz 18a
P48 | wikipedia-soyuz-7k-t-no-39 | Instead of the expected acceleration in such an emergency situation of 15 g (147 m/s2), the cosmonauts experienced up to 21.3 g (209 m/s2).[2]
P49 | mir-hardware-heritage-rp-1357 | Reentry was brutal, with the cosmonauts experiencing up to ! 2-18 g's.
In P49 "! 2-18" is the text layer's reading of a poor microfiche; I take the print to say 12-18 and have
not seen a clean copy. The two sources do not agree.

### F27 Soyuz 33
P50 | mir-hardware-heritage-rp-1357 | As a result, Soyuz 33 made a steep ballistic reentrywith gravity loads up to I0 g's,
("I0" is the text layer's reading of 10.)

### F28 Soyuz MS-10
P51 | soyuz-ms-10-abort-cbs-news | G load is 6.7.
P52 | soyuz-ms-10-abort-cbs-news | it rapidly decelerated, subjected the crew to nearly seven times the normal force of gravity at one point.
P51 is the commander's call during the descent, as translated on the air.

### For comparison: Soyuz in its normal, lifting mode
P53 | mir-hardware-heritage-rp-1357 | Nominal descent deceleration load was 3-4 g's.
