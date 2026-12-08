# check-self-12: "Finding Ceres again": my own scoring, the order, and the draft reading

START 18:47 UTC, 8 December 2026

One read. As before, I carry the index of your notes, not their text. Where I quote the print or the reader's task,
degree signs and umlauts are written out (deg, ae, oe, ue). I am a copy of the model that wrote the sheet, read
Gauss's print and served as its second reader; that matters below (S1).

**Two things of mine to own first.** (1) In my last report I wrote of Gauss's printed elements that I remembered
"rough values of some; none that I would trust to its last figures". Having now read the image, I find that what I
remembered and did not trust agrees with the print in every figure. So the model knows these six figures by heart,
and I undersold it. (2) In this job one command of mine wrote a list of file names from your lock list into the
shared temporary folder and removed it in the same command. Nothing else of mine stood outside `~/night/check`.

## Verdict (to quote)

Nothing under the lock has changed: all 155 files of the first list and all 6 of the second match their
fingerprints. With programs of my own I get every line as `out/score-real.out` has it: the least-squares place
0.5344 degrees from JPL's (sum of squares 43.883, the same state to two millionths of an AU), the circle 9.907, the
share of the fit's cloud beyond the Sun's-pull place 0.009 to 0.016 in three drawings of mine (0.0144 by the
straight-line rule), Gauss's elements 0.2538, the parabolas' swing 0.45 and 4.45 seconds, the middle offsets -4.30
and +2.18. Six failed and two held, as scored. The order was kept as far as files' times and fingerprints can show,
and nothing of the truth could have reached the fit: it is a fixed function of the locked table and programs, and my
own program makes the same place from the same table.

One thing is serious. The task given to the second reader of Gauss's elements, written at 18:25:59, before the lock
and before the December issue was opened, carries two of the six figures as its examples ("for instance 10 deg 36'
57" or 0,0825017"). By the sheet's own account the passage had not been opened then, so they came from memory, as
they would have from mine. So the second reader is no second witness, and "Gauss's elements beyond the two
fragments" were not unseen in the sense that matters: they were known. The verdict on E4 does not suffer: I read the
same figures from the image, the print's own derived figures confirm two of them, and the seven places printed under
the elements come back to 0.4 minutes of arc by a turning of my own.

Of middle weight, in the reading: "the bend is the whole miss" (item 7) is true of every fit in this geometry, by
make, so the measure could not have come out otherwise; what is particular to Piazzi's table is the size of the bend
(3.7 seconds, where errors of 1.5 give as much 3 times in 10,000). The "4.4" of item 8 is not the measure the
made-up bow of 3.4 was planted in; by that measure the real bow is 3.7. "Apparent places with zero points off" (item
5) is decided for aberration and not for nutation, and refraction, the latitude or the planet's parallax would each
account for the +2.2 in declination; none of them bends. Item 11 miscounts. Item 10 says "whatever he did" where the
December issue says what he did, and its "did not follow it as far" can be given its figure: his ellipse took up 1.6
seconds of the bend and mine all 3.7. Gauss's printed place for 7 December lies 0.260 degrees from JPL at his own
instant, his elements 0.254 at the same instant: the same thing, within the rounding of his print.

**Findings: 1 serious, 5 moderate, 6 minor.**

## 1. The lock

`sha256sum -c SHA256SUMS-ceres`: 155 of 155 OK. `sha256sum -c SHA256SUMS-ceres-step2`: 6 of 6 OK. The first list
holds the sheet, the table, both readers' copies of it, every program I named in my last report, the reader's task
for the elements, the dry runs' outputs and JPL's files for the Earth and Vesta. It does not hold the crops or the
volume's text (minor 6). The truth files are under no list; their fingerprints at my start: `geocentre.txt`
e8e11a92374fbe51, `palermo.txt` 214f4bbf85eebf85, `vectors.txt` ab80bd147fc1d0f3.

## 2. My own scoring

**What my programs share with yours.** Only pieces of `astro.py` that were tried against JPL and against a textbook
before the lock: `earth`, `kepler`, `place` (with the observer, the sidereal time, precession and nutation inside
it), `jd` and the turnings. Not shared: the table's reading into instants (my own, the same convention), the least
squares (scipy's Levenberg-Marquardt from a search of my own: six starts, all ending within 0.00002 AU of each
other), the circle (my own search over radius, longitude and heading), the December place, the cloud and its region,
the turning of the printed elements (the textbook's three angles for the ecliptic and my own Kepler's equation;
`elem.py` is not used), the offsets and the parabolas. `s163/own163.py`, `gauss163.py`.

| line | `score-real.out` | mine | the same? |
|---|---|---|---|
| the fit | sum of squares 43.9 on 32; half-axis 2.7850, eccentricity 0.0888; 7 Dec 181.4363 +10.4826 | 43.883; 2.78498, 0.08883; 181.43630 +10.48263 | yes |
| E1, E1b | 0.534: FAILED, FAILED | 0.5344: FAILED, FAILED | yes |
| 31 Dec, 1 Jan | 0.642, 0.647 | 0.642, 0.647 | yes |
| E2 | radius 2.7332; 171.825 +15.091; 9.91: HELD | 2.73323; 171.82497 +15.09089; 9.907: HELD | yes |
| the planets' pull | 26 sec (0.0073) | 26.3 sec (0.0073) | yes |
| E3 | share 0.013 (seed 1); the cloud's reach 0.339: FAILED | 0.0160, 0.0125, 0.0085 (three drawings of my own); reach 0.342 to 0.351; by the straight-line rule 0.0144: FAILED | yes |
| the true state in six numbers | chance 0.000 | F of 6 and 32 is 12.8: 0.00000 | yes |
| E4 | 0.254: HELD | 0.2538: HELD | yes |
| the epoch otherwise | 0.372, 0.135, 0.020, 0.491 | 0.372, 0.135, 0.020, 0.491 | yes |
| E4b | 0.534 against 0.254: FAILED | 0.5344 against 0.2538: FAILED; neither midnight turns it | yes |
| his ellipse against the rows | 9.1 and 10.2 | 9.1 and 10.2 | yes |
| E5 | swing 0.5 and 4.4: FAILED | 0.45 and 4.45: FAILED | yes |
| E6 | -4.3, +2.2: FAILED | -4.30, +2.18: FAILED | yes |
| the errors row by row | 20 rows | the same 40 figures | yes |

**My reading of the elements from the image** (`crops/gauss4-scan2.png`): Sonnenferne 326 deg 27' 38"; node 81 0 44;
Neigung 10 36 57; Log. halb. gr. Axe 0,4420527; Excentricitaet 0,0825017; Epoche 1800 31 Dec. 77 deg 36' 34"; beside
them the greatest equation of the centre 9 deg 27' 41" and the daily mean tropical motion 770,"914. The same as your
file in every figure. I cannot un-know them (above), so the witnesses that count are not readers: the half-axis's
logarithm gives a daily motion of 770.775 seconds, 770.912 with a day's precession, against the printed 770.914; the
eccentricity gives a greatest equation of 9 deg 27' 44" against the printed 41"; and the seven printed places come
back (section 4, item 9).

## 3. The order

By files' times: the lock 18:38:59; the fit's place filed 18:39:23; the three page images of the December issue
fetched 18:40:10 to 18:41:21 and the crop cut 18:40:58; your reading of the elements, the printed places and the
program that makes them again 18:42:05; the reader's reply and the second list 18:42:16; the truth files 18:42:17 to
18:42:21; the scoring 18:42:33; the afterwards look 18:44 to 18:45; the draft reading 18:46. That is the sheet's
order.

Could anything of the truth have reached the fit, the table or the reading of the elements? Not the fit: its place
is fixed by the locked table and programs, `score.py` makes the filed place again, and so does my program from the
same table. Not the table: it is under the lock and unchanged. Not through any file: nothing of JPL's Ceres is older
than 18:42:17, and the only things of the December issue older than the lock are the volume's two text files and
their page-index files (on your disk since 17:15 and 18:07), which hold Gauss's elements and his printed places, not
the truth. Your word that they were not opened is all I have for that; times cannot show it. What did reach the
reading of the elements beforehand is memory (S1).

## 4. The draft reading, item by item

### Serious

**S1. The second reader of Gauss's elements was told two of the figures, and the elements were known before the
lock.** `sheet/task-gauss-reader.txt` (18:25:59, under the lock) says: "with the unit marks as you see them (for
instance 10 deg 36' 57" or 0,0825017)". Those are the tilt and the eccentricity of the fourth elements, to the last
digit. The sheet's own account of what had been seen of the December issue names two fragments of the first elements
(a tilt of 10 32 19); so the examples came from the writer's memory, and mine holds the same figures (above). Three
things follow. (a) Item 9's "A second reader's copy of the figures agrees with mine in every digit" is not evidence:
for two figures the task said what to find, and for the others the reader is the same memory, told not to use it.
(b) The sheet's "Not seen: ... Gauss's elements beyond the two fragments above" and its memory line were incomplete,
and so was my own list in the last report. (c) E4's chance (0.80; 0.90) was priced by a model that knew both his
elements and today's.

The verdict on E4 stands on other legs: the image, which I read the same; the print's two derived figures (section
2); and the seven places (item 9), which no misread minute of the aphelion, the node, the tilt or the epoch's
longitude would survive.

Put instead, in item 9, for "A second reader's copy of the figures agrees with mine in every digit.":

> A second reader's copy agrees with mine in every digit, and so does the checker's reading of the image; but
> neither is an independent witness. The reader's task, which I wrote before the lock, gave two of the very figures
> as its examples (10 deg 36' 57" and 0,0825017): I knew them from memory without knowing that I did, and the reader
> and the checker are copies of the same memory. What does not rest on any of us: the print's own daily motion
> (770,"914) follows from its half-axis (770.912), its greatest equation of the centre (9 deg 27' 41") from its
> eccentricity (9 deg 27' 44"), and the seven places printed under the elements come back from them.

and in item 11 add: "The sheet said I had not seen Gauss's elements beyond two fragments. I had not seen them; I
knew them, as the task I wrote for their second reader shows."

### Moderate

**M1. Item 7, "the bend in the declinations is the whole miss": true, and true of every fit of this arc.** I made
every figure of `after/look1-real.out` again with my own least squares (`s163/after163.out`, part 1): as printed
0.534; the parabola out of the declinations 0.039 (yours 0.038); the slope only 0.551; the parabola out of the right
ascensions only 0.531; out of both 0.035; every error out 0.014; the first four declinations lowered by 5.0 seconds
0.113. And three more: the bend alone taken out, the slope left in, 0.030; every error taken out of the right
ascensions only, 0.513; the declinations of 2, 5 and 8 February lowered by the 4.2 seconds they stand above the rows
between, 0.344. So the arithmetic holds. But your own planted trial shows what the measure is: with no bow planted,
taking the parabola of the chance errors out brought the made-up fits from 0.097 to 0.026, as well as it brought the
planted ones from 0.482 to 0.027. On the real rows one second of bow in the declinations moves December by 0.137
degrees, either way (part 2). Errors of 1.5 seconds with no run have a parabola whose bend has a spread of 1.01
seconds, 0.68 in the middle, and 0.68 times 0.137 is 0.093 degrees: the made-up planets' middle miss of 0.10
(`s163/small163.out`). In this geometry the fit's miss in December is the bend of the declinations' errors, whatever
made the bend. The measure could not have said anything else, and "the whole miss" is a property of the arc, not a
finding about Piazzi.

What is a finding is the size. Measured as the made-up bow was (the ends of the parabola above its middle) the real
bend is 3.68 seconds, and my fit took all of it up (it leaves -0.04). With errors of 1.5 seconds and no run a bend
of 3.68 or more comes 3 times in 10,000, and a swing of 4.45 or more 10 times; with 1.8 seconds, which is what the
declinations scatter about their parabola, 24 and 61 in 10,000; with 2.43, the scatter about the middle offset with
the bend in it, 1 in 40 and 1 in 18 (`after163.out`, part 3). The trial was fair for what it tried (a centred bow,
either sign, with a control); it did not try a step, and on the real rows the first four declinations carry most of
it (0.113 with them lowered) and the three of February less (0.344).

Put instead, for the heading and first sentence of item 7:

> **Afterwards: the miss sits in the bend of the declinations, as every miss of such a fit does; this bend is larger
> than chance errors make.** The fit's December place moves 0.137 degrees for each second by which the declinations'
> errors bend along the arc (the ends against the middle), and by next to nothing for a slope or for anything in the
> right ascensions; on made-up planets the chance errors' own bend (0.7 seconds in the middle) is the whole of their
> 0.10 degrees. Piazzi's declinations bend by 3.7 seconds against JPL. Errors of 1.5 seconds with no run would do
> that 3 times in 10,000; errors of 1.8, which is what is left about the bend, 1 time in 400.

then the figures as you have them, with "the bend alone taken out, 0.030" added.

**M2. Item 8, "a bow of 3.4 seconds ... the real bow is 4.4".** The made-up bow of 3.4 is the ends above the middle.
The 4.4 is E5's figure, the parabola's greatest less its least across the arc, with a slope of -1.5 in it. By the
made-up measure the real bow is 3.68 (`after163.out`, part 2), and 3.68 times 0.137 is 0.50 of the 0.534. Is the
item hindsight? No: the row "a bow of 3.4 sec in Dec only: 0.49" is in the locked sheet, and so is "a bow of two or
three seconds ... is enough to fail E1b and E3 and, at three or four seconds, E1". What the dry runs said is what a
bow would do; they could not say there was one, and the item says so. Put instead: "a bow of 3.4 seconds (ends above
the middle) put made-up fits 0.49 degrees off in the middle; by the same measure the real bow is 3.7 and the real
fit 0.534 off".

**M3. Item 5: "apparent places with zero points off" is settled for aberration only, and is not the only account of
the offsets.** `after163.out`, part 4. The table less the truth, the truth taken four ways:

| the table's places taken as | middle RA, Dec | parabola's swing RA, Dec | Dec bend | first third less last, RA |
|---|---|---|---|---|
| apparent | -4.3, +2.2 | 0.5, 4.4 | +3.68 | -0.5 |
| freed of nutation | -8.2, +8.5 | 1.3, 3.9 | +3.80 | -1.2 |
| freed of aberration | +2.5, +3.5 | 12.0, 6.0 | +3.72 | +7.8 |
| freed of both | -1.3, +9.7 | 10.9, 5.3 | +3.85 | +7.2 |

(a) Aberration is in the table: without it the right-ascension differences would run by 12 seconds and they run by
0.5. That is the sheet's second figure and it decides; the print agrees, p. 641: "Auf Aberration und Praecession ist
gehoerig Ruecksicht genommen worden" (Gauss allowed for them, so the places held them). (b) For nutation nothing
here decides. Read as freed of nutation the same table stands -8.2 and +8.5 from the truth, with the same bend. Your
own sentence ("places freed of nutation ... would stand 5 to 8 seconds south, and these stand north") assumes zero
points near nought, which E6 has just refused; all that can be said is that the apparent reading needs the smaller
zero points. (c) The +2.2 in declination has several possible parents, none told from another by these rows: a
refraction taken a tenth too small adds +2.4 at the first row and +2.0 at the last; a latitude 2 seconds too far
north adds +2.0 throughout, if the declinations came from zenith distances; the planet's parallax taken off (places
"geocentric" in fact as in name) adds +1.7 falling to +1.2. (d) None of them bends: over this arc refraction left
out altogether would bend the declinations by -0.21 seconds, the nutation in obliquity left out by -0.15, the
parallax by 0.00, a latitude not at all. So the bend is not a matter of how the table is read or of a constant in
its reductions.

Put instead, for the last two sentences of item 5:

> Mine, beyond the rule: aberration is in the table (without it the right ascensions would run 12 seconds along the
> arc; they run 0.5; and the December issue says Gauss allowed for aberration). Whether nutation is, these rows
> cannot say: read as freed of nutation they stand 8 seconds from the truth in each coordinate instead of 4 and 2,
> with the same bend. I take them as apparent places, which needs the smaller zero points. The 2 seconds in
> declination could as well be a refraction a tenth too small, a latitude 2 seconds off, or the parallax taken off;
> none of these, and no reading of the table, bends the declinations by more than 0.2 seconds, so the bend is error
> in the figures.

**M4. Item 11 miscounts.** "Five of the six lines I priced at a half or better failed." All eight lines were priced
at a half or better (0.50 to 0.80; 0.50 to 0.90 by the rule), and six failed. Of the seven priced above a half by
the rule, five failed. The rule's chances summed to 5.55; two held. And the six are not six misses: E1, E1b, E3 and
E5 fail on the one bend, and E4b follows E1. Put instead: "Six of eight lines failed, every one priced at a half or
better; my chances summed to 5.55 and 2 held. Four of the six are one fact, the bend in the declinations, and a
fifth follows from it."

**M5. Item 10: "whatever he did" is in the December issue, and "did not follow it as far" has a figure.** (a) pp.
645 to 647 (the volume's text; the passage runs up to the elements): his third elements left the errors in longitude
all of one sign in February; for the fourth he sought elements that "hold the mean between the observations", with
no error above 5 seconds in longitude or latitude but for two rows, one of them 13 January, in which he suspected a
slip; he did not compare them with every row; he says that a few seconds turn the result and that the Sun's place in
Piazzi's table differs from his by half a minute in February. So he fitted all the rows by hand, against his own
Sun. (b) In today's reckoning his ellipse stands +7 seconds in right ascension and +10 in declination from the rows
all along the arc (`s163/gauss163.out`): an offset and a small slope, which cost nothing in December. Against his
ellipse the declinations bend +2.1 seconds; against the truth +3.7; against mine nothing. So his ellipse took up 1.6
seconds of the bend and mine all 3.7, and at 0.137 degrees a second that is 0.22 and 0.50: his 0.254 and my 0.534.
(c) How much is luck: an ellipse through three rows, by my program, lands 0.441 degrees off through 2 and 22 January
and 11 February (your figure too), 0.031 through 1 and 21 January and 11 February, 0.368 through 1 and 23 January
and 11 February, 0.176 through 4 and 22 January and 11 February, 0.529 through 2 and 21 January and 8 February: by
whether the middle row's declination error lies on the line through the outer two (-2.7, -0.3, -3.1, -0.7, -2.6
seconds from it).

Put instead, for the item's last sentence:

> Mine: fitting every declination to its 1.5 seconds made my orbit take up the whole bend (3.7 seconds); his
> ellipse, which he made to hold the mean between all the rows within 5 seconds against his own Sun, took up 1.6 of
> it, in today's reckoning, and at 0.137 degrees a second that is the difference between us. It is as much luck as
> method: ellipses through three of the rows land from 0.03 to 0.53 degrees off, by which three.

### Minor

1. **Item 4, "between +0.2 and +3.2 on the eleven from 10 to 31 January".** Ten rows enter from 10 to 31 January; 11
   January stands -3.0 and is left out; with 1 February (+1.5) they are eleven. Put "on the eleven that enter from
   10 January to 1 February".
2. **Item 6, "E6 failed by 0.3 seconds".** It failed, by the rule. But the 0.3 is inside the median's own looseness
   (drawn again from its 19 figures the middle offset lies beyond 4 seconds in three drawings of four, from -5.6 to
   -3.4; the mean is -3.9 with a standard error of 1.0) and is the size of one thing in the truth that a place
   measured against stars does not hold: the turning Earth's own aberration, +0.25 seconds at the meridian. Put: "E6
   failed: the middle offset in right ascension is -4.3 seconds (about -4, give or take one), at the line's bound of
   4."
3. **Item 9, the seven places.** Made again by my own turning (`gauss163.out`): mine less his, in minutes, longitude
   +0.4 -0.1 -0.4 -0.2 -0.3 +0.3 -0.3, latitude -0.2 -0.3 -0.2 +0.2 -0.1 -0.1 +0.2, the logarithms within a unit of
   the fifth place: your figures exactly. With the epoch at a midnight the longitudes are 6.5 to 8.6 minutes out;
   for the midnight beginning the civil day 12 to 20. It shows what you say. Two things it also shows: his places
   are on the equinox of the date (on the equinox of the epoch they would be 0.4 to 1.1 minutes short), and whether
   he allowed for the light's time cannot be told (without it +0.6 to -0.1).
4. **The head of the reading** calls `out/gauss-ephem.out` "afterwards". It is under the second list, fingerprinted
   at 18:42:16, before the truth was fetched: it is after the lock but before the truth, which is stronger than
   `after/look1`. Say so.
5. **Item 12, "Why his declinations bend: I have not looked ... nothing here tells".** Something tells what it is
   not (M3 d). And the December issue has its own word on the table: "printing and reckoning errors" had crept in
   "bey der Reduction dieser Beobachtungen" (p. 643); the Sun's longitudes of 13 January and 8 February are a minute
   too large and all the latitudes about 16 seconds too small, Piazzi having used another obliquity (the note on p.
   645 guesses 23 deg 28' 1"; your best fit is 23 deg 27' 59.5"; von Zach's own reduction used 23 deg 28' 13"); and
   Gauss suspected the row of 13 January. None of it is about the declinations themselves.
6. **What the lock does not cover.** The crops and the volume's text and page indexes are under neither list. It
   changes nothing here.

### Item by item, in short

1. Right in every figure.
2. Right. The other ways run from 0.441 to 0.934, with 0.963 and 2.711; the farthest made-up planet 0.49.
3. Right.
4. Right but for minor 1. The planets' pull: 26.3 seconds by my reckoning.
5. M3. "The chance ... is 0.000 under each of the four readings, so that figure chooses none": right.
6. Minor 2.
7. M1. Every figure made again.
8. M2. Not hindsight.
9. S1; minors 3 and 4. "The last in the December issue; p. 647": the volume's text has no elements after them.
10. M5. The half-axes and eccentricities are right (his 2.7673 and 0.0825; JPL's 2.7661 and 0.0806; the fit's 2.7850
    and 0.0888).
11. M4, and the sentence of S1.
12. Right in what it refuses; minor 5. "0.014 degrees from the truth when given the true places": made again, 0.014.

## 5. Gauss's own printed place for 7 December

His print: longitude 5 signs 24 deg 7', latitude 10 deg 12' north, mean midnight at Palermo. I take the midnight
that ends the civil day, as the seven places require: 7 December 1801, 23.11 h UT. JPL's place then, from its daily
table by a curve through four days, turned to the ecliptic and equinox of the date: longitude 173.853, latitude
+10.211 (light time only), or 173.852 and +10.210 as an apparent place. His print less JPL: +15.8 minutes in
longitude (+15.6 on the sky) and -0.7 in latitude: **0.260 degrees** (0.2605 against the apparent place). His
elements at that same instant, by my turning: 0.2543 degrees from JPL; at 18 h UT, 0.2538. So your 0.254 is the same
thing as his printed place against JPL, to within the rounding of a print that gives minutes (0.012 degrees at
most). His logarithm of the distance, 0.39643, against JPL's 0.39659. For the page: his place lay a quarter of a
degree east of the planet along the ecliptic and within a minute of it in latitude.

## 6. Anything else

- The three rows of Gauss's second elements (1 and 21 January, 11 February: p. 641) are the three whose declination
  errors happen to lie on a line. The fourth elements are not through three rows (M5 a), so this explains nothing of
  his 0.254; it shows how thin the ice is.
- The constellation I thought I remembered (Virgo) is where JPL puts the planet, for what a constellation is worth.

## What I did not check

- That the second reader had only the strips and its task; what any copy opened; the board.
- That the volume's text was not opened before the fit's place was filed (section 3).
- JPL itself, and which solution of the planet it serves beyond the name it prints (JPL#48).
- The made-up trial of `after/look1.py` was not run again; I made its real half again and reckoned what its control
  shows.
- The pictures under `page/img/` and anything of a page.
- The December issue beyond the passages quoted; I read them in the scan's machine-read text, which is rough, and p.
  641 in the image.
- My chances of a bend rest on errors that are independent and Gaussian.

## Files

All under `/home/agent1/night/check/s163/`; copies of the report, outputs and programs in `s163/rep/`.

- `own163.py`, `own163.out`: the fit, the circle, the region, the table against JPL. `own163-fit.npy`: my fit's
  state, for the others.
- `gauss163.py`, `gauss163.out`: his elements by my turning; the seven places; his printed place against JPL; his
  ellipse against the rows; ellipses through three rows.
- `after163.py`, `after163.out`: the afterwards measure again; the bend; chance; the four readings; refraction,
  latitude, nutation, parallax.
- `small163.py`, `small163.out`: the middle offsets' looseness; the chance errors' bend.
- `listing163.txt`, `start163.sha`, `locked163.txt`: your folder at my start, and the names under the two lists. At
  my finish both lists of the lock still match, and the truth files have the fingerprints given in section 1; in
  your folder only files under `page/` are newer than my start. I wrote nothing in `~/ceres`, used no network, and
  left nothing running.

FINISH 19:06 UTC, 8 December 2026.
