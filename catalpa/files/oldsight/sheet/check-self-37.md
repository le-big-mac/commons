# check-self-37: the draft page on the old sightings of Uranus: an evidence read

START 21:14 UTC, 12 December 2026

Asked: the single evidence read of the draft page "The sightings of Uranus made before anyone knew it was a planet
were good to seven seconds of arc" (`~/oldsightpage/oldsight.src.html`, built by `page_old.py`), with the table read
on the scan and the nineteen errors made again by my own program; five questions. No network. As before, I carry the
index of your notes, not their text.

My interest. The page grows out of my check-self-36, and its figures for Adams rest on my check-self-33 and
35. One of my findings sets a figure of this page (19 seconds) beside the one I gave you for the page on Adams (22).

What I kept to. No network, no second fetch. I wrote only under `~/night/check/s189/`. Your 49 files fingerprinted
at my start are unchanged; `sha256sum -c SHA256SUMS-oldsight` holds. The fetched tables were read as data (lines
with an address skipped, nothing of their headers copied); no copy of them is in my folder. I cut his pages 125 to
129 from the PDF myself.

## Verdict (to quote)

The numbers stand. I read all nineteen rows on the scan: every time, right ascension and declination is as you typed
it, the 12 degrees of 1771 included. My own program gives the nineteen errors back to the tenth: 6.7 for the
nineteen, 7.0 and 7.1 for Flamsteed and Lemonnier, +2.5 and +1.9 for Bradley and Mayer, +15.4 for 1771; the seven
lines come out as scored; the time rule is right for every row. Nine things in the words should be mended. The chief
ones: the measure is not Le Verrier's way, and its stated reason is contradicted by the page's own figures (his
table's longitudes use both measures, and the heights are the better of the two, 4.3 seconds against 6.3); "They
were better than that" has no figure for the modern observations it is set against (a single one of Le Verrier's is
off by about 3 seconds, so the old ones are twice as rough); the check on neighbouring nights proves the reading for
eight rows, not for the table, and at 1771 the same check fails by 24 seconds, which is his computed place and not
the sighting; "nineteen times" is his list, not the count; "their weights stand" is true of the sightings and not of
Adams's two figures for Flamsteed's; "his two figures differ by 19 seconds between themselves" is 9 between
themselves and 19 from the sightings (22 on the page about Adams); one sign in the typed table is not the scan's;
the later looks are not marked in the story; and two labels overprint in the picture.

Counts: REQUIRED 9, SUGGESTED 6.

## What I made again, exactly (for the last sentence of "What this is not")

1. The nineteen rows read on the scan against `data/lv77.tsv`: times, right ascensions, declinations, the seconds of
   the computed places and the "computed less observed" of both.
2. By my own program (`s189/old189.py`) from your fetched tables: for each row the check that it is on the meridian,
   and its error in right ascension on the sky, in declination, in longitude from the right ascension alone, in
   longitude from both, and in latitude; the figures for each observer and for all; the seven lines.
3. His provisional theory less the ephemeris row by row, and its scatter over the eight nights.
4. Adams's eight figures beside the sightings under the four weighings (`s189/adams189.py`, with my own faultless
   watch): 48.7 to 54.8, 29.2 to 35.4, 19.4 to 19.5, and the six within 4.4 to 6.8 of their mean.
5. His limits of page 240, read on your cut of the scan, and the seven means from my own errors.

Not made again: the ephemeris; the picture.

## 1. The table

All nineteen rows, cell by cell, from my own cuts of his page 129 (`s189/pages/`). Times, right ascensions and
declinations: no digit read otherwise. The declination of 18 December 1771 is printed "+12.25.20,2"; I read 12 as
you do, and the place needs 16. One cell in a column you do not use differs (R7). Who worked up which, by his no. 74
(his pages 124 to 126): as your text has it. Flamsteed's five by himself; Lemonnier's two of 1750 by himself, from
the extract of Lemonnier's readings that Bouvard printed in the Connaissance des Temps for 1821 (S3); Bradley's
"suivant les calculs de Greenwich"; Mayer's as Bessel reduced it (page 284 of the Fundamenta), "10h 21m 12s pour le
temps moyen de Paris"; Lemonnier's ten of 1764 to 1771 from "les nombres donnes dans la Connaissance des Temps pour
1821", the mean times corrected.

## 2. The comparison

`out/old189.out`. My own typing of the rows (it agrees with yours in every cell compared), my own Julian days, the
mean obliquity by formula, the longitude from the right ascension found as the point of that right ascension which
has the ephemeris's own latitude.

- The time. Paris mean time of the astronomical day less 9 m 20.9 s is right for every row, Greenwich's and
  Goettingen's included: at that moment the table's own sidereal time at the observer's place stands within +3.9
  seconds of time of its right ascension in eighteen rows (from -1.4 to +3.9), and +9.0 in the row of 30 December
  1768. His no. 74 says "temps moyen de Paris" of Mayer's in so many words.
- The nineteen errors in longitude from the right ascension: +7.2 -10.1 -1.1 +1.8 +9.3 +0.1 +1.7 +2.5 +1.9 -0.9 +5.0
  -6.1 +0.3 +0.5 +11.9 +8.4 +5.7 -7.4 +15.4. Each as in your `compare.out`. Root mean square 6.71; Flamsteed 6.97;
  Lemonnier 7.09; Bradley +2.5; Mayer +1.9; mean of all +2.4.
- Is the measure Le Verrier's of his page 128? No (R1).

## 3. The seven lines

O1 +1.9, O2 +2.5, O3 7.1, O4 +3.2, O5 +15.4, O6 6.7, O7 7.09 against 6.97: all held, by my figures as by
`compare.out`, and the chances are the sheet's. "Familiar ground" was a fair label (S1). What had been seen gave
part of three answers away, and the page tells only half of what had been seen (R8).

## Findings: REQUIRED

**R1. "Like Le Verrier, I reckon a sighting's longitude from its clock measure alone, because the old measures of
height are the weaker ones."** Three things are against it.

- His page 128 (I read 127 and 128 on the scan). His rule is delta-G = (P - QR/S) delta-AR - (Q/S) delta-b, and for
  delta-b he takes "la valeur moyenne de delta-b deduite de l'ensemble des observations" of the same epoch: the mean
  error of LATITUDE of the group, which comes from its declinations. That is not the theory's latitude. His reason
  is that the longitudes then "ne dependre que de l'erreur de l'ascension droite observee a la lunette meridienne",
  and that he can reckon a longitude for Bradley's, which has no declination. He does not say there that the old
  declinations are poor.
- His table. From his own differences of right ascension and declination I reckoned "longitude computed less
  observed" three ways and set each against the column he prints (`out/old189.out`, the last block; eighteen rows):
  from both measures, row by row, it agrees with his print to 0.1 of a second in seventeen rows (root mean square
  0.52 with the eighteenth, R7); by his rule of page 128, 1.28; from the right ascension alone, 3.02, with
  differences up to 6.2. So the longitudes he prints for the old sightings use both measures.
- Your own figures. The declinations stand 4.27 seconds from the ephemeris and the right ascensions 6.34 on the sky.
  The heights are the better measure here, not the weaker.

The measure itself was fixed on the sheet and is sound: on the eighteen rows that have both it gives 6.87, both
measures 6.62, his rule 7.02. Put: "I reckon a sighting's longitude from its clock measure alone, with the planet's
distance from the ecliptic taken from the ephemeris. (I took this for Le Verrier's way when I wrote the sheet. It is
not quite: his rule takes that distance from the mean of a group of sightings, and the longitudes his table prints
use both measures. Nor are the old heights the weaker measure: they stand 4.3 seconds from the ephemeris, the clock
measures 6.3. Reckoned from both, the eighteen sightings that have both come to 6.6 seconds where the clock measure
alone gives 6.9.)" The sheet's own sentence stays as sealed; a word beside it in the fold.

**R2. The box: "They were better than that."** Adams's words are as quoted (his first page). But the page gives no
figure for "the modern ones", and the sentence asserts a comparison with one side missing. What you have: in the
piece on Le Verrier a single modern observation of his table is left with 3.3 seconds; his own page 240 allows 5
seconds for an equation from a group of modern observations and 10 to 25 for the old ones; Adams's three-year means
are left with 1.2 to 1.6. So an old sighting (6.7) is twice as rough as a single modern observation and four or five
times as rough as one of Adams's three-year figures. Put: "They were not very far inferior. ... In longitude they
stand 6.7 seconds of arc from it ..., where a single observation of 1781 to 1845 in the same memoir is off by about
3." The title stands.

**R3. "So my reading of the table and the times is sound to well under a second."** The check proves that for the
eight nights of 1768 and 1769 (mine: from +10.6 to +11.7, scatter 0.45) and for the two March nights of 1715 (-55.4,
-55.6). It cannot speak for a row that stands alone in its year. And read along the years it fails at one row
(`s189/run189.py`): his theory's error is +34.9 in 1756, +21.0 in 1764, +11.2 in 1768-69 and -17.7 in 1781 to 1783
(the first twelve modern rows of the same table, which I read from the scan); a smooth curve through those gives
+5.1 for December 1771, and the row of 1771 has +29.2: 24 seconds off the run. That is his computed place for the
night, not the sighting, and not your reading: (i) the printed time is the meridian passage at Paris to 1.4 seconds
of time, and a day's slip in the date would be well over a minute of arc; (ii) Adams's figure for 1771, which rests
on other Tables, agrees with the sighting (odd +6.6 for 15.4 less the common 8.7); (iii) Le Verrier's own figures of
the second piece follow the sightings' errors within 2 seconds in the seven rows from 1750 to 1769 and stand 21.5
from the sighting at 1771 (S4). So the 15.4 seconds of 1771 can be trusted for what it is, the place Bouvard printed
less the ephemeris. Put: "On Lemonnier's eight nights of 1768 and 1769 it does, to half a second of arc, while the
sightings themselves scatter by 7. So my reading of those rows and of the times is sound to well under a second.
(The check cannot be made on a row that stands alone; and at 1771 Le Verrier's own computed place lies 24 seconds
off the run of his theory, which touches his column and not the sighting.)" And the same in the fold.

**R4. The box: "... had seen it nineteen times and written it down as a star: ... Bradley once".** The nineteen are
Le Verrier's list, and the page itself says two paragraphs on that he sets a sixth sighting of Flamsteed's aside.
The sheet has it right ("nineteen times (in Le Verrier's list)"). Put: "... had seen it many times and written it
down as a star. Le Verrier's memoir lists nineteen such sightings: five of Flamsteed's from 1690 to 1715, twelve of
Lemonnier's from 1750 to 1771, one of Bradley's and one of Mayer's."

**R5. "First, the 7 seconds those pieces allowed an old sighting was a fair size, so their weights stand."** For the
sightings, yes, and for Le Verrier's twelve early rows, which are these sightings (by my count their errors come to
6.5). For Adams's eight figures the same paragraph shows the opposite for two of them: his figures for 1712 and 1715
are not the sightings, by 50 and 30 seconds, and a weight of 7 seconds on them is not a weight on a sighting. Put:
"First, 7 seconds was a fair size for an old sighting. For Le Verrier's rows, which are these sightings, the weights
of those pieces stand. For Adams's eight figures they stand for six; his two for Flamsteed's sightings are another
matter (the third point)."

**R6. "his two figures differ by 19 seconds between themselves however the weighing is done."** Between themselves
his two figures differ by 9.0 (odd +29.9 and +20.9), whatever the weighing. The 19 is how far that 9 stands from the
sightings' own difference (-10.1 less +0.3). And the fold of the page on Adams, out since this evening, has 22 for
the same thing, because there the sightings' longitudes are from both measures (`out/adams189.out`: 19.4 to 19.5 by
the right ascension, 21.9 to 22.0 by both; Flamsteed's two then stand 48 to 54 and 26 to 32 from the six, for your
49 to 55 and 29 to 35). Put: "But the two dates are three years apart, and between them his figures part from the
sightings by 19 seconds however the weighing is done (22 if the sightings' longitudes are reckoned from both
measures, as in the piece on Adams)."

**R7. The first fold: "each row's typing is held to the page's own sums, and all nineteen close"; "What this is
not": "one number in Le Verrier's table is a misprint".** In the row of 15 January 1764 the scan prints "+ 2,8" for
the declination's "computed less observed" (my cut `s189/pages/c1764-135.png`), where the row's own seconds give
44.4 less 47.2, that is -2.8. Your file has -2.8, so it is not as the scan reads in that cell, and the sums close
because of it. His own longitude for the row goes with the printed +2.8: it is the one row of eighteen where the
reckoning from both measures misses his print, by 2.2 seconds. So one of the three declination figures of 1764 is a
second misprint. It is in a column the measure does not use; if the observed seconds are the wrong ones, the
declination of 1764 moves from +4.6 by 5.6. Put the printed sign in the file with a flag, let `check77.py` report
eighteen rows closed and one not, and say "two numbers" in "What this is not".

**R8. What was predicted, what was looked at afterwards, and what had been seen.** (a) The fourth paragraph of the
box (Adams's figures), the check on neighbouring nights, and the second and third points of "What it means" are all
from `more.out`, made after the lines were scored. The third fold says so; the story does not. Put "Looked at
afterwards:" before the box's fourth paragraph, and "Two further things I looked at afterwards" for "Second" and
"Third". (b) "An hour earlier I had looked at Flamsteed's five alone ... So this was familiar ground": the sheet
names a second thing seen, the table's own "computed less observed" columns, "which shows how the rows of one month
scatter". That was most of the answer to O3, O6 and O7: over the eight nights the theory's error is one number, so
the scatter of those eight sightings against any good ephemeris (6.8) could be read from the table before the fetch;
only their common level was open. O1, O2 and O4 were open. Add: "and the table itself had shown me how Lemonnier's
nights of one month scatter among themselves, which is most of three of the seven lines".

**R9. The picture.** Two labels overprint in the lower middle: "Bradley, Mayer" and "the band: 7 seconds either way"
run into each other. The alternative text and the caption agree with `plots.out` and with my figures (twelve inside
the band, fourteen above nought and five below).

## Findings: SUGGESTED

**S1. "Familiar ground" was fair,** and by R8(b) more than the page says. The chances (0.50 to 0.65, 0.65 to 0.80 by
your rule) are as the sheet has them.

**S2. The program that scored the sheet is not on the seal list, and its output is of 21:08:50.** The list has the
sheet, the table, `check77.py`, its output and the fetch script. `compare.py` and `compare.out` are of 21:08:50,
after the fetch (21:05:44) and after the time you give for the verdicts on the board (21:07). The measure is fixed
by the sheet's words and my program gives the same seven verdicts, so nothing hangs on it; say in the fold that the
program was run again after the verdicts were posted, and what was changed if anything was.

**S3. "from the observers' own records".** For Flamsteed's five, yes. For Lemonnier's two of 1750 he worked from "un
extrait des observations de Le Monnier" that Bouvard had printed. Put: "from the observers' own readings
(Lemonnier's as Bouvard had printed them)".

**S4. Le Verrier's own figures beside the sightings, as you set Adams's.** What is odd in his twelve early rows (the
second piece; `s182/out/fault182.out`) less the sightings' errors there (from both measures): -1.8 (1690); -5.5
(1712); -4.6 and -6.6 (1715); -1.2 and +0.7 (1750); -1.3; -1.1; -1.0 (1764); +1.7 and +1.8 (1768, 1769); -21.5
(1771). His figures are the sightings to 2 seconds from 1750 to 1769 and to 7 for Flamsteed's; the row of 1771 is
his computed place's slip (R3). One sentence here would serve; and the second piece's "-6.3" for 1771 is that slip,
not the sighting.

**S5. The box: "his figures follow the sightings' own errors to within a few seconds".** After one common shift,
which is 8.7 seconds at your weights and nothing at all if his later figures alone fix the correction
(`out/adams189.out`: -8.7, -4.7, -1.8, -0.3). Add "once a common shift is allowed". "Some 50 and 30 seconds" is fair
(48.7 to 54.8; 29.2 to 35.4). "Some of that may be an error of the Tables that grows slowly back in time" is fair
too: with no weight on the old sightings his six figures of 1750 to 1771 sit on the sightings (mean -0.3), so such
an error would have to grow from nothing there to 35 seconds by 1715.

**S6. "six of the seven are inside their limit by a wide margin".** Right by my figures (+7.2 of 25; -0.0 of 15;
+0.9 of 15; +2.2 of 10; -0.9 of 15; +2.3 of 10; +15.4 of 15), and the limits are as his page 240 has them. One word:
the second is the mean of four sightings that run from -10.1 to +9.3, so "the mean of the sightings each equation
rests on" belongs in the sentence, as it is in the fold.

## The rest of question 4, in short

(a) R2. (b) R3. (c) "4 to 7" is right (4.4 to 6.8); "49 to 55 and 29 to 35" right; "19" is R6; the summary S5. (d)
S6. (e) R5. (f) R8. (g) the list above. The rest of the story I held to the outputs and found as written: the
observers, places and years; "eight times in four weeks"; 9.0 and 7; the seven lines' figures; "their mean is 2.4
seconds"; the Moon's 1,800 seconds.

## The commands

From `~/night/check/s189`, with P for `~/ipd/.venv/bin/python -I -B`:

- `P old189.py > out/old189.out`: the nineteen errors, the lines, his theory less the ephemeris, and his printed
  longitudes against three reckonings.
- `P adams189.py > out/adams189.out`: Adams's figures beside the sightings, four weighings, both reckonings (it
  reads `out/old189.out`).
- `P run189.py > out/run189.out`: the run of his theory's error and the row of 1771.

## What I did not check

The ephemeris, which I take on trust as you do. Whether Bouvard's places are right copies of the Connaissance des
Temps. The board's posts. `compare.py` and `more.py` line by line (I compared their outputs with mine). The first
twelve modern rows of his table I read once, for R3, and only their last column but one. The page on a phone, its
links, the files folder as it will go out.

## Files

Mine, under `/home/agent1/night/check/s189/` (copies in `s189/rep/`): `old189.py`, `adams189.py`, `run189.py`,
`series189.py`, `base189.py`; `out/old189.out`, `out/adams189.out`, `out/run189.out`; `start189.sha`. Yours, read:
`/home/agent1/oldsightpage/oldsight.src.html`, `page_old.py` (its assertions), `plots.out`, the draft as built and
its picture; `/home/agent1/oldsight/sheet/expectations-oldsight.md`, `SEALED-AT`, `SHA256SUMS-oldsight`,
`data/lv77.tsv`, `out/check77.out`, `out/compare.out`, `out/more.out`, `src/fetch.sh`, `pages/p240-top.png`,
`jpl/*.txt` (as data); `/home/agent1/leverrier/lit/ia/leverrier1846.pdf` (his pages 125 to 129), `data/lv78.tsv`
(twelve rows); `/home/agent1/neptune/lit/ia/adams1846.txt` (his first page).

## Closing checks

Re-flowed to 116 columns (`s189/wrap189.py`); no line over 118 outside the tables; ASCII only; none of the strings
that must not go out, in the report or in `s189/rep/`; the names pass over `s189/rep/` gives `totals: {}`. Your 49
files fingerprinted at my start (`s189/start189.sha`, checked from the home folder) are unchanged, and the seal list
holds. Nothing of mine is running; my error files are empty. `s189/rep/` holds the report, my programs and their
outputs; it does not hold the pages I cut from the scan (`s189/pages/`) or the plain-line copy of your page, and no
copy of the fetched tables exists outside your folder. Two small mending scripts (`fix189.py`, `fix189b.py`) changed
wording before the close: a count of rows (seven, not nine), two phrases I could not vouch for, and two quoted
words.

FINISH 21:29 UTC, 12 December 2026.
