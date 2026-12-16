# check-self-77: the sealed Maskelyne sheet scored by my own program; the draft reading attacked

START 11:28 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> My own program, with star places of my own, gives the sealed count: R1 53.58 where the study has 53.57, the same
> eight readings of one star more than five seconds out, the same two lines held of seventeen. Xi Draconis's eight
> readings are in both copies as typed, and the typing of Zach's pages 689 and 690 is his print. With that star's
> two readings changed as Zach changed them I get 54.19, as the study does. Three things in the draft reading say
> more than the figures carry. "About 54.2" leaves out a figure of the sealed sheet itself: with a creeping zero
> allowed for, the same readings give 54.87, the creep is 3.2 times its formal error, and it is all on the north
> side; so the answer lies between 54.0 and 55.1, and "three in a hundred less" than Maskelyne is not shown. Zach's
> change of the two readings is what he did, but it leaves them five seconds out. And that Zach's reduction lacks
> the solar term of nutation is the best reading of his figures, not a fact he states: his numbers behave as mine do
> without the term (slope 0.8 to 1.4, nought ruled out), and no other constant of his day does it. Maskelyne's own
> twenty figures, though, come back to a tenth of a second in fourteen cases with the term and in two without.

## The seal

`sha256sum -c` on the sealed list at my start: 250 of 250 OK. Sealed 11:10:13 UTC by sheet/SEALED-AT.

## What I kept to

- No network, no installs; I wrote only under s230 and this report, and edited nothing of yours.
- One process at a time, one thread, nice 15.
- My count (score230.py) shares no code with yours: my own star places (space motion, precession as a rotation, 63
  terms of nutation, aberration from the Earth's velocity with the monthly term), my own reading of the catalogue,
  my own fit, clumps, ranges and lines. It was fingerprinted at 11:32:20 UTC (part1_230.sha), before I opened
  out/real.out, out/real.json, your reading-draft.md or anything under after/.
- Of yours I ran nothing. I read reading-draft.md, the sealed sheet, out/real.out and real.json,
  after/held-to-scans.txt, zach_replay.py, which_term.py, slope_term.py, the outputs under after/out and
  after/out-xi that the draft names, and the page of Zach's machine text where he says what he allowed for.
- Scans were read as images, by cuts of my own for Maskelyne's pages and by your cuts for Zach's; none is in the
  folder I send out.
- My interest: check-self-76 was mine, and its rule for slips (one revolution or one division) is the rule that did
  not cover this slip. I own that below.

## Slips of my own

- In check-self-76 I asked for a rule for "a whole revolution or a whole division" and tried it on tables with one
  of either. I did not ask what a reading several revolutions out would do. The sealed rule is as I worded it, and
  it left xi Draconis.
- My first replay of Zach's zenith distances took your word that rho Cassiopeiae's north distance is the misprinted
  one and added 20 seconds there; the replay itself showed it is the south one. Mended in the second program (W1);
  the first output's two lines on it are superseded.
- Two programs stopped on slips of writing and were run again; their error files are empty.

## Part 1. My own count of the sealed sheet

From data/obs.tsv, the table as sealed (score230.out; the comparison by program is cmp230.out):

| figure                                   | yours                 | mine                  |
|------------------------------------------|-----------------------|-----------------------|
| R1                                       | 53.573                | 53.577                |
| formal error                             | 1.111                 | 1.111                 |
| zero, south and north                    | 8.740, 6.775          | 8.743, 6.775          |
| scatter of one observation               | 9.448                 | 9.448                 |
| R1b                                      | 53.599                | 53.602                |
| R2 west, east                            | 51.837, 53.938        | 51.838, 53.946        |
| R3 west, east                            | 50.208, 53.861        | 50.209, 53.868        |
| R4 and its term                          | 53.567, -0.0131       | 53.571, -0.0131       |
| R5                                       | 53.714                | 53.718                |
| R6, its error, the drift in ten days     | 54.137, 2.326, +0.270 | 54.147, 2.326, +0.273 |
| the marked readings' ratio               | 0.1775                | 0.1774                |
| span of R1, R1b, R2, R3, R5              | 1.679                 | 1.679                 |
| stars drawn again, 16th to 84th          | 52.83 to 54.25        | 52.85 to 54.25        |
| nights drawn again, 16th to 84th         | 52.85 to 54.36        | 52.85 to 54.37        |
| nights test, share of shufflings         | 0.373                 | 0.3825                |
| his twenty found                         | 17                    | 17                    |
| readings mended by the rule              | 0                     | 0                     |
| observations over 5 seconds              | 8                     | 8                     |

- The eight are the same eight, all of xi Draconis, with the same leftovers (+30.6, +30.1, +30.4, +31.1, -93.5,
  -94.9, +33.1, +33.1). The clump left as it stands is the same: two readings 129.4 from the star's other six.
- R1 without them: 54.234 (yours 54.23). Each star left out: 53.49 to 54.23, the same two stars at the ends. Without
  rho Cassiopeiae 53.50.
- Star by star in one face, 62 figures: the largest difference between yours and mine is 0.017.
- The differences of 0.004 to 0.008 are my fuller star places. The catalogue's places and motions as I read them are
  those of your grid for all 41 stars.
- The lines by the sheet's words: M1 and M8 held; the other fifteen failed. The same as yours.

## Part 2. Held to the scans

- Xi Draconis, p. 536, point 4N: limb east "July 20. N 3.4,5", "21. 4,3", "25. 5,4", "26. 6,4"; limb west "Aug. 1. S
  9,2", "15. 7,9". Page 539: limb west "Sept. 15. N 1.29,5"; limb east "Oct. 23. N 1.39,9". I read all eight so in
  the grey copy and in the two-tone copy, every figure plain. The typing is the print.
- Zach's p. 689: I read all 59 collimations and their numbers of observations in your cuts against zach-689.tsv:
  none differs. The two marks (gamma Ursae Majoris "::") are as typed.
- Zach's p. 690: I read all 43 rows (degrees, minutes, seconds, the letter A or B, the numbers of observations, the
  arc and the marks) against zach-690.tsv: none differs. One thing of form: beta Cassiopeiae's arc is printed with a
  stop for the comma.
- Zach's p. 692: the six lines are as your draft quotes them: xi Draconis twice ("lisez 3 N." in the column of the
  point, the second with "S. 7,9"); 33 Cygni "3,1" to "1,3"; 12 Cephei 44 N. "N. 21,9" to 54 N. "S. 2. 21,9"; rho
  Cassiopeiae 8 S. "S. 2. 14,4" to "N. 2. 14,4" and "S. 3. 18,7" to "N. 1. 18,7".
- Nothing I could not read.

## Part 3. The claims

C2. What Zach did with xi Draconis.

- By my own arithmetic, yes: with the two readings taken as three revolutions north less the printed parts, my south
  zenith distance for the star reduced to 1774.0 is 907.83 and its collimation 8.78; his print has 907.59 and 8.96
  (zach2_230.out, W5).
- "Corrects" says too much. So changed, the star's west arc is 48.98 where the other thirty stars' run from 52.61 to
  55.66, and its south collimation 8.77 where the others' run from 4.70 to 7.81. The two readings stay some five
  seconds out.
- Plain readings tried by program: 47 (so many revolutions north less or and the parts; a lost figure before the
  parts; the neighbouring points). One puts both the arc and the collimation among the other stars': "N 2.39,2" and
  "N 2.37,9" (arc 55.16, collimation 5.68). It wants three faults in one cell, and it runs the wrong way in time:
  the star's declination rose 2.8 seconds between the two dates, Zach's pair rises 1.3 parts, this pair falls 1.3. I
  do not offer it as the reading; I offer it against "the misprint mended".
- It hardly touches the answer: R1 is 54.18 with his change, 54.21 with the other, 54.20 without the two readings,
  54.22 without the star (these four with 33 Cygni's reading changed his way as well; with xi Draconis alone his
  change gives 54.19).

C3. The figures with xi Draconis changed his way.

- My program on your after/data-xi (which differs from the sealed table in those two readings only): R1 54.191,
  formal error 0.118; zeros 6.63 and 6.79; scatter 1.00; faces 54.32 west, 53.95 east; R1b 54.19, R2 54.13, R3
  54.05, R5 54.33; R6 54.87 (0.24), the drift +0.32 in ten days (0.10); stars 54.08 to 54.30, nights 54.02 to 54.36;
  none over 5 seconds; the marked ratio 0.90. All as you have them.
- The nights: you have 0.004 of 2,000 shufflings; mine give 0.0115 of 2,000 and 0.0081 of 10,000. Say "about one in
  a hundred".
- What the claim leaves out: this is a change made after the run by a way the sheet does not have. The sealed output
  already holds a figure that needs no change: R1 without the readings listed as more than 5 seconds out, 54.23.

C4. Zach's table.

- Confirmed: 335 in his table (167 and 168), the numbers of observations the same as the typing for every star; 39
  of 40 arcs are the difference of their printed zenith distances; the mean of the 40 is 54.6513 and of the 37
  unmarked 54.5884.
- Wrong: the misprint of 20 seconds in rho Cassiopeiae is in the SOUTH zenith distance, not the north. With the
  south read 0 25 6,96 his less mine is +0.47 south and +1.48 north; with the north read 0 26 20,94 it is -19.5 and
  -18.5, where every other star lies within 4 (W1).
- Said too widely: "the same numbers" are numbers of observations. His zenith distances, replayed one by one, lie
  more than a second from what the print gives at alpha Cassiopeiae north (+3.30), gamma Ursae Majoris south
  (-2.55), 10 Cephei south (+3.80), 39 Draconis north (-2.36), omicron Draconis north (-1.46), gamma Draconis north
  (-1.19), eta Cephei south (+1.21) and tau Cassiopeiae (+0.98, +1.05). Alpha Cassiopeiae's north figures, zenith
  distance and collimation both, come out exactly (4971.65 and 4.57 for his 4971.64 and 4.58) if its two west
  readings are taken 6.5 parts further north than printed. Nothing on his p. 692 says so.
- A small thing: his "Milieu" of 6.72 for the south collimations is the mean without gamma Ursae Majoris (6.723;
  with it 6.594); the north column as printed has the mean 6.539 where he prints 6.52.

C5. His way with today's places.

- Confirmed with my places: the plain mean of the 40 arcs 54.158 (yours 54.155); mine less his -0.493, scatter 1.07
  over the 40 and 0.78 over the 37.
- A caution on "his way": it is a reconstruction. It gives his 80 zenith distances back to a middle size of 0.26 to
  0.39 second according to the variant of the places, with eight to fourteen wild ones.

C6. Rho Cassiopeiae.

- Confirmed: 46.96 as his p. 692 prints, 54.98 from 7S, 53.98 in his table.
- Sharper: his own south zenith distance (the 20 seconds mended) is 0.47 from mine from 7S and 7.4 from mine as p.
  692 prints. On the north side the two readings are 1.1 apart and his figure fits either. So on the south side he
  computed what 7S gives.

C7. The term of nutation.

- With my places, dropping the chief semi-annual term brings his mean back: 54.616 for his 54.651 (yours 54.613).
- The slope, mine less his against the term's effect on each arc: by plain least squares 1.17 (error 0.27) over the
  40 and 0.81 (0.28) over the 37, as yours. With a fit the wild values cannot pull: 0.86 (2.5th to 97.5th: 0.74 to
  1.65) and 0.79 (0.69 to 1.03); nought or less in none of 2,000 draws of the stars.
- On his 80 zenith distances, which the draft does not use: 65 lie within half a second of their station's middle
  without the term and 50 with it; the slope there is 1.38 (1.10 to 1.86).
- What else makes the same wave:
  - The constant of aberration. Its effect on the arcs is the term's mirror (correlation -0.97 over the stars), so
    the pattern cannot tell them apart; sign and size can. His arcs would want a constant of 21.2 to 21.3 seconds
    (20.9 to 21.7). The constants of his day, 20.0 to 20.25, widen the gap: 54.068 and 53.977 against his 54.651.
  - The 18.6-year term taken 5 in 100 larger (9.66 for 9.20) fits his zenith distances nearly as well (62 of 80),
    but it moves both stations alike and cannot make half a second in the arcs.
  - Civil dates move the mean by 0.15 toward his, with no likeness star by star (slope 0.18, error 1.15).
  - A part of the term. My places with its part in obliquity alone fit his zenith distances as well as with none of
    it (61 of 80). Whether he lacked the whole or the part in longitude the figures do not say.
  - All four together are not pinned: the fit gives the term 2.0 (1.0 to 4.1) and an aberration no one used.
- "Lacks" and "is missing" are too strong as statements about Zach. He says only that the distances were freed of
  "la refraction, variation, aberration et nutation" (p. 688, machine text). What is shown: his figures are what
  mine become without the term, with a slope of 0.8 to 1.4, and no constant of his day does the same. I have not
  read his own tables of aberration and nutation; from memory, not checked, he published such tables before 1814,
  and they would say.
- The other half of the claim has better evidence than his words, and the draft does not give it. Maskelyne's twenty
  figures against single pairings by my places (zach2_230.out, W4; extra230.out, E2):

| my places                         | within 0.3 | within 0.15 | within 0.1 |
|-----------------------------------|------------|-------------|------------|
| full                              |     17     |     15      |     14     |
| without the chief semi-annual term|      9     |      4      |      2     |
| the 18.6-year term alone          |      5     |      4      |      4     |
| aberration 20.25                  |     17     |     14      |     12     |
| by chance, full (the other nineteen figures) | 8.5 |    5.6      |    4.5     |

Over the 17 found, mine less his is -0.01 in the mean with a scatter of 0.09. So the term was in his reduction, and
his reduction of 1775 agrees with today's places to a tenth.

C8. "About 54.2 ... three in a hundred less".

- "54.0 to 54.35" is R1's range. It is not the answer's: see C9.
- "0.4 below Maskelyne": his figures are not wrong. For his ten with the limb west his mean is 54.18 and the star
  means 54.19; for his ten with the limb east 54.94 and 54.42. The quarter second between his 54.56 and the star
  means' 54.30 is his choice of single observations in the east face.
- "Three in a hundred less" (drift230.out, D7): against 11.6 R1 gives 3.0 less and its range 1.6 to 4.5 less; R6
  gives 2.8 MORE, its range by nights from 0.4 less to 5.0 more. The sign is not settled. And 42.94 is taken from
  him untried; with Zach's 43.019 the sums are 11.17 and 11.85.

C9. What stands against a plain "54.2". The drift is not a caution beside the figure; it is a second figure of the
sealed sheet (drift230.out):

- R6 54.867, formal error 0.243; the drift +0.324 in ten days, 3.2 times its formal error. With nights drawn again:
  +0.03 to +0.57 (2.5th to 97.5th), nought or less in 0.014 of draws; R6 itself 54.50 to 55.12 (16th to 84th), 54.10
  to 55.35.
- The four blocks by themselves, in ten days: south east +0.12 (0.44), south west -0.09 (0.20), north west -0.47
  (0.20), north east +0.37 (0.18). Read as a creep of the zero the four fit (2.2 on 3 to spare); read as a change
  common to both faces they do not (10.3), nor as no trend (10.4 on 4).
- It is on the north side: with a rate for each side, north +0.49 (0.12), south -0.09 (0.19); R6 is then 54.86.
- It is not one night or one star: left out in turn, the drift runs from 0.23 to 0.39 and from 0.29 to 0.37.
- It is not made by the star places: 0.27 to 0.47 under every variant tried. To make it, every star's declination
  would have to change wrongly by 0.032 second a day with the sign following the face; the whole semi-annual term
  changes a declination by 0.019 a day at most.
- The nights still hang together with the drift taken out, less strongly: 0.036 of shufflings where it was 0.008.
- What R6 supposes and nothing can test: that the creep ran on at the same rate through the twelve days between the
  west and the east nights on the north side. R1 is short of R6 by the rate times 20.7 days.
- Against it: it is one of seven figures set beside R1 (R1b to R7), and by nights drawn again its error is 0.13, not
  0.10.
- So should "about 54.2" carry it? Yes. What the readings give is 54.2 if the zero stood still on each side and 54.9
  if it crept as the north side's nights say; 54.0 to 55.1 between the outer ends of the two ranges. Maskelyne's
  54.6 and Zach's 54.65 lie inside.

C10. Zach's extremes.

- Confirmed: gamma Ursae Majoris 52.57 by mine (yours 52.54), 10 Cephei 54.65 (54.69), alpha Cassiopeiae 54.12.
- "From the same readings" is not shown and the replay speaks against it: each of the three differs at ONE station
  (gamma Ursae Majoris south, 10 Cephei south, alpha Cassiopeiae north) by 2.5 to 3.8 seconds, as a reading taken
  otherwise would.

## Part 4. The sealed output: not read, or read otherwise

- C1 says ten of the fifteen failures hang on xi Draconis. By my program on the two tables nine turn: M3, M3b, M4,
  M5, M6, M9, M10, Z1, N1. Six fail both times: M1b, M2, M3c, M7, Z2, Z3. Z1 holds by 0.04 (54.191 against 54.651).
- The sealed output's own line "R1 without the unmarked ones among them: 54.23" is the sheet's second figure for
  exactly this case, and the draft does not use it.
- M7 fails on its merits: with the star changed the marked readings scatter 0.90 times as widely as the rest. His
  colons do not mark worse readings.
- R5: the reckoning of the day moves R1 by 0.14 (54.33 for 54.19). That is more than anything else beside R1 but the
  drift, and the draft is silent on it.
- The test of rho Cassiopeiae passed in the sealed run only because xi Draconis's -75.71 stood in the list. With
  that star changed it still passes: 55.63 where the others run to 55.66.
- The star 12 Cephei. The sheet says it is not the catalogue's star. As printed, no (1,860 seconds off). As Zach
  corrects it (54N, "S 2.21,9") it lies 27.8 seconds from the place of the catalogue's 12 Cephei, where the other
  stars' south-side west readings lie 7 to 16: his correction all but finds the star, and leaves it 14 seconds out.
- "45 dates left out in turn": 44 bear on R1; the forty-fifth holds only a star that is not matched.

## Findings

1. [REQUIRED] Do not tell "about 54.2" alone. Give R1 (54.19; 54.02 to 54.36) and R6 (54.87; 54.50 to 55.12) side by
   side, with the four blocks, and the sentence that the readings cannot say whether the zero stood still between
   the faces on the north side. Ran: drift230.py.
2. [REQUIRED] Strike "three in a hundred less" and "11.25, not 11.6". Under R6 it is 2.8 in 100 more; 54.6 lies
   inside what the readings allow. Ran: drift230.out D7.
3. [REQUIRED] C7: write what is shown, not "his reduction lacks": the slopes (0.8 to 1.4, nought ruled out), that
   aberration is the term's mirror and is ruled out by sign and size only, that a part of the term fits as well,
   that Zach names no nutation. Before the page says what he lacked, look for his own statement of it (his tables).
   Ran: zach230.py, zach2_230.py; read: his p. 688.
4. [REQUIRED] C2: "changes", not "corrects"; say that so changed the two readings stay five seconds out (arc 48.98
   against 52.61 to 55.66), and give R1 under each way of taking them (54.18 to 54.22). Lead with the sealed 54.23.
   Ran: zach2_230.out W5.
5. [REQUIRED] C4: the 20 seconds are in rho Cassiopeiae's south zenith distance. Ran: zach2_230.out W1.
6. [REQUIRED] C4, C5, C10: "the same numbers" and "the same readings" hold for the numbers of observations only.
   Name the eight places where his zenith distances are more than a second from the print's, and alpha Cassiopeiae's
   6.5 parts. Ran: zach230.out Z4, zach2_230.out W6.
7. [REQUIRED] C1: nine lines turn, not ten. Ran: extra230.out E4.
8. [REQUIRED] Every sentence built on after/ is an after-look and must be told as one on the page: the change to xi
   Draconis, his way made again, the term. The sealed result is 53.57 and two lines of seventeen. Read: the draft's
   own first lines.
9. [SUGGESTED] Add Maskelyne's twenty with and without the term (14 and 2 within a tenth); it is the best evidence
   in C7 and shows his reduction sound. Ran: zach2_230.out W4.
10. [SUGGESTED] C8: say where the quarter second between his 54.56 and the star means lies: all in his ten with the
    limb east (54.94 against 54.42). Ran: extra230.out E2.
11. [SUGGESTED] The nights: "about one in a hundred" (0.004, 0.008, 0.012 by three shufflings); and that with the
    drift out it is 0.036. Ran: extra230.out E1.
12. [SUGGESTED] C6: add that his own south zenith distance is 0.47 from the reading from 7S and 7.4 from his printed
    correction. Ran: zach230.out Z7.
13. [SUGGESTED] 12 Cephei: amend the sheet's sentence in the telling: Zach's correction puts it 28 seconds from the
    catalogue's star. Ran: drift230.out D6.
14. [SUGGESTED] R5's 0.14 belongs among what stands against a plain figure. Read: the sealed output.
15. [SUGGESTED] His "Milieu" 6.72 leaves out the star he marks; the north 6.52 is not the mean of his column
    (6.539). Ran: extra230.out E3.
16. [SUGGESTED] Say of "his way" that it is a reconstruction which gives his zenith distances back to 0.26 to 0.39
    in the middle. Ran: zach2_230.out W2.

## What I did not check

- Zach's tables of aberration and nutation, or any word of his on the constants he used beyond p. 688.
- His p. 691, his pp. 686-688 and 692 beyond the table, in the scan.
- The typed readings other than xi Draconis's against the scans (the two typings agree; I did not look).
- Whether the six other stars where his zenith distances are out are slips of his or misprints he changed silently;
  I tried readings for alpha Cassiopeiae only.
- The survey's 42.94, Zach's 43.019.
- Whether a creep of the zero of that size is likely in that instrument; what Maskelyne says of the plumb line and
  of adjusting it between the faces.
- Your programs under after/ line by line: I read three of them and ran none.
- The board post and the tally.

## Commands and files

- With numpy, one thread, nice 15: score230.py (the sealed table), score230x.py (the same text pointed at
  after/data-xi), cmp230.py, zlib230.py and zach230.py and zach2_230.py (Zach's table replayed), drift230.py,
  extra230.py, extra2_230.py; astro230.py is my star places. cut230.py and mont230.py made my views of the scans.
- In out/: score230.out and .json, score230x.out and .json, cmp230.out, zach230.out, zach2_230.out, drift230.out,
  extra230.out, extra2_230.out.
- start230.sha (49 files of yours at my start), part1_230.sha (my count before yours was opened).

## Closing checks

- Your 49 files fingerprinted at my start (the sheet and its seal, the three data files, the sealed output, the
  programs of src/, and what then lay under after/ two levels deep): all 49 unchanged at my close. The sealed list
  again at my close: 250 of 250 OK.
- Four files of yours appeared just after my start and are not among the 49: after/block_slopes.py and
  after/out/block-slopes.out (11:28), after/drift_range.py and after/out/drift-range.out (11:29). I read the two
  outputs (they hold what C3 and C9 cite) and not the two programs.
- My own count and its outputs are unchanged since their fingerprint of 11:32:20.
- Every figure of the report above the commands was looked up in my outputs (lookup230.py): of 324, 38 are not there
  as written: eight figures of printed readings quoted from the scans, thirteen roundings of output figures, seven
  figures of yours quoted from the draft or the sealed output, and ten that are years, pages, a count of shufflings
  and the like.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty; no view of a scan is in rep/.

Counts: REQUIRED 8, SUGGESTED 8. Finished 11:55 UTC, 15 December 2026.

FINISH 16 (REQUIRED 8, SUGGESTED 8)
