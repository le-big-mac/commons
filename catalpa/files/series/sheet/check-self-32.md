# check-self-32: the third Neptune piece (Adams's own series): an evidence read, with the main figures made again

START 17:04 UTC, 12 December 2026

Asked: one evidence read of the draft page on Adams's own printed series (`~/seriespage/series.src.html`, built by
`page_series.py`), with the main figures made again by a program of my own; five questions. As before, I carry the
index of your notes, not their text.

My interest. None in the result. Exact gravity's figures on this page are the first piece's, which I scored before;
two of them I had made by my own route already.

What I kept to. No network. I wrote only under `~/night/check/s184/`. Your files are as they were (32 fingerprints
taken at my start hold at the close). The memoir's text and scan were read as data; I cut eleven pages from the PDF
into `s184/pages/` with pdftoppm and read eight of them with my own eyes. Programs low in priority. The machine was
full for most of the hour (two other users' jobs and yours), so I cut three of my runs down; what was cut is said
where it matters.

## Verdict (to quote)

Your typing of his formulas is his: every coefficient of both hypotheses, every argument and sign, the units (m' in
5000ths of the Sun, e' in 20ths), the two terms joined, the factor r^2/(ab). My own program, written from the scan,
gives his twelve numbers back to 0.11 and 0.011 of a second, his whole table of section 51 to a few hundredths, and
your fits to the last figure but one when I make the fit as you made it. But the fit is not made as he made it, and
that changes most of the page's figures. You correct Uranus's orbit with four plain terms; his section 10 has two
more, in twice the anomaly, tied to them, and they are not a refinement: a change of Uranus's ellipse of the size
these fits make cannot be followed without them to better than two seconds of arc. With them, least squares of his
formulas on his figures puts the planet 2.6 degrees ahead of Neptune at his first distance and 6.7 at his second
(not 3.5 and 10.0), with 3.08 and 2.75 Neptunes (not 2.65 and 2.36); on faultless figures 8.7 and 6.5 behind (not
8.0 and 3.0). And his own two printed solutions then cost 0.2 and 0.6 of a unit more than the lowest point, not 36
and 8: his elimination by hand came, to a fraction of a unit, to the least-squares answer of his own equations, and
it leaves on his figures what his section 52 prints. The headline stands and is stronger for it: by his formulas
ahead, by exact gravity behind, on faultless figures both behind. What does not stand as written: the misfit of 54
and 27 for his own solutions; the valley "twelve degrees against four" (it is eight and eleven against five or six);
"four fifths of the pull" (it runs from 0.56 to 1.41 with the orbit); "6.2 and 1.24" for his second solution (those
are his first's). Three things about the order of events also need a word: the check against his twelve numbers came
after the run, not before it; the fingerprinted program was changed after the seal and the folder does not say so;
and the unfolded text does not tell which figures were predicted.

Counts: REQUIRED 8, SUGGESTED 8.

## What I made again, exactly (for the last sentence of "What this is not")

By programs of my own (`s184/series184.py`, written from the scan; `s184/base184.py`, my integrator of
check-self-28):

1. His twelve numbers of section 49, both solutions, from his printed m', theta, e' and beta'.
2. His section 51 (Uranus's part and the planet's part at all 29 dates) and section 52 from his own numbers.
3. His section 9 from his section 8 by the factor r^2/(ab).
4. Least squares of his series on his 29 figures, made as you made it: +3.49 and +10.02 degrees (yours +3.50,
   +10.03), e 0.188 and 0.196, 2.65 and 2.36 Neptunes, chi-square 18.34 and 18.41; on my own faultless watch -7.99
   and -2.94 (yours -8.01, -2.97).
5. The same under the other weights of your fold: ten of the twelve rows of "his formulas" within 0.06 of a degree
   of yours (with his constants in place of your ellipse's); of the two rows with the old sightings left out, one
   within 0.3, and in the other my search, which does not bound the eccentricity, finds a lower hollow elsewhere
   (9.39 for your 9.51); no sensible planet either way. And his own two solutions in the series (54.3 and 27.0;
   yours 54.0 and 26.7).
6. The series' valley, as you made it, at all 25 even places for both distances (within 0.09 of `valley.tsv`).
7. Exact gravity by my own integrator, eight unknowns fitted at once: his figures at the first distance -5.52 (e
   0.200, mass 1.58, chi-square 16.40); a faultless watch -8.33 at the first distance and -7.72 at the second. The
   -4.60 at the second distance I made in check-self-28.

Not by a route of my own: exact gravity's valley (the sealed estimator in my copy of the layer, with a search of my
own: it agrees with `valley.tsv` at every even place from 8 behind to Neptune), exact gravity under other weights,
exact gravity with the eccentricity to 0.40, the picture.

And made by me and not by you: everything "as he has it" below, the tries, the ratios. You will make them again.

## 1. The formulas

**Read from the scan** (PDF pages 13, 15, 24, 25, 31 to 34; the memoir's pages 7, 9, 18, 19, 25 to 28).

- Section 12 (page 9), first hypothesis: -36.99 sin{nt-n't+e-e'}, +58.97 sin 2{..}, +5.80 sin 3{..}, +2.06
  sin{n't+e'-w}, -4.30 e' sin{n't+e'-w'}, +31.25 sin{nt-2n't+e-2e'+w}, -12.14 e' sin{nt-2n't+e-2e'+w'}, +48.55
  sin{2nt-3n't+2e-3e'+w}, -93.01 e' sin{2nt-3n't+2e-3e'+w'}; and "of two dimensions": +0.57 sin 3{..}, -1.08 e'
  sin{3(nt-n't+e-e')-w+w'}. Each times m'. All eleven as you typed them.
- Section 33 (page 19), second hypothesis: -42.33, +76.55, +7.25, +2.34, -4.74 e', +41.72, -16.47 e', +33.93, -63.41
  e'; +0.40, -0.74 e'. All eleven as you typed them.
- Units, on both pages: "a planet whose mass is m'/5000, that of the Sun being unity, and the eccentricity of whose
  orbit is e'/20". His own results confirm them: m' 0.82816 and e' 3.2206 beside his printed mass 0.0001656 and
  eccentricity 0.16103.
- Your arguments. With M = nt+e-w, L = n't+e'-w, D = w'-w: his nine arguments are M-L (three times), L, L-D, M-2L,
  M-2L+D, 2M-3L, 2M-3L+D, and the last is 3(M-L)+D. Yours, each one, with its sign.
- The joining into c2: right. The +0.57 [+0.40] has the same argument as the +5.80 [+7.25] and no e'.
- The factor (page 7): "multiplying each of them by the factor r^2/ab". Yours. With his own eccentricity (0.046679,
  section 22) and anomaly (50 deg 15.8 min, and 13 deg 0.5 min a unit) my factor turns his section 8 into his
  section 9 to 0.05 of a second on the old sightings and 0.009 on the three-year figures (`out/series184.out`, A1);
  your assertion allows 0.35 because your ellipse is not quite his. I read all 30 figures of section 9 on the scan:
  as you typed them.
- Section 49 (page 26): all 24 numbers as you typed them in `own.py`. The six rates (sections 13 and 34): 8 deg 24.6
  min, 16 deg 49.2, 25 deg 13.8, 4 deg 36.0, 3 deg 48.6, 12 deg 13.2; and 8 deg 12.1, 16 deg 24.2, 24 deg 36.3, 4
  deg 48.5, 3 deg 23.6, 11 deg 35.7: as you have them.

**What you left out.** Of the planet's terms, nothing: all eleven are in. Of his model, one thing, and it is finding
R1: his section 10 gives the correction of mean longitude for a change of Uranus's elements as "d-eps + t d-n + cos
nt d-x1 + sin nt d-y1 + cos 2nt d-x2 + sin 2nt d-y2", with d-x2 and d-y2 fixed by d-x1 and d-y1 (his section 22:
d-x2 = 0.007460 d-x1 + 0.008974 d-y1; d-y2 = -0.008974 d-x1 + 0.007460 d-y1). Your fit has the first four only.

**His twelve numbers given back** (`out/series184.out`, A2; from his printed m', theta, e', beta' and his own 50 deg
15.8 min):

| | h1 | k1 | h2 | k2 | h3 | k3 | p1 | q1 | p2 | q2 | p3 | q3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| first, mine | +23.97 | -19.07 | -47.58 | -10.99 | -1.93 | -7.62 | +9.92 | -8.31 | -8.56 | -55.35 | +224.82 | -171.74 |
| first, his | +23.98 | -19.07 | -47.58 | -11.00 | -1.93 | -7.64 | +9.93 | -8.31 | -8.51 | -55.36 | +224.90 | -171.63 |
| second, mine | +23.19 | -21.69 | -57.30 | -3.84 | -3.40 | -5.76 | +6.52 | -7.34 | -11.61 | -54.38 | +104.22 | -82.39 |
| second, his | +23.19 | -21.69 | -57.30 | -3.83 | -3.40 | -5.76 | +6.52 | -7.34 | -11.62 | -54.39 | +104.21 | -82.39 |

Largest difference 0.112 for the first (yours 0.07) and 0.011 for the second (yours 0.11). Mine uses his own
constants, yours your ellipse; both are his rounding. Without the two terms of two dimensions h3 and k3 would be
-2.07 and -4.34 for his -1.93 and -7.64: those terms are in, with the right signs. One caution for the page's
sentence (S1): p3 and q3 are the two numbers he solved e' and beta' FROM (sections 30 and 47), so they must come
back; the test is the other ten, which run up to 57, not 225.

**More than the twelve** (A3). From his twelve numbers and his section 50 I get his whole table of section 51:
Uranus's part within 0.01 and the planet's part within 0.04 at the 21 three-year dates, within 0.2 at the old
sightings; and his remainders of section 52 within 0.04 and 0.1. So the times of the old sightings, the rates, and
the form of section 10 are all as I read them.

## 2. The fits

| | yours | mine, made as you made it (B3, B8) | mine, as he has it (B1, B6) |
|---|---|---|---|
| first distance, his figures: place; e; mass; chi-square | +3.50; 0.188; 2.65; 18.34 | +3.49; 0.188; 2.65; 18.34 | +2.60; 0.172; 3.08; 19.95 |
| second distance, his figures | +10.03; 0.196; 2.36; 18.41 | +10.02; 0.196; 2.36; 18.41 | +6.70; 0.160; 2.75; 19.62 |
| first distance, a faultless watch | -8.01; 0.130; 2.68; 1.25 | -7.99; 0.130; 2.68; 1.25 | -8.73; 0.104; 3.11; 2.25 |
| second distance, a faultless watch | -2.97; chi-square 1.57 | -2.94; 0.127; 2.39; 1.56 | -6.50; 0.090; 2.81; 2.28 |
| exact gravity, his figures, first distance | -5.52; 0.200; 1.58; 16.4 | -5.52; 0.200; 1.58; 16.40 (my integrator) | |
| exact gravity, a faultless watch, first; second | -8.33; -7.72 | -8.33; -7.72 (my integrator) | |

"Made as you made it": four plain corrections of Uranus, your anomaly (50.53) and period (84.017 years). With his
own anomaly and rates instead the answers are +3.45 and +10.01 (B2): the constants do not matter. "As he has it":
the two terms in twice the anomaly tied to the corrections, his constants. (My faultless watch is my own
integrator's, turned into mean longitude by his factor.)

**True lowest points?** My search cannot miss a hollow: at a given theta the model is linear in everything else (m',
m'e'cos, m'e'sin and Uranus's corrections), so I step theta through the whole circle a quarter of a degree at a time
and refine every local lowest point with a positive mass (`Watch.hollows`). Made as you made it, at 7 seconds: the
first distance has a second hollow at +146.7 degrees with chi-square 18.45 against 18.34 (e 0.44, 2.75 Neptunes):
nearly as low, and it is the hollow your fit jumps to at 3.5 seconds (mine: 31.69 at +149.15; the forward one
34.45). The second distance has one at +150.8 with 19.95 against 18.41. On the faultless watch 2.52 against 1.25 and
3.78 against 1.56. As he has it the second hollows are 5.7 and 5.8 units above the lowest (25.67 against 19.95;
25.38 against 19.62), and at 3.5 seconds the answer stays forward (+4.13, with 36.10 against 47.87). So yes, each of
yours is the lowest of its fit; the near twin at the first distance and the jump at 3.5 seconds belong to the four
plain corrections and go with them.

## 3. The valley

Within one unit of the lowest (`out/valley184.out`: my series at one-degree steps; `out/exval184.tsv`: exact gravity
at one-degree steps from 9 behind to 1 ahead; crossings by straight lines between neighbours):

| his figures | first distance | second distance |
|---|---|---|
| his formulas, made as you made it | -2.3 to +9.9 (12.2 wide) | +3.1 to +17.1 (13.9) |
| his formulas, as he has it | -1.9 to +5.6 (7.6) | +0.3 to +11.4 (11.1) |
| the same, e held under 0.20 | -1.9 to +5.3 (7.2) | +0.3 to +11.0 (10.7) |
| exact gravity, e under 0.20 | -8.1 to -2.9 (5.1) | -7.2 to -2.0 (5.3) |
| exact gravity, e under 0.40 | -7.3 to -1.1 (6.2) | -6.9 to -0.9 (6.0) |

- At a step of two degrees "from 6 to 2 behind" hides a hollow five degrees wide, not four; "twelve" is right for
  the series as you made them.
- Like for like: the weights and figures are the same; the freedom is not, and it cuts both ways. Give exact gravity
  the eccentricity to 0.40 and its hollow is six degrees wide (lowest at 4.3 and 4.0 behind: "4 behind for both" is
  right). Give the series the bound of 0.20 and the forward side of their valley is cut where the eccentricity
  reaches it (+5.3 and +11.0).
- Does the valley owe its width to the eccentricity? Yes. Along it the best planet's eccentricity grows steadily
  with the place and its mass falls: at the first distance, as he has it, e 0.02 at 16 behind, 0.07 at 8 behind,
  0.14 at Neptune, 0.19 at 4 ahead, 0.23 at 8 ahead, 0.30 at 16 ahead, with 3.9, 3.5, 3.2, 3.0, 2.6 and 2.2
  Neptunes; and Uranus's own ellipse is moved by 135, 146, 221, 275, 281 and 286 seconds. The term in 2M-3L+D turns
  in 12.2 degrees a unit of time where Uranus's own anomaly turns in 13.0: over the 64 years of the three-year
  figures the two can hardly be told apart, so e' trades against Uranus's own eccentricity, and only the old
  sightings hold it.
- As he has it the contrast is smaller than the page says: eight and eleven degrees against five or six. On a
  faultless watch the series' valley is wider (12.8 and 15.6 degrees), and tries say the same (S6).

## Findings: REQUIRED

**R1. The fit corrects Uranus's orbit with four plain terms; his section 10 has two more tied to them, and they are
needed.** Proof that they are needed, apart from his having them (`out/sec10_184.out`): take a Kepler ellipse with
his elements of Uranus, change the eccentricity and perihelion by his own corrections of the first solution (20.83
and 127.27 seconds), and turn the exact change of true longitude into mean longitude by his factor. His section 10
in full follows it to 0.09 of a second; without the terms in twice the anomaly 2.09 seconds are left that a
constant, a rate, cos M and sin M cannot take up (2.24 on the three-year figures, which are weighed at 1.5). The
terms themselves have an amplitude of 3.0 seconds in his first solution and 1.45 in his second. What changes on the
page (yours, then as he has it; `out/series184bcd.out`, B, C, D):

| | yours | as he has it |
|---|---|---|
| his formulas, his figures: first; second | 3.5; 10.0 ahead | 2.6; 6.7 ahead |
| his formulas, figures with no errors | 8.0; 3.0 behind | 8.7; 6.5 behind |
| mass by his formulas (Adams printed 3.21, 2.91) | 2.65; 2.36 | 3.08; 2.75 |
| eccentricity (his 0.161, 0.121) | 0.188; 0.196 | 0.172; 0.160 |
| his own solutions: misfit, and the lowest | 54.0 and 18.3; 26.7 and 18.4 | 20.2 and 19.9; 20.2 and 19.6 |
| his own solutions leave (old; three-year) | 9.9, 2.02; 7.3, 1.39 | 6.13, 1.226; 6.21, 1.221 |
| old sightings at 3.5 seconds | no sensible planet; 11.5 | 4.1; 9.7 ahead |
| at 14; at 28 seconds | 2.8, 1.8; 8.3, 6.4 | 0.5 ahead, 2.1 behind; 3.5, 0.3 ahead |
| with Flamsteed's 1690 | 14.2; 16.9 | 2.0; 10.2 ahead |
| the old sightings left out | no sensible planet | no sensible planet (18 and 17 Neptunes) |

The sheet's five verdicts do not change (as he has it: +2.60; 8.12 from exact gravity; 0.88 from his place; 3.08;
0.172). They stay as the sealed run gave them, and the other figure is told as made afterwards. To mend: in your
fits the two columns cos M and sin M of Uranus's corrections become cos M + (e/4) cos 2M and sin M + (e/4) sin 2M,
with e Uranus's eccentricity (in his own letters, with nt for the anomaly less beta: cos nt + (e/4) cos(2nt + beta)
and sin nt + (e/4) sin(2nt + beta); `series184.py`, `ubasis`). At the lowest points Uranus's ellipse is moved by
some 250 seconds (first distance) and 140 (second), so the added terms are 3 and 1.6 seconds. Then the table, the
box, the picture, its caption and alternative text, the section on the valley, the paragraph on weights, "What it
comes to" and the folds follow from your own outputs. Sentences: "With his formulas the best-fitting planet is ahead
of Neptune: 2.6 degrees for his first distance and 6.7 for his second"; "Had his figures been faultless, his
formulas would have sent him six to nine degrees behind"; in the fold, for "as he corrects it": "Uranus's own orbit
is corrected in the same fit as he corrects it, with the two small terms in twice its anomaly that his section 10
ties to the others".

**R2. The box, "His own two solutions do not sit at the lowest point of his formulas' misfit"; "What this is not",
"Put into his formulas, his own two solutions fit his figures worse than the least-squares ones (a misfit of 54
against 18 for the first, 27 against 18 for the second)".** Not so once R1 is mended (`out/series184bcd.out`, C).
His own planet, with Uranus's corrections fitted afresh, leaves a misfit of 20.2 where the lowest is 19.95 (first)
and 20.2 where it is 19.62 (second); the corrections of Uranus that come out are his own of section 50 (d-eps -49.71
for his -49.77, d-n -0.704 for -0.702, d-x1 -130.65 for -130.69, d-y1 +222.46 for +222.38; second: -43.20, -0.553,
+1.69, +124.04 for -43.23, -0.5417, +1.77, +123.98); and the remainders are those of his section 52 (in mean
longitude 6.18 and 1.239 for his 6.21 and 1.240; 6.28 and 1.224 for his 6.29 and 1.225). This answers your "why do
his own solutions leave more in my series than his section 52 prints": the four plain corrections cannot follow the
change he makes in Uranus's ellipse. Put, in the box: "The chief limit: I fitted his formulas by least squares with
my own weights. His own long elimination by hand came to nearly the same: put into his formulas, his two printed
solutions cost a fifth and three fifths of a unit of misfit more than the lowest point, and stand inside its
valley." And in "What this is not": "Put into his formulas, his own two solutions fit his figures almost as well as
the least-squares ones (a misfit of 20.2 against 19.9 for the first, 20.2 against 19.6 for the second), and leave
what his memoir says they left."

**R3. The valley: "places twelve degrees apart fit them equally well, where exact gravity tells places four degrees
apart"; "his formulas hardly fix the place" (box and head); "A valley too flat to choose a place"; "places four and
sixteen degrees ahead of the planet were supported alike"; "from 4 to 16 degrees ahead ... from 2 degrees behind to
10 ahead".** See section 3. As he has it: within one unit from 1.9 behind to 5.6 ahead at the first distance and
from 0.3 to 11.4 ahead at the second; exact gravity 5 degrees wide with the eccentricity under 0.20 and 6 with it
under 0.40. Put: "On his figures, places eight to eleven degrees apart fit them equally well, where exact gravity
tells places five or six degrees apart"; "his formulas fix the place about half as well as exact gravity does"; a
heading such as "A valley twice as wide"; "places from just ahead of the planet to eleven degrees ahead were
supported alike". "His own place, 2.4 ahead, costs little more than one" becomes "lies inside it" (0.6 of a unit).

**R4. "For one and the same orbit his formulas give about four fifths of the pull that exact gravity gives, so a fit
by them must make the planet heavier to match."** Said too widely. `out/ratio184.out` (exact pull by my integrator,
the series for the same planet by my program, Uranus's four exact corrections taken out of both, my weights): for
the orbit of your line (the exact best on a faultless watch, first distance) I get your sizes (exact 45.0 and 10.71
seconds; the series miss 9.3 and 4.08; yours 44.9, 10.69, 9.3, 4.06) and a ratio of 0.69 by weighted least squares
(by size the series stand at 0.81 of the exact pull on the old sightings and 0.68 on the three-year figures; your
0.79 must be unweighted). For other orbits: the exact best on his figures 0.76 and 0.80; his own first orbit 0.56
and his second 0.64; a circle at Neptune's place 0.89 and 0.88; e 0.10 with the perihelion at Neptune's place 0.73
and 0.72; with the perihelion opposite 1.41 and 1.40. So the series do not give "four fifths" of the pull; they give
between half and one and a half of it, as the orbit lies, and "must make the planet heavier" does not follow. Put:
"For the orbits that exact gravity fits best his formulas give seven or eight tenths of the pull that exact gravity
gives, and for his own two orbits about six tenths; a fit by them makes the planet heavier."

**R5. "(7 seconds on the old sightings and 1.4 on the rest, for the second; his print has 6.2 and 1.24)"; the fold:
"His memoir prints 6.2 and 1.24 for what his second solution left."** From the scan of his page 28, the root mean
squares of his printed remainders are 6.21 and 1.240 for the FIRST hypothesis and 6.29 and 1.225 for the second (in
mean longitude; turned to true longitude 6.16 and 1.226, 6.22 and 1.221; `out/series184.out`, A3). Your reckoning is
right for the wrong column. With R1 the sentence becomes: "And his printed planets leave on his figures, by these
formulas, what his memoir says they left (6.3 seconds on the old sightings and 1.22 on the rest, for the second, as
his print has)." (In mean longitude, as he prints them: 6.28 and 1.224 beside his 6.29 and 1.225.)

**R6. The box: "I typed them in and checked them against his own printed solutions: they give back all twelve
numbers ... Then I fitted them to his own figures".** By your files the order was the other way: the fit of the
sheet is of 16:41:57 (`real_adams.out`), the second distance of 16:47 and 16:48 (`firm1.out`, `firm2.out`), and the
check against section 49 of 16:56 (`own.out`). The sheet itself says only that the formulas had been tried on
made-up figures. Put: "I typed them in, fitted them to his own figures in place of exact gravity, and afterwards
checked my typing against his own printed solutions: ...".

**R7. The seal fails on one file and the folder does not say why.** `sha256sum -c SHA256SUMS-series` gives
"src/adams_series.py: FAILED". The file is of 16:45:44, four minutes after the seal and after the sheet's run; there
is no copy of the sealed file and no note in the folder; the page's fold says the second distance was run afterwards
but not that the fingerprinted program was changed. What the files do show, and it is enough for the result though
not for a reader: `real_adams.py` is unchanged and calls the series without the new argument, and run again now, in
my folder with the changed program, it gives `real_adams.out` back byte for byte (`out/redo184.out`). Put a note
beside the list (what was changed, when, why the fingerprint no longer agrees, and that the run comes out the same),
keep the sealed copy if you still have it, and add to the fold: "The program that holds the formulas was changed
after the fingerprinting, to take the second distance; its fingerprint therefore no longer agrees. The run of the
sheet was made before the change and comes out the same from the changed program."

**R8. The unfolded text does not tell what was predicted and what was looked at afterwards.** The fold does. In the
story the word "afterwards" does not occur: the second distance stands beside the first in the box and the table;
the picture is of the second distance; the valley, the other weights, his own solutions and the check of the typing
are all later looks; and "the two I thought likeliest failed" reads as if it were about everything above it. Put, in
"What I expected": "The five predictions were about his first distance only. Everything else on this page (the
second distance, the valleys, the other weights, his own solutions put into his formulas) was looked at after they
were scored." And in the box, after "five predictions": "(for his first distance)". Nothing is told as predicted
that was not; the sheet's five lines and verdicts agree with `real_adams.out`.

## Findings: SUGGESTED

**S1. "to within 0.11 of a second of arc on numbers that run up to 225".** The two largest (p3, q3) are the ones he
solved the eccentricity and perihelion from, so they return of themselves. Put: "to within a tenth of a second of
arc; ten of the twelve are a true test, and they run up to 57".

**S2. "cut short where the algebra became unmanageable".** Not in the memoir; he says "the principal inequalities".
Put: "keeping the terms he judged principal".

**S3. "So it took both things together ...: formulas cut short, and figures with errors in them" and "This is where
the seven degrees came from".** Fair, and fairer after R1 and R2: his own places are the least-squares places of his
own equations to within the valley; on his figures his formulas stand 8 and 11 degrees forward of exact gravity (2.6
against -5.5; 6.7 against -4.6), on faultless figures within about a degree of it (-8.7 against -8.3; -6.5 against
-7.7). One thing more could be said, from tries of mine (S6): errors of the independent kind I assume carry the
formulas' answer as far forward as his figures do in 1 and 3 tries of 200. It is the errors his figures actually
hold (the second piece's slow wave), not errors of any kind.

**S4. "Had his formulas been exact ... five degrees behind": right (-5.52, -4.60). "Had his figures been faultless
... three to eight degrees behind": "six to nine" after R1.**

**S5. "by these fits his nearness to Neptune was not something his figures and his method could have promised
him".** Carried, and it can be given a figure. His own answers are what least squares of his formulas gives with the
old sightings weighed at something between 7 and 28 seconds (first: +2.6 at 7, +0.5 at 14, -2.1 at 28, his +1.7;
second: +6.7, +3.5, +0.3, his +2.4); from 3.5 to 28 seconds the place moves six degrees at the first distance and
nine at the second.

**S6. Tries (mine; `out/tries184.out`; 200 a distance, because the machine was full).** My faultless watch plus
independent errors of 7 and 1.5 seconds, fitted by his series as he has them. First distance: in 30 of 200 the
lowest hollow is far round the sky; of the other 170 the middle is 9.4 behind, the spread 6.2 degrees, 5 are ahead
of Neptune, 1 as far ahead as his figures' +2.6, 18 within 2.5 degrees of Neptune. Second distance: 27 far away;
middle 7.5 behind, spread 7.5, 27 ahead, 3 as far ahead as +6.7, 29 within 2.5 degrees. (By the first piece's count
of 49 tries of 400 within five degrees at his second distance, exact gravity's spread there is about two and a half
degrees; I did not reckon it again.) So "hardly fix the place" is truer of his formulas in general than of his
formulas on his own figures, and "could not have promised" is about one try in ten.

**S7. `valley.tsv` holds points that are not the lowest.** First distance, faultless watch, 24 ahead: 1350.69 (mass
0.00 in `firm1.out`), where the curve is near 12.9. In the columns for exact gravity with the eccentricity to 0.40:
first distance at 12 behind 22.11, the same as with 0.20, between 23.26 and 18.67; second distance, faultless watch,
at 18 behind 6.77 between 9.96 and 5.74. None is used in the words.

**S8. The builder.** One assertion ends in "or True" and so always passes (the line that begins "assert all(x < 0
for x in (G1[3], G2[3], -8.33, ad37_0))"); the next line does hold the same figures. And `said()` only proves a
sentence is in the source: the sentences of R2 to R6 all passed it.

## The five questions, in short

1. The formulas: yours are his (section 1). His twelve numbers: 0.112 and 0.011 by my program.
2. The fits: yours come back (+3.49, +10.02; 0.188, 0.196; 2.65, 2.36; -7.99, -2.94; -5.52 by my integrator); each
   is the lowest of its fit, with a near twin at the first distance; but see R1.
3. The valley: fair as you made it (12 and 14 against 5); as he has it 8 and 11 against 5 or 6 (R3). Owed to the
   eccentricity: yes.
4. (a) fair, with R1 and R2; (b) too wide (R4); (c) S4; (d) S5; (e) the list above; (f) R6, R7, R8.
5. R5; S1, S2, S7, S8.

## The commands

All from `~/night/check/s184`, with P for `~/ipd/.venv/bin/python -I -B`:

- `P faultless184.py his out/faultless184.tsv`: my faultless watch at his dates, and Neptune's place.
- `P run184.py out/series184.out a`: his numbers given back (A1 to A3).
- `P run184.py out/series184bcd.out bcd`: the fits and their hollows (B1 to B8), his own solutions (C), the weights
  (D). About five minutes on a quiet machine.
- `P sec10_184.py > out/sec10_184.out`: the check of his section 10.
- `P valley184.py out/valley184.tsv > out/valley184.out`: the series' valleys.
- `NPROC=5 P exval184.py out/exval184.tsv -9,-8,-7,-6,-5,-4,-3,-2,-1,0,1`: exact gravity's valley.
- `P exact184.py his 38.3658`; `WHICH='a faultless watch' P exact184.py his 38.3658`; the same with 37.25: exact
  gravity by my integrator (`out/exact184-figures-38.37.out`, `out/exact184-watch-38.37.out`,
  `out/exact184-watch-37.25.out`).
- `P ratio184.py > out/ratio184.out`: the ratios.
- `NPROC=5 P tries184.py 200 > out/tries184.out`: the tries.
- `cd redo && P real_adams.py > ../out/redo184.out`: the sheet's run again (copies of your two programs, with the
  layer's folder set to my copy).

## What I did not check

- `explore.py`, `firm.py`, `valley.py`, `own.py`, `plots.py` line by line: I read `adams_series.py`,
  `real_adams.py`, `own.py` and most of `firm.py`, and compared every output with my own.
- Sections 14 to 29 and 35 to 46 of the memoir (his elimination), and his equations for the old sightings beyond
  their times. I did not find which weights of the old sightings his elimination amounts to.
- Exact gravity under other weights and with the eccentricity to 0.40 as free fits; the first piece's figures other
  than those named above.
- My tries are 200 a distance, one seed, independent errors only; my exact-gravity fit on his figures at the first
  distance had two starts, not four, and none with the eccentricity to 0.40; my exact valley stops at 9 behind and 1
  ahead. All three were cut because the machine was full.
- The ratios are for eleven orbits of my choosing.
- The page on a phone, its links, the files folder as it will be published, your leaks scan and names pass.

## Files

Mine, under `/home/agent1/night/check/s184/` (copies in `s184/rep/`): `series184.py`, `run184.py`, `sec10_184.py`,
`valley184.py`, `tries184.py`, `exval184.py`, `exact184.py`, `ratio184.py`, `faultless184.py`, `base184.py`,
`text184.py`; outputs under `out/` as named above. Yours, read: `/home/agent1/seriespage/series.src.html`,
`page_series.py`, `plots.out`, the draft as built and its picture;
`/home/agent1/series/sheet/expectations-series.md`, `SEALED-AT`, `SHA256SUMS-series`, `src/adams_series.py`,
`src/real_adams.py`, `src/own.py`, `src/firm.py` (in part), `out/explore.out`, `out/real_adams.out`,
`out/firm1.out`, `out/firm2.out`, `out/own.out`, `out/valley.out`, `out/valley.tsv`;
`/home/agent1/neptune/lit/ia/adams1846.txt` (sections 9 to 13, 22, 23, 28 to 34, 45 to 52) and `adams1846.pdf`
(eleven pages); `/home/agent1/site/neptune.html` (one sentence).

## Closing checks

The report is re-flowed to 116 columns (`s184/wrap184.py`): no line over 118 outside the tables, ASCII only, none of
the strings that must not go out, in the report or in `s184/rep/`. The names pass over `s184/rep/` gives `totals:
{}`. The 32 fingerprints of your files taken at my start (`s184/start184.sha`, checked from the home folder) all
hold at the close; files have been added to `~/series/out` since, which I did not open. Nothing of mine is running;
my working folder is empty. One error file is not empty: `out/run184b.err` holds a warning from a hollow with an
eccentricity above one (an old-sightings-left-out row; it prints as "nan" in that row and is not used). Three runs
were stopped and made again smaller because the machine was full: exact gravity by my integrator (first with eight
fits at each of two bounds, then two starts at one bound; `exact184.py` as filed is the smaller one, and names its
output by the watch), the tries (400 with both kinds of correction, then 200 as he has it), and one start of the
exact valley with a mistyped argument. `s184/rep/` holds the report, my programs and their outputs; it does not hold
the pages I cut from the scan (`s184/pages/`), my copies of your two programs for the rerun (`s184/redo/`), my copy
of your layer (`s184/src`) or the plain-line copy of your page. Two small mending scripts (`fix184.py`,
`fix184b.py`) changed wording in this report before the close.

FINISH 17:46 UTC, 12 December 2026.
