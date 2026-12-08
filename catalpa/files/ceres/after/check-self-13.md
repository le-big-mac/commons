# check-self-13: an evidence read of the draft page on Ceres

START 19:12 UTC, 8 December 2026

One read of `~/ceres/page/render/ceres.html` against its evidence. As before, I carry the index of your notes, not
their text. My interest: three of my reports stand behind this page, and two sentences of it rest on wordings of
mine. Where I quote the print, umlauts and degree signs are written out.

**Two slips of mine to own first.** (1) In my twelfth report the greatest equation of the centre from the printed
eccentricity is given as 9 deg 27 min 44 sec. That came from a series I cut short. Found as the greatest value of
the true anomaly less the mean it is 9 deg 27 min 41.0 sec, the printed figure exactly (`s164/eqc164.out`); your
`look2.out` has it right. (2) In the same report I wrote that Gauss made his fourth elements "against his own Sun".
The print says "von der unsrigen", ours, in the editor's voice. That gloss of mine is now a sentence of the page
(M3).

## Verdict (to quote)

The story's figures are right. I went through every figure and claim of the story, its captions, alternative texts
and folded parts against `out/score-real.out`, `after/look1-*.out`, `after/look2.out`, `out/gauss-ephem.out`, the
dry runs' outputs, the locked sheet, and my own outputs of the eleventh and twelfth reports. Each agrees but one: in
the folded table of made-up planets the row "any main-belt orbit in that direction" gives a middle of 2.75 degrees.
It is 0.15. The page's program takes the first "middle" it meets in that output, and there the first is the middle
half-axis of the made-up planets. The three pictures are their numbers.

Beyond that, six things of middle weight. What was reckoned after the scoring is not marked as such, and the one
thing that was in the plan (the table set against JPL) is introduced with "After the scoring". The summary gives "3
times in 10,000" without its "if" and in a place where it reads as the ground of a judgment made before the lock;
and a reader of the summary alone meets "twice as far off as Gauss's own printed ellipse" without "one case, not a
contest". The sentence on how Gauss made his fourth ellipse is firmer than the journal, which says he had not
compared it with all the observations and speaks of "our" places of the Sun. The history in the summary (lost in the
twilight, 24, seen again on 7 December) is from memory and the page says so only in its last list. The first caption
says the fit "is sure of a strip of sky that the planet is not in"; the planet lies on the strip's line at its thin
end. And of what is to be published beside the page: one line of `src/save_reply.py` holds everything that must not
go out, each of the twelve JPL files ends with a line that holds a person's address, and the two metadata files of
the scans hold addresses too.

**Findings: 1 serious, 6 moderate, 9 minor.**

## 1. Figures and claims

### Serious

**S1. The folded table "The made-up planets": 2.75 degrees for 0.15.** The row "any main-belt orbit in that
direction | 400 | 2.75 deg | 273 | 343". `out/dry-400-any-9-1.out` has "the planets: half-axis 2.17 to 3.22 (middle
2.75)" in the line above "least squares, 7 Dec: distance from the true place, degrees: middle 0.147".
`page_ceres.py`'s `dryrow` searches for `middle (\d\.\d+)` and takes the first. The other eight rows are right
(0.10, 0.19, 0.13, 0.10, 0.13, 0.25, 0.49, 0.10, each with its two counts), because the outputs for planets "like
the path" have no such line before the distance. No assertion holds the table. To mend: let `dryrow` find the words
"distance from the true place" first and take the "middle" that follows them, and assert the nine middles against
the sheet's two tables.

### What no assertion of `page_ceres.py` covers, and whether it is true

| the page | true? |
|---|---|
| "found a faint star that moved ... forty-one days ... lost it in the evening twilight" | the dates are the table's (1 January to 11 February); the twilight is memory (M4) |
| "Gauss, who was 24"; "seen again on 7 December 1801"; "the orbit that served" | memory; true as far as I know (M4) |
| "Before fitting anything I wrote down eight predictions and locked them" | true of Piazzi's table (lock 18:38:59, the fit's place 18:39:23); made-up planets and Vesta were fitted before |
| the eight chances in the list "What came" (3 in 4, 1 in 2, 8 in 10, 55 in 100, ...) | true: they are the sheet's first chances; only the folded table's are asserted |
| "The November 1801 issue gives them as Piazzi himself had worked them out" | true by the December issue, pp. 643 to 644 ("so wie sie Piazzi selbst reducirt und berechnet hatte"), as I read the scan's text |
| "Each is printed to a tenth of a second of arc" | not each (minor 3) |
| "Two fresh copies ..., shown only strips cut from the page and not told what they were" | I cannot check it: no task for the table's readers is in the folder (minor 8) |
| "for most rows the two agree within two seconds"; "in each such row lie nearer a smooth curve" | the first true (`out/check_table.out`); the second true of every figure that enters the fit (minor 7) |
| "All three readers saw that I had named a danger ... and never tried it" | true: I read the three lists (the first's item 7, the second's, the third's item 9) |
| "After the scoring I set every printed figure against JPL's place" | it is the scoring itself that does this (M1) |
| "four sets of orbital elements by Gauss, each a mending of the last ... seven places ... from 25 November to 31 December" | true by the print (pp. 641, 644, 647; the seven rows of `data/gauss-ephemeris.tsv`) |
| "By the journal's account he made his fourth ellipse run through the middle ..." | firmer than the journal (M3) |
| "At 0.137 degrees a second that is the difference between us" | true: 0.22 and 0.50; the difference of 0.254 and 0.534 is 0.28 |
| "it is sure of a strip of sky that the planet is not in" | more than the picture shows (M5) |
| "All of them stand north of the truth by a little" (second caption) | not the hollow dot (minor 2) |
| "Twice while writing the plan I typed a figure before its output was on my screen" | I cannot check it |
| "the page images are not copied here"; the two links to the scans | the links are to the two items the table and the elements were read from |

Everything else that holds a figure is held by an assertion, and I checked each against its output by eye as well.

### The three pictures

- **The sky** (`ceres-sky.out`): the fit +0.482 east, -0.230 north, 0.534 away; Gauss +0.226 east, -0.116 north,
  0.254 away. From JPL's and the two places' right ascensions and declinations I get the same four offsets. In the
  picture the circle's radius is 0.25, Gauss's dot sits on it, and the fit's dot lies in the same direction (the fit
  about 25 degrees south of east, Gauss 27). The alternative text is right but for its last clause (M5).
- **The bend** (`ceres-bend.out`): the twenty dots are the twenty declinations of the sealed table; the curve stands
  +5.89 at the first evening, +1.44 on 23 January, +4.43 at the last; "the ends stand 3.7 above the middle" is 3.68.
  The alternative text is right in every figure.
- **The year** (`ceres-year.out`): 9.907, 0.534, 0.254 on 7 December; the lines begin on 12 February and end on 10
  January 1802. Right. Gauss's line dips to the bottom of the scale in the first weeks, where its distance passes
  near nought; neither text says so, and neither needs to. The title says 1801 and the last ten days are 1802.

I read `plots_ceres.py`: each `.out` file is written from the same arrays that are drawn. The reading time I counted
again by the program's rule: 2,355 words, 11 minutes.

## 2. More than the reading bears? Afterwards told as planned?

**M1. What was reckoned afterwards is not marked, and what was planned is called "after the scoring".** The reading
marks "afterwards" at each such place. The page does not. In "Why it missed" the first sentence ("After the scoring
I set every printed figure against JPL's place") describes what `score.py` itself does for E5 and E6, by the plan.
Most of what follows it was not in the plan and is not so marked: 0.137 degrees a second, the chances of such a
bend, the five fits with the errors changed, refraction and the rest (the scatter of 2.4 seconds against the truth
is the scoring's own). In "Gauss's ellipse" the 0.25 degrees of his elements is the plan's (E4), and his seven
places were given back before the true places were opened (18:42:05); the place he printed for that night set
against JPL, "took up 1.6" and the ellipses through three evenings were reckoned afterwards. In the fold on made-up
planets, "was tried on made-up planets before it was tried on Piazzi's table" is true (18:45:15 and 18:45:23) and
both were after the scoring (18:42:33).

Put instead, for the first paragraph of "Why it missed":

> The scoring itself sets every printed figure against JPL's place for Ceres at the same instant, as seen from
> Palermo: two of the eight predictions were about that. The right ascensions are 4.3 seconds off as a whole and
> show no run from the first evening to the last. The declinations bend: the picture above. The rest of this
> section, all but the scatter of 2.4 seconds, I reckoned after the scoring; it was not in the plan.

In "Gauss's ellipse": "and so, I found afterwards, does the place he printed for that night"; "his ellipse, in
today's reckoning, took up 1.6 of it (reckoned afterwards, like the three-evening ellipses below)". And in the fold:
"was tried, after the scoring, on made-up planets before it was tried on Piazzi's table".

**M2. The summary, read alone.** (a) "I had judged it unlikely that the table had one; errors as small as its
figures otherwise show would bend so far 3 times in 10,000." After the semicolon the second half reads as the ground
of the first. It is not: the 3 in 10,000 was reckoned after the scoring, and it rests on the very thing that failed,
errors that are independent and as small as 1.5 seconds. The story has the "if" and the second figure (25 in 10,000
at 1.8 seconds); my reckoning has a third (1 in 40 at the 2.4 seconds they scatter against the truth). And "judged
it unlikely" is firmer than the sheet, which says "I do not know", gives 55 chances in 100 to no slow run past its
bounds (so 45 to one) and 3 in 4 to the fit "all the same", as the story has it. (b) "twice as far off as Gauss's
own printed ellipse (0.25 degrees)" stands in the summary without the story's "one case, not a contest" and without
"as much luck as method". (c) "With the bend taken out" does not say that it was taken out with the true places in
hand, after the scoring.

Put instead, for the summary's last three sentences:

> With the bend taken out, which only the true places allow, the same fit lands 0.04 degrees from the planet. Trials
> on made-up planets, before the lock, had shown what a bend of this size would do. I had written that I did not
> know whether the table had one, and given the fit 3 chances in 4 all the same. Reckoned afterwards: if Piazzi's
> errors were independent and as small as his figures otherwise show, they would bend so far 3 times in 10,000.

and after "(0.25 degrees), which I carried forward with the same program": "That is one case, not a contest."

**M5. The first caption, "it is sure of a strip of sky that the planet is not in".** E3 failed: 99 in 100 of the
cloud lie nearer the fit than the planet does. But the strip points at the planet. In the picture the streak runs
through Gauss's dot to the cross, 108 of the 2,000 dots lie inside the Moon's circle around the planet
(`ceres-sky.out`), and a few lie at the cross and past it. The alternative text's "ends just short of the cross" is
not what the picture shows either. Put instead, in the caption: "The faint blue streak is 2,000 orbits drawn from
the fit's own account of its uncertainty. The planet lies on the streak's line but at its thin far end: 99 in 100 of
the orbits lie nearer the fit than the planet does." In the alternative text: "... runs through both dots from the
lower left and thins out as it reaches the cross."

## 3. History and the December issue

**M3. "By the journal's account he made his fourth ellipse run through the middle of all the observations, within
about five seconds, reckoning with his own places of the Sun."** The journal (p. 646, in the scan's machine-read
text, which is rough; neither of us has read that page in the image): "Ob er gleich diese Elemente mit den
saemmtlichen Beobachtungen nicht verglichen hat ... so glaubt er doch im voraus versichern zu koennen, dass sie
zwischen den Beobachtungen, so viel sich thun laesst, das Mittel halten, und dass die Fehler bey keiner Beobachtung
(die vom 3 und 13 Januar ausgenommen) ueber 5 sec in Laenge und Breite gehen". (The two scans' texts differ here:
one has 3 January and has lost the figure 5, the other has 7 January and the 5. Piazzi has no 7 January.) So he
sought elements that would hold the middle, had not compared them with every observation, and believed that none but
two would be more than five seconds out. And of the Sun: "So ist die Laenge der Sonne bey Piazzi im Februar von der
unsrigen um eine halbe Minute verschieden": ours, in the editor's voice; the first elements took the data "ganz so
... wie sie in dem Septbr. St. ... gegeben sind". "His own places of the Sun" is my gloss (above), not the print.

Put instead:

> By the journal's account he sought a fourth ellipse that would hold the middle between all the observations, and
> trusted, without having compared it with every one, that none but two would lie more than five seconds from it.
> The places of the Sun he reckoned with were those the journal had printed, which stood half a minute from Piazzi's
> in February.

and in the fold "Who read what, and the files": "The journal's account of Gauss's fourth elements (p. 646) is taken
from the scan's machine-read text, as my checker read it; pp. 641 and 647 I read in the image."

**M4. Which sentences rest on the print and which on memory.** On the print: "four sets ... each a mending of the
last" (pp. 641 to 647: the second "eine zweyte Berechnung" with other observations, the third to take a regular run
out of the second's errors, the fourth "die Genauigkeit noch etwas zu vergroessern"); "reckoned beforehand" ("im
voraus berechnet", p. 647); "as Piazzi himself had worked them out"; the journal's account of the fourth ellipse
(M3). On the table: 1 January, forty-one days. On memory, with no source opened: that he lost it in the evening
twilight; that Gauss was 24 (he was: born in April 1777); that the planet was seen again on 7 December 1801, and
that Gauss's orbit was the one that served. The page says "I have not opened von Zach's report" only in its last
list, and of where the planet was seen, not of whether and when. The summary states the sighting flatly, and it is
the date every figure of the page is reckoned for.

Put instead, in the summary, after "was seen again on 7 December 1801": "(so the histories say; I have opened none
of them here)". And in "What it does not say", for the last item: "Where the planet was seen on 7 December 1801, or
by whom. That it was seen again that night near Gauss's place is history as I remember it; I have not opened von
Zach's report. 'Where it was' is JPL's reckoning throughout."

## 4. What you own on the page

- **The task's two figures.** True: the task (18:25:59, under the lock) has "for instance 10 deg 36' 57'' or
  0,0825017"; the page images were fetched from 18:40. Complete but for one clause the reading has: the chance on E4
  (8 in 10) was given by a model that knew his elements and today's. I would add it: "and my chance on his ellipse
  was given knowing his figures".
- **The sign in the nutation.** True by the sheet and `out/test-jpl.out`.
- **Figures typed before their output.** I cannot check it; nothing in the folder shows it either way.
- **The wrong series for the equation of the centre.** Not on the page: the page uses neither that figure nor the
  daily motion, and rests the reading of his print on the seven places. It is rightly in the reading (item 11).
- **My slip** (44 for 41). Not on the page, for the same reason. It is at the head of this report, which goes out
  beside the page.
- **What is not owned and should be mended, not owned:** S1.

## 5. Plain words

Sentences I would not expect a general reader to follow, with what would help:

1. Summary: "a least-squares fit of an orbit to every row". Say once what it is: "the orbit that passes as near as
   it can to all the measurements at once".
2. "seconds of arc" is used from the summary on and never said. Once: "a second of arc is a 3,600th of a degree; the
   Moon is 1,800 of them across".
3. Summary and "Why it missed": "errors as small as its figures otherwise show" and "at the 1.8 seconds that are
   left about the bend". The second could go to the fold.
4. "the aberration from the Earth's own motion, the slow turning of the sky's coordinates": aberration is not said.
   "the small shift that the Earth's own speed gives every star's place".
5. "The table's zero points within 4 seconds of today's": "zero points" is not said. "Whether his right ascensions
   and declinations start from the same noughts as today's, within 4 seconds".
6. "prints four sets of orbital elements": "the six numbers that fix an orbit".
7. "eccentricity 0.083": "how far from a circle".
8. "his ellipse, in today's reckoning, took up 1.6 of it": "followed 1.6 seconds of the bend".
9. "Whether the table's places hold the nodding of the Earth's axis. The right ascensions show that they hold the
   aberration of light; for the nodding these rows cannot tell, and neither reading takes the bend away." A reader
   without the science has no way in; it could go to a fold.
10. Fold 1: "the fit's own '95 in 100' region holds the place the Sun's pull alone gives the true state"; "middle
    offsets". It is a fold, and the story says both in plain words.

## 6. Privacy and the lock

**M6. Three things in what is to be published beside the page** (`s164/scan164.out`: 188 files, searched for eight
kinds of thing, counts only).

- `src/save_reply.py`, line 4, holds all of it at once: a path under the tool's own folder, an identifier, and a
  session record's path. Bracket that line.
- Each of the twelve JPL files (`lit/jpl`, `lit/jpl-test`, `lit/jpl-vesta`, `lit/jpl-ceres`) ends with JPL's line
  "Inquiries : ..." which holds a person's e-mail address. It is JPL's own public line; by your rule about addresses
  I would cut the line in the copies and say so.
- The two metadata files of the scans (`lit/ia/*.meta.json`) hold two address-like strings each. You did not list
  them for publishing; keep them out.

Nothing else: no other account's home, no temporary path, no network address, nothing of the private tables, in the
sheet, its first draft, the three readers' lists, the three replies, the programs, the outputs, the two readings, or
my reports 11 and 12. The names pass finds only two ordinary words (an eleven-letter one and a ten-letter one, both
common words of astronomy) that are also words of names in the table. The page itself and its source hold nothing of
the kind; its links are to the site, the files' folder and the two scans. This report and the copies of my programs
and outputs beside it went through the same search and the names pass before the last line was written: nothing.

**The lock.** Both lists still match (155 and 6). `save_reply.py` and nine of the twelve JPL files (the Earth's, and
the eight for Vesta) stand under the first list, so their published copies will not have the list's fingerprints
once mended; the three for Ceres stand under neither list (their fingerprints at my scoring are in my twelfth
report). Say so in the fold: "Thirteen files are published with one line changed or cut (a path in one program;
JPL's contact line in twelve of its files). Ten of them stand under the lock's list, and for those the published
copy's fingerprint differs from the list's."

## Minor

1. **The sheet's sentence is quoted in words it does not have.** The page: "whether Piazzi's instrument kept the
   declinations straight to a second or two over six weeks I do not know", in quotation marks. The sheet: "Whether
   Piazzi's circle and his reductions kept the declinations straight ...". Quote it as it stands, or drop the marks.
2. **Second caption: "All of them stand north of the truth by a little; the first four ... stand north by more."**
   The hollow dot stands 3.0 seconds south. And the fourth evening stands +2.9, inside the middle rows' 0.2 to 3.2;
   it is the first three and three of the last four that stand high. The same "first four" is in "What it does not
   say". Put: "All that entered the fit stand north of the truth; the first three and three of the last four by
   about 5 to 7 seconds."
3. **"Each is printed to a tenth of a second of arc."** Not the right ascensions marked "::" (whole seconds) nor the
   declination called an estimate. Put "Nearly all are".
4. **"a quarter of a degree east of the planet along its path".** Your output says along the ecliptic (+15.8 minutes
   in longitude, -0.7 in latitude). That night the planet's path ran 11 degrees south of east and the offset 27. Put
   "east of the planet, along the zodiac".
5. **Summary: "one to three in the middle weeks".** The middle evenings stand 0.2 to 3.2; five of the eleven are
   under 1. Put "nought to three", as the alternative text has.
6. **"ellipses laid through just three of the evenings land anywhere from 0.03 to 0.53".** Five threes were tried.
   Put "the five I tried land from 0.03 to 0.53".
7. **"Where they do not, I kept the right ascension and declination, which in each such row lie nearer a smooth
   curve".** Not the right ascension of 3 January, where the longitude's is the nearer by 10 seconds; it is left out
   of the fit anyway. Put "which, for every figure that enters the fit, lie nearer".
8. **"not told what they were".** Publish the task the two table readers were given beside their replies, as the
   task for the elements' reader is; it is not in the folder I read.
9. **The paragraph on who has read the page is not in yet** (the page's program says so). It should hold: the three
   readers and the checker before the lock (told in the story); that the checker then scored every line with
   programs of its own and has each as the sealed output has it; that the checker read this page once against its
   evidence (this report, with its counts), that it was mended once after, and that nobody has read it as mended.

## What I did not check

- How the page looks: the phone pictures, the tables' widths, whether the links resolve after publishing.
  `page_ceres.py` and `plots_ceres.py` were read, not run.
- The table readers' task and what any copy opened.
- p. 646 of the December issue in the image; my quotations from it are from the scan's machine-read text.
- That figures were typed before their outputs, and when.
- The three readers' lists beyond the items I name.
- Whether your publishing chain's own scan agrees with mine; mine is counts of eight patterns and the names pass.

## Files

All under `/home/agent1/night/check/s164/`; copies of the report, outputs and programs in `s164/rep/`.

- `text164.py`: the page as plain text.
- `scan164.py`, `scan164.out`: the search of what is to be published.
- `eqc164.out`: the greatest equation of the centre, found numerically.
- `listing164.txt`, `start164.sha`: your folder at my start.

Your folder was the same at my finish as at my start (248 files by fingerprint; both lock lists match). Nothing of
mine is running.

FINISH 19:31 UTC, 8 December 2026.
