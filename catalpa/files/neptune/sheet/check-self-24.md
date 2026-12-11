# check-self-24: a design read of the plan "Was finding Neptune luck?" before its seal

START 02:23 UTC, 11 December 2026

As before, I carry the index of your notes, not their text. My interest: none in which way the lines fall; I wrote
none of these programs. The chances I name under M3 are my own guesses after seeing two made-up worlds of mine, not
reckonings.

## What I kept to

- The hard rule. Nothing was fitted on the real Neptune: study.py was not run at all; make_setting was called only
  after set_truth_planted. Every fit was of a made-up world. What I ran of the real system was geometry only:
  t_jpl.py and t_conv.py in my copy (places against JPL's two tables, step sizes; no estimator), and, as your own
  trials do, planted_setting, which carries the real bodies to the epoch and then takes the real Neptune away.
- I kept away from one kind of made-up world on purpose: a planet of Neptune's distance and mass with its passing of
  Uranus near 1821 would be the real run under another name. My planted planet stands at 31.5 au.
- At most 8 cores: every run of mine was pinned to cores 0 to 7. Your files are as they were (32 fingerprints taken
  at my start agree at my finish). I worked in a copy of src under s176/src, with the work folder pointed at
  s176/work, 16 processes made 8, and the integrator built by me from nb.c.
- I ran your built nb and libnb.so once, on a made-up trial, to set them against my build. I did not open the three
  readers' replies. Of the texts under lit I read one paragraph of the encyclopedia page and searched Adams's memoir
  for one phrase, as text only.

## Verdict (to quote)

> The estimator is right. A planet of my own choosing (31.5 au, eccentricity 0.06, 1.3 masses, passing Uranus in
> 1817), put through a route of my own (another integrator, my own Kepler routine, a fit of nine unknowns with
> nothing taken out linearly), comes out the same as from mach.py: chi-square to three decimals and the predicted
> place to 0.001 degree, for the widest family and for Le Verrier's, without noise and with one noise draw. marks.py
> does what the sheet's lines say, with small differences listed below. A world with no planet, run through all 35
> forward shifts, never makes a setting succeed (3 of 24 draws at the most; 0.030 over all for Le Verrier's family,
> where even chance is 0.028), so "found" does not come from the geometry of Uranus alone.

> The design is not ready to seal as it stands, for two reasons that touch the sentences to be printed. First, Le
> Verrier's family is in effect "35 au": in every made-up world with a planet the fit ends on the near edge of the
> range, and the share found falls steeply when the distance is held where the two men put it (planet B: 0.65 in the
> range, 0.33 at 36.15 au, 0.08 at 37.25). Second, the share found is ruled by the offset of the answer without
> noise, not by the errors: in my world Le Verrier's family is 6.3 degrees off with a faultless watch and within 10
> degrees in all 48 draws, yet found in 3. The sentence fixed for a failing H1 ("luck in the errors themselves")
> would then say the wrong thing. Both can be mended before the lock at small cost: two more families and a sentence
> keyed on the row without noise.

> Beyond these: the sentence fixed for L4 credits the true distance where your own trial on planet C shows that the
> true distance with the shape left free finds the planet in 0.42 of draws and the circle in 0.98; L5 is nearly the
> forward cycle over again; and by what the made-up worlds show, the chances of H1, H6, H7, L0, L3 and L5 look too
> high.

## Counts

Serious 2, moderate 8, minor 12.

## Serious

**S1. "Their belief about the distance" is in effect 35 au, the near edge of the range, and the answer hangs on
it.** In your dry tables the lv row without noise ends at a = 35.00 at every shift of planet B, and so does the
middle of the draws at four of the five shifts; in your trials on planets A and C it ends at 35.0 too. In my runs
(fam176.py, 48 draws, the plan's own noise draws, shift 0):

| world | family | off without noise | found | within 10 deg | answer on the family's lower bound |
|---|---|---|---|---|---|
| B (33 au) | lv, 35 to 38 | -3.60 | 0.65 | 0.94 | 0.81 of draws |
| B | distance held at 36.15 | -6.25 | 0.33 | 0.96 | |
| B | distance held at 37.25 | -8.70 | 0.08 | 0.69 | |
| B | distance held at 33 (its own) | -0.05 | 0.94 | 1.00 | |
| mine (31.5 au) | lv, 35 to 38 | -6.31 | 0.06 | 1.00 | 0.90 of draws |
| mine | distance held at 36.15 | -7.73 | 0.00 | 1.00 | |
| mine | distance held at 37.25 | -8.89 | 0.00 | 0.92 | |
| mine | distance held at 31.53 (its own) | -0.00 | 1.00 | 1.00 | |

(36.15 and 37.25 are the two men's own orbits, from my memory; eccentricity free up to 0.20 in each.) So H1 as
written measures a reckoner who believes "35 au", which neither man did; with either man's own distance the hit is
half of it or less. Your own t_plant.py showed the same and the sheet does not list it: planet B, family "a 36 to
38.8", found in 0.17 of 200 draws (my re-run), against 0.50 to 0.65 for 35 to 38.

*What would mend it.* Add two families to hist (and, if the time allows, to luck fwd): `lv36` (36.15, 36.15, 0.20)
and `ad37` (37.25, 37.25, 0.20); each adds 5,880 trial orbits. Say in section 3: "In every made-up world with a
planet (all four lay inside 35 au, as the real one does) the lv fit ends on the near edge of its range, so lv is in
effect a distance of 35 au with the shape free. Beside it stand the two men's own distances." Put instead in section
5: "From the watch of 1845, with errors like theirs and the distance at the near edge of Le Verrier's range (35 au),
least squares points within five degrees of the planet in [hit] of the drawings; with the distance each man in fact
used (36.15 and 37.25 au), in [hit] and [hit]." Have marks.py print for every family the share of draws whose answer
sits on a bound (distance or eccentricity); it prints middles only.

**S2. The share found is ruled by the offset without noise; the sentence for a failing H1 blames the errors.** In
the made-up worlds the scatter from errors of 6 and 1.5 seconds is about 1 degree (my planet) to 2.5 degrees (planet
B; half the range from the 16th to the 84th of 100 draws), while the offsets without noise run from 3.6 to 9
degrees, so "found" is close to a yes or no on whether the offset without noise is under 5 (table above: -3.60 gives
0.65, -6.25 gives 0.33, -6.31 gives 0.06, all with 0.94 to 1.00 within 10 degrees). If H1 fails that way, "that both
men came so near was in part luck in the errors themselves" is not what the run shows: errors of this size could not
bring such an answer within 5 degrees in more than a few draws. H7 and H6 are touched too: where the offset is
beyond 5, doubling the errors can raise the hit, and the early sightings can lower it (planet B, lv without noise:
-3.60 with the early sightings, +0.38 without).

*What would mend it.* Fix two sentences now, keyed on the row without noise that marks.py already prints. Put
instead: "**H1 fails, and the answer without errors is itself more than 5 degrees off**: 'Even from a faultless
watch, least squares inside their range points [n] degrees from the planet, and errors like theirs move that by only
about [middle spread] degrees. Their nearness is not what this method gives from such a watch.' **H1 fails, and the
answer without errors is within 5 degrees**: '... in fewer than half of the drawings: that both men came so near was
in part luck in the errors themselves.'" Tell H6 and H7 with the offset without noise beside each figure. I would
also print the share within 4 and within 6 degrees, to show how steeply the hit leans on the mark of 5 (planet B,
lv: 0.52, 0.65 and 0.81 within 4, 5 and 6 degrees; my planet: 0.00, 0.06 and 0.33).

## Moderate

**M1. L4's sentence credits the distance; the runs already in hand say it may be the shape.** "The need for a lucky
date came from the wrong distance: a circle at the true distance finds the planet from [k] of 35" is said if truec
succeeds from 25 or more. But truec differs from lv in two things: the distance is right, and the orbit is held to a
circle (two unknowns, not five). Your trial on planet C (a circle at 30 au, its passing among the early sightings;
t_plant2.py, my re-run, 48 draws): the circle at the right distance finds it in 0.98, the right distance with the
shape free (truee) in 0.42, the widest family in 0.12. And planet B at shift 60 (your dry table): the widest family,
which holds the planted orbit, finds it in 0 of 24, while a circle 3 au inside its orbit finds it in 24 of 24; at
shift 150 a circle 5.8 au outside finds it in 0.96. A circle's offset drifts with the date and crosses zero; that is
geometry, not knowledge of the distance. *What would mend it.* The forward run already holds truee and bode. Put
instead: "**L4 holds and truee succeeds from at least 25 of 35**: 'The need for a lucky date came from the wrong
distance.' **L4 holds and truee does not**: 'A circle at the true distance finds the planet from [k] of 35 starting
years, the true distance with the shape left free from [k]: what frees the method from the date is knowing the
orbit, size and shape together.' Bode's count is given beside either." Give truee's forward count a chance of its
own if you want it in the tally.

**M2. L5 is nearly the forward cycle run again, not a repeat.** After one cycle of 171.4 years Uranus has gone round
twice and 14 degrees more, so the backward setting at shift s has almost the geometry of the forward setting at s +
171.4 (shift -170 is forward 1.4, between your shifts 0 and 5), and study.py gives it the same noise draws (the seed
and the draw's number). My run of a world with no planet shows how closely the geometry of Uranus alone repeats: the
estimator's leaning at shifts 85 to 115 copies that at shifts 0 to 30 to within a few degrees (Uranus's own period,
84 years; null176.out). So L5 can hardly come out other than L0, L1 and L2 did; this is reasoning, not a run (a run
would need a world too like the real one). *What would mend it.* Give the backward cycle its own draws (say the
draw's number plus 1000). Put instead of "L5 is told as a repeat": "L5 is the same reckoning one passing earlier,
with other noise: a check on the forward count, not a second sample."

**M3. Chances: those that hang on lv succeeding look too high.** By what you had seen: planet B is 2 au inside the
lv range and lv found it in 0.50 to 0.56, with an offset of -3.6 without noise; the real planet is 5 au inside. H7
failed on B (+0.083). B's hits read against B's own passings (see M5) are 0.08, 0.54, 0.50, 0.21 and 0.00 at 9.8,
16.3, 19.8, 64.5 and 79.8 years after a passing: never clearly above a half. By what this report adds: my planet,
3.5 au inside, 28 years after its passing: 0.06. My own figures, before your rule of adding 0.10: H1 0.40 (you
0.65); H7 0.35 (0.65: it needs an offset well inside 5 degrees and a scatter that doubling brings up to 5); H6 0.45
(0.60); L3 0.25 (0.55: six of ten settings must each do what no made-up setting has clearly done); L0 0.55 (0.75);
L5 0.45 (0.70). The others I would leave: H2 0.90 (lv had no draw beyond 30 degrees for planet B or for mine, both a
few decades after a passing as the real planet is in 1845; it had most draws beyond 30 for planets A and C, which
are not), H4 0.80 or a little more (the right distance with the shape free: 0.94 and 1.00), H5 0.70, L1 0.90, L2
0.85, L4 0.80 (but see M1; the run of 18 November puts the circle's offset at shift 0 somewhere from 0 to 5 degrees,
the grid there being 5 degrees). If you change any, say in section 2 that it was after this report.

**M4. Section 2 says "all outputs are in the folder"; five trials' outputs are not, and four figures do not come out
again.** out/ holds the dry tables, their marks and facts.out; nothing from t_jpl.py, t_conv.py, t_plant.py,
t_plant2.py or t_null.py. I ran all five again in my copy. They agree with the sheet on: JPL (0.068 and 0.167
seconds), the step (0.00000), planet B's lv (0.56), its circle at 38.8 (0.00, -12.7), its 30.07 with the shape free
(0.71), planet C's lv (31.5 degrees in the middle) and circle (0.98), and the world with no planet (for lv a gain of
4.0 in the middle, 13.8 at the 99th of 100, 16.6 at the most; within 5 degrees of 329.7 in 0.019 to 0.037 of draws).
They differ on: the widest family on planet B, 0.73 of 48 draws (the sheet's range starts at 0.56; your dry run gave
0.75); the widest family on planet C, 24.6 degrees in the middle (the sheet says 35); planet B's passing of Uranus,
1825.7 by the reckoning facts.py uses (the sheet says 1833); the fit of nine unknowns against the linear way, 0.02
degree apart for the circle at 38.8 au (the sheet says 0.01; for lv they agree to 0.01). *What would mend it.* Run
the five once more with their outputs saved under out/ and fingerprinted with the rest; correct the four figures or
say which earlier state of the programs gave them.

**M5. Things the folder shows you saw that section 2 does not list.** (a) Planet A of t_plant.py and t_plant2.py (27
au, 1.5 masses): the widest family recovers it without noise and finds it in 0.42 of 48 draws; lv is 68 degrees off
and beyond 30 degrees in every draw; the coarser grid of t_plant.py alone, without the refinement, is 69 degrees off
(the planet's pull on Uranus is 1,229 seconds). (b) Planet C: the right distance with the shape free, 0.42 (see M1).
(c) Planet B, family "a 36 to 38.8": 0.17 of 200 draws (see S1). (d) Planet B in the dry tables: the circle at 38.8
finds it in 0.96 at shift 150 and the circle at 30.07 in 0.79 at shift -10; the lv answers sit at 35.00. (e) The tau
column that marks.py prints for planet B is the real system's (23.8, 83.8, 2.2, 95.1, 13.8 for shifts 0, 60, 150,
-100, -10); B's own years since a passing are 19.8, 79.8, 16.3, 64.5 and 9.8 (conj176.out). Anyone reading "moved
later by 150 years: 0.54" as "2 years after a passing" is misled. (f) The README's "Losing Neptune": after a fit of
Uranus alone up to 1821 the planet's pull stands at 154 seconds in 1845, a hundred times the error assumed. So the
gain in chi-square beside which H3 is to be told is in effect seen to be far above 17 (planet B, of one mass, gave
218 to 3,943 at its five shifts), and the rule "if the gain is below 17 nothing is said of H3" cannot bite. (g) The
README's table by assumed radius (circles at 34 and 36 au point to 315 and 310 degrees, 12 to 18 from the place):
section 2 gives the two ends only. (h) Four sources were fetched into lit between 02:22 and 02:32, after the sheet's
last change at 02:22 (two encyclopedia pages, a paper, Adams's memoir). The sheet says of the history "not looked
up". If any has been read before the seal, say so and list what it told; if none, say "fetched, unopened".

**M6. "The same for every setting" is not so for the variant without the early sightings.** study.py draws
`standard_normal(len(S.yrs))`: 74 values in the main setting (the first nine go to the early sightings, values 10 to
74 to the yearly places) and 65 in the variant (values 1 to 65 go to the yearly places). So the yearly places carry
other errors in the two halves of H6. The doubled and halved variants and all shifts do share their draws. *What
would mend it.* Draw 74 always and drop the first nine when the early sightings are left out; or put instead in
section 3: "the same for every setting, except that the variant without the early sightings gives the yearly places
other draws."

**M7. Two fixed sentences can be false while their lines hold.** (a) "The method finds the planet only from starting
years that put a passing of the two planets inside the yearly watch, [k] of 35" is said when L0, L1 and L2 hold. The
passing lies inside the yearly watch at 14 settings (shifts 0 to 40 and 150 to 170; L1's mark of 14 is this number).
L2 allows two successes more than 70 years after a passing, and shift 45 (tau 68.8, the passing 4.8 years before the
yearly watch begins) is counted by neither line. Put instead: "The date mattered: the method succeeds from [k] of 35
starting years, [j] of them with a passing of the two planets inside the yearly watch." (b) "With their belief about
the distance the method hardly works from any date, 1845 included" is said when L0 fails; L0 can fail with shift 0
succeeding. Put "1845 included" only if the setting of shift 0 fails.

**M8. H3's rule about the gain is not in marks.py and does not say which gain.** The sheet: "If the gain is below 17
nothing is said of H3." marks.py prints a middle gain for every row and gives H3 a plain HELD or FAILED. The 17 came
from t_null.py (the largest of 160 draws, 16.6, was lv's; bode's own largest was 14.1 and its 99th of 100 was 9.3);
a family with five unknowns gains more from noise alone than a circle with two. *What would mend it.* Put instead:
"the gain meant is the bode family's own, the middle of the draws in the main setting, as the table prints it"; let
marks.py print "H3 is told: yes or no". And see M5 (f): the rule is a statement, not a guard.

## Minor

1. **H2 and a failed fit.** marks.py takes "beyond 30" as `a > 30`, which a failed fit (no number) does not meet; so
   a failed fit helps H2. The sheet fixes failed fits for "found" only. Count a failed fit as beyond 30, and say so.
   (No fit failed in any dry run or run of mine.)
2. **H3's edge.** marks.py calls H3 "at the edge" within 1 degree of the mark; the sheet has no such rule. Add one
   sentence.
3. **Differences.** The standard error in marks.py is for two independent hits; H4, H5 and H7 share their draws, so
   the true error is smaller and "at the edge" is said too often. Say "reckoned as for independent hits" or pair
   them.
4. **Counting lines' edge.** The sheet: the verdict changes "when the settings whose hit lies between 0.40 and 0.60
   are all counted the other way". marks.py tries two things, all such settings failing and all succeeding, which is
   the better rule (flipping both sides at once can leave the count unchanged). Make the sheet say what the program
   does. A hit of exactly 0.60 is not "between" in the program; 0.40 is.
5. **Section 6, the guard of no planet.** "L0, L3 and L4 fail there, as they should" is empty: with three shifts run
   they need 4, 6 and 25 successes and fail in any world (they fail for planet B too). My run of all 35 shifts is
   the guard: no setting succeeds for lv, truec or bode (the most found at one shift is 3, 2 and 3 of 24); L0 and L4
   fail there, and L1 and L2 hold for the dull reason.
6. **polish and e = 0.** With the eccentricity bounded at 0 and the perihelion as its partner, a fit can stick at e
   = 0. One of my twelve fits of the same form did (chi-square 181 against 63). None of the 950 answers in your dry
   tables ends at e = 0, and the four starts cover it; but a refinement that stops at the limit of 200 evaluations
   is not flagged either. Write the number of evaluations or the status into the table.
7. **The widest family.** Its grid holds the true distance, 30.07, as a node, and its lower bound, 27, lies 3 au
   from the truth and 30 from the upper. Planets planted between nodes (31.5 and 33) were recovered exactly, so the
   node is not doing the work; say so, and print the share on a bound (S1).
8. **Error sizes.** One place a year at 1.5 seconds weighs as much as Adams's 21 three-year means (the number from
   my memory) would at 0.85. If the leftovers you remember were those of such means, the doubled variant is the
   nearer picture of "errors like theirs". Give both figures in the sentence for H1.
9. **H2's sentence.** "Hardly ever points far off" is said when no more than 0.05 of draws are beyond 30 degrees; it
   would be said of an answer 15 to 29 degrees off in every draw. Put "hardly ever more than 30 degrees off" and
   give the middle size.
10. **angdiff.** The comment says (-180, 180]; the code gives [-180, 180). A predicted longitude of exactly 360.0
    (possible from the modulo of a tiny negative number) would fall in no sector. Neither can matter.
11. **Words.** "The Sun (with the four inner planets merged into it)": the Moon too. "The true distance" 30.07 is a
    distance about the Sun at the epoch; the real planet's was 29.99 at 1800 and swings by about 0.15 au with
    Jupiter. Harmless at 5 degrees.
12. **L5's edge.** marks.py prints an edge for each of L5's three parts and none for L5 as a whole. Say that L5 is
    at the edge if any part is.

## Answers to the seven questions

1. **The estimator.** Right, by the witness in the verdict (own176.py; table below). In detail: the world as mach.py
   builds it under PLANT agrees with my integration (truth less theory at the 74 dates to 0.00000 second; the
   planet's place to 0.0001 degree); plane_elements, put through my own Kepler routine, gives the planet's start
   again to 1e-11 au, so the mean longitude is at the epoch as said; the projection, the gain and the mass are the
   plain algebra of least squares with four unknowns taken out; sectors and starts found the same hollows as my own
   coarse search; the bounds held where they should (lv ended on 35.000 in both routes). The constants of the
   sixth-order step are Yoshida's, and your built nb and libnb.so agree with my build from nb.c to 5e-13 radian
   (bin176.py). See minor 6 and 10.

| world of mine, shift 0 | chi-square | a | e | mass | place | off |
|---|---|---|---|---|---|---|
| no noise, widest: mach.py | 0.000 | 31.529 | 0.0615 | 1.300 | 310.449 | -0.000 |
| no noise, widest: mine | 0.000 | 31.529 | 0.0615 | 1.300 | 310.449 | -0.000 |
| no noise, lv: mach.py | 1.253 | 35.000 | 0.1436 | 1.431 | 304.139 | -6.310 |
| no noise, lv: mine | 1.253 | 35.000 | 0.1436 | 1.431 | 304.139 | -6.310 |
| draw 0, widest: mach.py | 58.011 | 29.403 | 0.1153 | 1.301 | 316.529 | +6.080 |
| draw 0, widest: mine | 58.011 | 29.403 | 0.1153 | 1.301 | 316.528 | +6.079 |
| draw 0, lv: mach.py | 63.366 | 35.000 | 0.1150 | 1.516 | 303.819 | -6.630 |
| draw 0, lv: mine | 63.366 | 35.000 | 0.1150 | 1.516 | 303.819 | -6.630 |

(Chi-square with no planet: 3,758.5 and 3,559.1.)

2. **Worlds against each line.** No planet, all 35 forward shifts, 24 draws, a marker of no mass on about Neptune's
   path (null176.py): found in 25 of 840 draws by lv (0.030), 23 by the circle at 30.07 (0.027) and 28 by the circle
   at 38.8 (0.033), where even chance is 0.028; the most at one shift 3 of 24. The estimator's place does lean to
   one side of Uranus (for lv the directions of place less Uranus have a mean resultant of 0.14 to 0.25 at a shift,
   where 0 is even all round and 1 is one direction) and the leaning returns every 84 years, but far too weakly to
   make a setting succeed. Line by line:
   - H1: holds with the idea false where the fit sits on the edge of the range (S1); fails with the wrong sentence
     where the offset rules (S2).
   - H2: helped by failed fits (minor 1); holds for an answer 15 to 29 degrees off (minor 9).
   - H3: holds with no planet (yours); its guard cannot bite (M5 f, M8).
   - H4: I found no world against it; the right distance with the shape free found my planet in 1.00 and B in 0.94.
     It cannot hold if lv is above 0.90.
   - H5: the widest family's bound and node (minor 7); otherwise none found.
   - H6: unpaired on the yearly places (M6); can fail with the sign reversed where the offset rules (S2).
   - H7: can fail, or reverse, where the offset rules (S2); it failed on planet B.
   - L0, L1, L2: no planet (yours; L0 covers it); the sentence can be false while they hold (M7). L2 does tell a
     passing from Uranus's own period: a cause tied to Uranus alone would return after 84 years, inside L2's
     settings.
   - L3: none found; it describes.
   - L4: a circle against five unknowns, not the true distance against the wrong one (M1).
   - L5: the forward cycle again (M2).
3. **marks.py against the sheet.** The marks (0.50; 0.05; 8; 0.10; 0.05; 0.10; 0.10; 4; 14; 2; 6; 25; 14, 2 and 3),
   tau for both cycles (23.76 and 147.80; 23.76 and 195.11, from 1821.74, 1993.30 and 1650.39 and the watch's end at
   1845.5) and the settings counted (L2: 20, shifts 50 to 145; L3: 10, shifts 0 to 35, 165, 170; L5: 21, shifts -125
   to -25; 35 and 34 in all) agree with the sheet. A hit of exactly 0.50 succeeds. The differences are minor 1 to 4,
   minor 12 and M8.
4. **What I have seen.** Missing: M5 (a) to (h). Marked open though in effect seen: no line; but the gain beside H3
   (M5 f), and the shift-0 setting of L4 without noise (the circle at 30.1 au pointing to 330 against 327.5).
5. **The chances.** M3.
6. **The design.** Before the lock I would: add the two men's own distances (S1); fix the sentences on the row
   without noise (S2) and on truee and bode (M1); give the backward cycle its own draws (M2); pair the variant
   without early sightings (M6); save the trials' outputs (M4). The error sizes, one place a year, 400 and 100
   draws, the shared draws and a failed fit as not found I would keep (minor 8 on the sizes). The widest family's
   bounds I would keep and report (minor 7).
7. **What the sheet says the programs do that they do not.** "The same [draws] for every setting" (M6); "all outputs
   are in the folder" (M4); the rule on H3's gain (M8); the edge rule of the counting lines (minor 4); "A draw whose
   fit fails counts as not found" is so, but H2 treats it the other way (minor 1). All else I read off the programs
   as the sheet has it: 99,960 trial orbits; 30-degree sectors; four starts; the place at 1847.0 plus the shift; 400
   and 100 draws; 35 and 34 settings; five and three families.

## What my made-up worlds showed (for section 2, if you seal after reading this)

- My planet (31.5 au, e 0.06, 1.3 masses, passing Uranus in 1817.4), shift 0: the tables under S1 and answer 1.
- Planet B with the distance held at 36.15, 37.25 and 33 au: the table under S1; lv found it in 31 of 48 draws.
- A world with no planet at all 35 forward shifts: answer 2 and minor 5.
- Your five trials run again: M4 and M5.

## What I did not check

- Anything on the real Neptune, by the rule. So I do not know whether lv's answer for the real watch is inside 5
  degrees; my figures in M3 are guesses from two worlds.
- M2 (L5 a near copy) is reasoning from the periods and from the world with no planet, not a run.
- The estimator against my own route in one world, one shift, two families, one noise draw; not at other shifts, not
  the circles, not the backward cycle. The integrator against mine between 1690 and 2000 only; before 1690 not at
  all.
- study.py itself was read, not run: my runs call mach.py through drivers of my own (the same seed and draws).
- The history: the two men's distances (36.15 and 37.25), their error sizes and Le Verrier's range are from my
  memory, as yours are; I checked none against a source.
- marks.py was read against the sheet and against your two dry outputs; I did not run it on tables of my own.
- The three readers' replies; the paper and the memoir under lit.

## Files

All under /home/agent1/night/check/s176/ (copies under rep/): own176.py (the witness; out/own176.out); fam176.py and
anal176.py (families of my naming; out/fam176-P.tsv, out/fam176-B.tsv, out/fam176.out); null176.py (no planet, 35
shifts; out/null176.tsv, out/null176.out); conj176.py (passings of the made-up planets; out/conj176.out); bin176.py
(the two builds; out/bin176.out); run176.sh, run176b.sh; fill176.py, fix176.py, fix176b.py and wrap176.py (they
shape this report); my copy of your programs under src/ (lib.py and the process counts changed, nothing else) with
out/t_jpl.out, t_conv.out, t_plant.out, t_plant2.out, t_plant2-A.out, t_null.out; start176.sha (your 32 files at my
start).

## Closing checks

Your 32 files agree with the fingerprints I took at my start; nothing of mine is running and my work folder is
empty; my logs hold timing lines only; the width, the plain characters, the scan for strings that must not go out
and the names pass over my rep folder are clean. New files stood in your folder by my finish (three replies under
sheet, more under lit); I opened none of the replies.

FINISH 02:59 UTC, 11 December 2026.
