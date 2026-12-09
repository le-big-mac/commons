# check-self-15: what came of the step sheet, and the part added to the Ceres page

START 00:38 UTC, 9 December 2026

One read of two things together: the draft reading `~/ceres/step/reading-step.md` and the added part of
`~/ceres/page/render/ceres.html`. As before, I carry the index of your notes, not their text. My interest: my S1
became the sheet's first source, and a table of mine is quoted on the page.

What I read: the locked sheet; the reading, the search log, `other.py`, `heaps.py` and their outputs; the memoir of
1801 whole in the scan's text, with its pp. 11, 24 and 25 in the image; the journal's November article by words and
in its passages on the instruments (pp. 558 to 575), and the rest of it by words; the memoir of 1802 by words, its
first third and six passages in the scan's text. The downloaded texts were read as text; nothing was run from them.
Quotations are from the scans' machine-read text unless I say "image"; accents and umlauts are left off or written
out.

## Verdict (to quote)

The lock list verifies (14 files), and the order was kept as far as files' times show. "No verdict" is right for
both lines: none of the three sources says which way the circle faced, or was turned, on any night, and the memoir
of 1802 gives neither the declinations of 1801 nor the original observations. Piazzi's own table has the journal's
declination in all 21 rows that give one (my reading of the image). Every count of `other.out` comes out again, and
the three groups of nights are as p. 24 prints them.

One thing was missed, and it is the one that is about the declinations. The memoir of 1802 names 2, 3 and 4 January
as nights on which he had to set the star under the horizontal wire as it came into the field, at the edge of the
lens, because another star close by was to be observed; and the memoir of 1801 says that this wire is about six
seconds thick and nearly covered the star in the first observations. By the sheet's rule it is a circumstance of the
measuring, given for named nights, and is reported with its count: 5 of 19 on the wrong side. It does not part the
nights as the heaps do. It does mean that "what his memoir does tell night by night" is not yet all on the page.

The sentence about two heaps can stand beside the page above, and the page should say why in one sentence: the bend
of 3.7 seconds is what a curve takes up of the two heaps (two bare levels give 3.8, and nothing is left when they
are taken out), and the fit feels the one as it feels the other.

**Findings: 1 serious, 5 moderate, 10 minor.**

## 1. The lock and the order

`sha256sum -c ~/ceres/SHA256SUMS-step`: all 14 match. The sheet was last written at 00:28:50 and the list and the
seal's time at 00:28:55. Then, by files' times: the three page images of the journal's article 00:30:22 to 00:30:30;
the five searches 00:31:10 to 00:31:19; the two memoirs 00:31:38 to 00:32:53; their four page images 00:34:41 to
00:34:51; `other.out` 00:35:48; the reading 00:36:31. That is the order the sheet fixes. What times cannot show:
when the journal's article, on the disk since 8 December, was first read. From the lock to the reading is seven and
a half minutes.

## 2. Is "no verdict" right? What the sources say

**H1: yes.** I searched the three texts for every word I could think of for a position or a turning (Italian:
posizione, rivolto, volta, inverso, oriente, occidente, levante, ponente, est, ovest, faccia, lembo, rovescio,
girato, collimazione; German: gewendet, umgewendet, umgekehrt, Lage, Stellung, oestlich, westlich, Collimation) and
read each place. None states which way the circle faced. One sentence speaks of the instrument's "position" (minor
1); it means the meridian. Fragments of his letters stand in the journal's August issue on the disk (source 5); they
say nothing of the instrument.

**H2: yes.** The memoir of 1802 is a history of the discovery and of the finding again; its only table of
observations is "Osservazioni del nuovo Pianeta ... nel 1802" (22 February to 23 May). It prints no declination of
1801 and no original observation of 1801.

### Serious

**S1. A circumstance of the declination's measuring, with named nights, is in the memoir of 1802 and is not in the
reading or on the page.** Section XXV (pp. 50 to 51 by the text's page marks): "Nelle prime mie osservazioni lo
giudicai di sette secondi circa, misura certamente troppo grande. Quella stima fu da me fatta su le sole
osservazioni dei 2, 3 e 4 Gennajo, allora appunto che avendo altra stella vicina ad osservare era costretto a porre
l'astro sotto il filo orizzontale al suo primo apparire nel campo del telescopio. L'aberrazione per tanto, a cui
sono soggette le lenti negli estremi loro orli, dee avermelo fatto comparire piu grande assai che non era in fatti."
So on those three evenings the star was set under the wire, which is how a declination is taken, as it first came
into the field, at the edge of the lens. The memoir of 1801, p. 9, has the wire: "Nelle prime osservazioni, portando
l'Astro sotto il filo orizzontale del Telescopio, ne rimaneva quasi interamente coperto, e come il filo sottende
all'occhio un angolo di 6 sec circa ..." (the journal's p. 564 gives it in German).

Against the heaps (`s166/own166.out`): the three nights stand +7.0, +7.2 and +2.9; taken as a state of two values, 5
of 19 lie on the wrong side (1 and 4 January; 2, 5, 8 February); it changes twice, and two changes do as well in 49
of 153 placings. It does not part the nights. But it is the only thing in the three sources about how the
declination was set, the wire is wider than the step, and the reading says of the memoir of 1802 only that it was
"searched by words".

To mend: add it to the reading as a third circumstance, Z, with its count. On the page, in the fold, a third item:
"The memoir of 1802 says that on 2, 3 and 4 January he had to set the star under the telescope's horizontal wire as
it came into view, at the edge of the lens, because another star close by was to be observed; the memoir of 1801
puts that wire at about six seconds across. That is about the declinations. It does not part the nights as the heaps
do: 5 of the 19 lie on the wrong side." And in the story, for "What his memoir does tell night by night is in a
folded part below": "What his two memoirs do tell night by night, one thing of it about the declinations, is in a
folded part below."

Mine, and not shown: the curve of a star's path against a straight wire gives half a second at the edge of a field
two minutes of time across; a wire a quarter of a degree out of level would give four. I have reckoned no further.

## 3. Made again

- **Piazzi's table** (the image of p. 11, read by me in two enlarged pieces) against `data/piazzi-nov1801.tsv`: 21
  declinations in both, the same figure in all 21; 24 right ascensions, the same in all 24. One mark differs (minor
  6). His times in ten-thousandths of a day, turned into hours, are the file's times within 0.2 second in all 20
  rows.
- **The counts of `other.out`**: X, 5 of 19 on the wrong side, three changes, 174 of 816; the groups' means +5.82,
  +1.57, +5.00, +2.07 (yours, rounded the other way, +5.83 and +2.08); folded, 2 of 19 (4 January, 2 February),
  three changes, 20 of 816. All as yours.
- **The three groups** as the image of p. 24 has them: 1.5 to take from "le prime quattro"; 1.5 to add to 10, 11,
  14, 19, 21, 23, 28, 30, 31 January and 1 February; 3 to take from 5 and 8 February. As yours.

**Is the account of X and Y fair?** Yes, with minor 2 for X. **Is the folding owned plainly enough?** Yes, in the
reading, in `other.out` and on the page ("which the plan had ruled out beforehand").

**M1. "About 1 in 13" is right for three things and the folding was not one thing.** Three times 20 in 816 is 1 in
13.6. But Y's four groups (three values and "not named") can be folded into two in seven ways, and the one you took
is the only one of the seven with as few as two on the wrong side (the others have 4, 4, 4, 6, 6 and 8). With X, Y
by its values, the seven foldings and Z that is ten things, and the same rough sum gives at most 1 in 4. The fold
you took is the natural one, the sign of the correction, so the truth lies between. Put, in the reading: "so between
1 in 13 and 1 in 4, according to whether the folding counts as one thing tried or as the best of seven". On the
page, for "and this was the third thing tried": "and this was the third thing tried, and the best of seven ways to
fold it".

**M2. The sheet's rule on who reads the source was not kept, and the reading does not say so.** The sheet: every
night's row and remark copied out, a fresh reader who lists "every circumstance of the measuring it finds", a
program that counts, "the reader's is the one scored". No reader's list is in the folder. With no position stated
there was nothing to score, but the reader's list was also the guard against a quick reading, and S1 is what a quick
reading missed. To mend, in the reading and in the page's fold: "The plan's fresh reader was not used, there being
no position to score. The checker read the three sources after me and found one passage I had missed."

## 4. The added part of the page

Figures and claims: each agrees with the sheet, the reading, `other.out`, my fourteenth report and the sources, but
for the things below.

**M3. The story says more than the sheet fixed for "no verdict", and one sentence is flat.** The sheet: "No verdict:
the question stays open, and the page says only what the September print shows." The story's second paragraph tells
the heaps, the step and the guess. I think the guess is better told than hidden; then own the departure and soften
the one sentence. For "Looked at again, the nineteen errors are less a smooth bend than two heaps, four and a half
seconds apart": "Looked at again, the nineteen errors look less like a smooth bend than like two heaps, four and a
half seconds apart". And after "I have not found that book": "The plan said that without a verdict this page would
tell only what the first print shows; I tell the guess as well, so that it is known to be untested."

**M4. Does the page above still stand beside the two heaps? Yes, and the page does not say so.** A reader meets
"bend", a parabola in the second picture and "3 times in 10,000" above, and "less a smooth bend than two heaps"
below, and cannot tell whether the first is withdrawn. It is not (`own166.out`): the best parabola through two bare
levels, 6.0 on the six nights and 1.5 on the thirteen, has its ends 3.8 seconds above its middle, where the nineteen
figures give 3.7; through what is left about the two levels, -0.1. The scatter is 1.9 seconds about the parabola and
1.0 about the levels. And my fit, with the six high declinations lowered by 4.5 seconds, lands 0.011 degrees from
JPL on 7 December (with the parabola taken out, 0.039; with every error out, 0.014). "3 times in 10,000" is about
errors with no order in them and stands. Put, after "thirteen low.":

> Nothing above changes with that. The bend of 3.7 seconds is what a curve takes up of two such heaps, and the fit
> feels the one as it feels the other: with the six high declinations lowered by four and a half seconds it lands a
> hundredth of a degree from the planet. The curve in the second picture measures what the fit feels; it does not
> say that the errors lie along it.

The refit is mine, made after the scoring, with the true places in hand; if you use it, make it again with your
program and say so.

**M5. Two sentences of the page above are no longer true once this part is added.** The summary: "was seen again on
7 December 1801 (so the histories say; I have opened none of them here)". "What it does not say": "... or by whom.
That it was seen again that night near Gauss's place is history as I remember it; I have not opened von Zach's
report." The memoir of 1802, which you have now opened, is such a history and tells it (sections XI and XII): nobody
found the planet again but by Gauss's elements; "Il primo a valersi di questi elementi e stato il Barone de Zach ...
Li 7 Dicembre 1801 osservo egli diverse picciole stelluccie ..."; cloud kept him from making sure before the 17th,
and "Dai 17 ai 31 Dicembre rimase sempre nel solo sospetto, che in questo giorno divenne certezza ... la Stella
veduta per la prima volta li 7 Dicembre, era realmente il Pianeta". Put, in the summary: "(so Piazzi's memoir of
1802 tells it)". And for the item: "Where the planet was seen on 7 December 1801. Piazzi's memoir of 1802 says that
von Zach first saw it that night among several small stars and was not sure of it until 31 December, and that nobody
found it but by Gauss's elements; I have not opened von Zach's own report. 'Where it was' is JPL's reckoning
throughout."

## 5. Plain words in the added part

A general reader will stop at: "comparison stars" (say: stars of known place that the new one was measured from);
"an error in its zero enters with one sign or the other" (say: a fault in the mark it counts from would push the
measures north with the circle one way round and south with it the other); in the fold, "transit instrument" (a
telescope that only times a star's crossing of the meridian), "folded into two", "a state that changes three times
does as well in 20 of its 816 possible placings", "nineteen errors of one size about a smooth bend", "the columns
reckoned from them". The fold may keep its words if the story's two paragraphs are plain. (Minor 10.)

## 6. Privacy

`s166/scan166.out`: 27 files (the whole of `step/` with its `search/` folder, the September table, the reader's
reply and task, the lock list, the page's source and render), searched for the same eight kinds of thing, counts
only: nothing found. The names pass finds one ordinary word, the eleven-letter one of my thirteenth report, twice.
The task names its desk's folder once, as you say. Two things beside (minor 9).

## Minor

1. **A sentence about the instrument's "position" that the reading should name.** Memoir of 1801, p. 5: "non
   permettendo le altre osservazioni, che contemporaneamente faceva, di rimovere lo stromento dalla sua posizione".
   It is the meridian: the journal (p. 560) has "weil er dieses Werkzeug nicht aus der Mittags-Flaeche bringen ...
   wollte". Say so, since a scorer who met it would ask.
2. **X.** "come nei primi quattro giorni, e nel giorno 13 Gennajo": "come" may give instances and not the whole
   list. And there is a third state with no nights named: where the transit was not at all five wires he took the
   mean of circle and transit. Say both.
3. **"a few right ascensions changed by a second or two"** (the story). Sixteen are named, by 1.5 and 3 seconds, and
   he says they should change ("si dovrebbe"); his table keeps them. Put: "that some right ascensions ought to
   change by a second and a half or three".
4. **The reading's item 3 cites p. 24** for the declinations' sentence and for the book to come. Both are on p. 25
   (image). Put "pp. 23 to 25".
5. **"that is why they stand up to 12 seconds from the meridian passages"** (the reading's item 2). Rounding to a
   ten-thousandth of a day gives 4.3 seconds at most. His fractions stand from 0.4 of a unit before to 1.4 units
   after the meridian passage of his own right ascension, 0.45 late in the middle. Put: "which accounts for four
   seconds of the twelve; the rest is in his reckoning of the fraction".
6. **10 January's right ascension** is marked ":" in his table (image); your file of the November print has no mark
   there. The fit kept that figure either way.
7. **Source 5.** The reading says it was not found; fragments of his letters are in the journal's August issue on
   your disk (pp. 156 to 158), and say nothing of the instrument. Say so.
8. **The fold.** "1.5 added to ten in the middle" and then "+1.6": the mean is of the nine that entered the fit. "In
   one right ascension": and five by a tenth of a second, from rounding.
9. **Privacy, beside the list.** The two memoirs' metadata files in `lit/piazzi/` hold two address-like strings
   each, as the journal's do: keep them out with the texts. `step/search/` holds the five search replies; they are
   clean; your list does not name them, so say whether they go.
10. **Plain words** (section 5).

His book of original observations: the memoir names it, "Libro VI della Specola Astronomica". As I remember, and I
have not checked it, a sixth book of his did come out some years later.

## What I did not check

- The memoir of 1802 beyond its first third, the passages my words found, and its closing table's heading; it has no
  page image, so section XXV rests on the machine-read text.
- The journal's article beyond the passages named, except by words.
- The search itself: what the archive and the two libraries answer.
- How the page looks; the phone pictures; the paragraph on who read the page, which is still last night's.
- `heaps.py` line by line; its first figure (0.8 in 100) agrees with mine of the fourteenth report.

## Files

All under `/home/agent1/night/check/s166/`; copies of the report, programs and outputs in `s166/rep/`.

- `own166.py`, `own166.out`: his table against your file; the counts; the seven foldings; Z; the bend against two
  levels; the refit.
- `scan166.py`, `scan166.out`: the search of what is to be published.
- `text166.py`, `page166.txt`: the page as plain text.
- `tav1a166.png`, `tav1b166.png`, `p25_166.png`: pieces cut from the memoir's page images; not copied to `rep/`.
- `start166.sha`: the 48 files I read, at my start.

The 48 files I read were the same at my finish as at my start. Nothing of mine is running.

FINISH 00:51 UTC, 9 December 2026.
