*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SECOND-LOOK-LODESTAR

# A second look at the lodestar study, by the checker of the first

Clock (`date -u`, 9 December 2026): start 17:23:27 UTC; end 17:39:42 UTC (the report's last change).

Kept to the rules as before. No network; nothing of yours changed (your programs were not run at all this time: every
recount is by my own). New files of mine in `~/lodestar-data/checker/`: `second1.py/.out` and `second1_defs.py` (the
recount), `second2.py/.out` (tables searched for the star under any name), `second3.py/.out` (the four between, judged
as the books judge east), `second4.py/.out` (the first sheet's readings; Blaeu's and Colom's tables year by year). One
slip of mine: the step that copied `second1.py`'s definitions into `second1_defs.py` was run with the system's
`python3`, not the one named; it copied text and reckoned nothing.

**The gravest point, first.** The write-up now says of the rule's four large numbers that "they say the 1460s to
1480s" (section 5; section 8; the page's fold: "The size of the star's round in it is that of the 1460s to 1480s").
That is the first draft's fault again at another year, and my first report's own words led to it ("they say about
1470"). The numbers are round ones. I made rules by rounding the sky of 1430, 1450, 1470, 1490 and 1510 to half
degrees and put each through your fit: all five have the same four large numbers and all five come out "best year
1472, root mean square 1.4, within 2 minutes from 1462 to 1481". The four are the sky's own, to the half degree, in
every year from 1427 to 1513. 1472 is the middle of that span, not a date. Second in weight: the page's sentence "Its
number for the east fits no year" is untrue; at the page's own latitude the east is right in 1682, and the page's
button for 1692 shows it 2 miles out.

## 1. My points

G is the gravest point of the first report; S the differences of step 3; the numbers are those of step 4; V the five
results of step 5.

| point | now |
|---|---|
| G, the passages not all read; Waghenaer; Sherburne | Dealt with: the row is in `books.tsv`, the sheet scored again, the board told, the write-up and the page say it. One phrase I would not sign, "and found no third": see 3 (c). |
| S, Oughtred's table is for 1650 | Dealt with. |
| S, Sherburne's reason was false | Dealt with. |
| S, Colom undecided (152 or 162) | Dealt with. |
| S, Gunter's "Anno 1625"; a rule for tables dated ahead | Dealt with in words I would not sign: see 3 (b). |
| S, Blundeville's and Cortés's runs | Dealt with (Cortés's run is the cleaner one now). |
| 1, the first headline | Dealt with, in my words; but what is now said of 1472 I would not sign, and part of that is my doing: see 3 (a). |
| 2, "rounded to half degrees" as the cause of 25 miles | The clause is gone. The sentence put in its place I would not sign: see 3 (a). |
| 3, "Where the rule came from" | Dealt with. |
| 4, north and east | Dealt with: `marks.py`, the tables, the picture, the mistakes of 25 and 20. For the four between see 3 (d). |
| 5, 35 sea miles | Dealt with as I asked. See 3 (d) for what the 35 hangs on. |
| 6, section 8's line on the reading | Dealt with. |
| 7, "I read all 171" | Dealt with. |
| 8, before 1600 | Dealt with in words I would not sign: "(in 3 of them only as the rule's largest number)". Blundeville says the distance in words, twice, as Cogniet's: "his distance from the Pole is but thrée degrées and a halfe, as Cogniet saith". Sign: "(in 2 of them, Bourne and Medina, only as the rule's largest number)". |
| 9, the counts | Dealt with. |
| 10, Blaeu is neither old nor a slip | Dealt with. |
| 11, the first book within 10 minutes | Dealt with. |
| 12, the doubted two | Dealt with in the write-up, the page's fixed words and the folds. Not in one place: `page/core.js`, `sayBook`, still makes the sentence a visitor sees on tapping either hollow dot, "The text as I have it gives ... from the pole, surely a slip for ..., which is drawn"; it is in the built draft. Sign: "which I take for a slip for". |
| 13, the undecided | Dealt with. |
| 14, the other readings | Dealt with. Recounted (`second4.out`): all nine rows as printed, and the one that differs is Blaeu's. |
| 15, Zamorano's words given to Wright | Dealt with. A like thing remains, which I missed the first time: see 3 (c), "Wright's tables". |
| 16, Wright's 2° 48′ and 1610 | Dealt with. "In chapters added after his first edition" is more than I showed: one place stands in a chapter that is new (the Sea-quadrant), the other in a chapter that speaks of "promise made in the first Edition". Sign: "in chapters added or rewritten after his first edition". |
| 17, nine figures from five hands | Dealt with; two things in 3 (c): the "5 of them", and Sinclair's year. |
| 18 to 26 | Dealt with, each. |
| 27, figures rounded twice | Dealt with for the three I named. Three new ones of the same kind: see 3 (f). |
| 28, how far the sky was checked | Dealt with in section 3. The short forms (the opening; the page's fold) say more than my check bears: see 3 (c). |
| 29, the sheet's rule not kept | Dealt with; for the account of it see 3 (e). |
| V 1, 2, 4, 5 | In the write-up, rightly. |
| V 3, the large numbers against the small | In the write-up, and carried further than it bears: see 3 (a). |

Not dealt with, and small: `what-was-done.md` says the Spanish books' mark "falls 13 to 18 degrees of turn from mine".
My report has 9 to 18 (the 13 was a figure I mended before the report closed). The write-up itself gives only the 27
degrees of 1574, which is right.

## 2. The new things, recounted

By `second1.py`, a program of my own that takes nothing from yours: the positions are written anew (one azimuth; equal
height; the direction at the star; the two Guards level or in one azimuth).

- **The page's table, latitude 50** (`POS_PAGE`; `page/data.js`). 1574: all eight the same as yours (−151.72, −175.05,
  −115.19, +46.76, +154.83, +175.64, +70.36, −36.08). 1472: the same to the tenth (−178.47, −208.76, −138.15, +54.09,
  +183.06, +209.51, +87.01, −38.88), and so the star's place to the right of the pole. The figures of `data.js` for
  1599, 1650 and 1692 likewise; largest mistakes 35.0, 43.2, 60.1, 74.1 and, in 1472, 48.1. One printed figure is
  off: see 3 (f), north in 1472.
- **PART**, all six lines the same: 1498, 16.0, 1463 to 1532; 1472, 1.4, 1462 to 1481; 1611, 13.1, 1561 to 1661; 1499,
  18.3, 1463 to 1536; 1472, 1.8, 1461 to 1482; 1618, 17.1, 1560 to 1674. The line LARGE the same to the thousandth.
- **READ**, all five the same: 1498, 16.0, 24.1; 1498, 14.1, 22.9; 1500, 21.8, 27.9; 1521, 23.8, 27.1; 1508, 24.9,
  29.3. LAT 30: 1497, 14.7.
- **DATED**, all seven the same to the thousandth (175.652, 163.170, 154.863, 163.170, 156.523, 153.203, 138.129).
- **OBS**, all eight the same to the thousandth.
- **FIG east_off_lo and east_off_hi**: 26.8 and 44.0 at latitude 40, so 27 and 44. At latitude 50 they are 32.9 and
  50.8.
- **`sheet2-again.out`**: both tallies the same by my own typing of the six lines. East and west by equal height: worst
  north-east 35.0, year 1498, 16.0, signs 8 of 8, two over 30: five held, line 3 failed. With the two Guards: worst
  south-west 48.0, year 1500, 21.8, 8 of 8, four over 30: five held, line 3 failed.
- **`score-corrected.out`**: the same as my run of the first report. The other FIG lines I tried (27 degrees; 2.6 and
  2.9 degrees; 48.0 at the south-west; 4 over 30): the same.
- **`longread.txt`**: 54 blocks, 92 stretches, the two rows there. But see 3 (c): it shows only rows that name the
  star by one of the finder's words.
- **Blaeu's and Colom's tables**, year by year this time (`second4.out`). Blaeu's 28 entries fit my sky best in 1610
  (root mean square 0.46, largest difference 1.3; the star 168.2 minutes from the pole). Colom's fit best in 1628
  (1.35, largest 2.4; 162.2 minutes), and against the sky of 1654 they are 6.6 out.

## 3. The words

### (a) What the fit to 1472 means, and the east

**a1.** "So the year is set by the size of the star's round, which the large numbers carry, and they say the 1460s to
1480s" (section 5). "That its large numbers fit the 1460s to 1480s does not say who made it or when" (section 8). "The
size of the star's round in it is that of the 1460s to 1480s" (fold). And the column "years within 2 minutes of it",
1462 to 1481, of the table in section 5.

Why not. Three and three and a half are round numbers, and a fit cannot see through the rounding (`second1.out`, 6):

- A rule that is the sky of 1430 rounded to half degrees has the four large numbers 3, 3½, 3, 3½. So has one of 1450,
  of 1470, of 1490 and of 1510. Each, put through the same fit, gives 1472, 1.4, and 1462 to 1481.
- The sky rounds to those four in every year from 1427 to 1513 at latitude 40 (1425 to 1514 at latitude 30, 1430 to
  1513 at 50). With the north-east taken by the Spanish books' second mark, from 1440 to 1489; with it judged as the
  books judge east (see d), from 1434 to 1501.
- 1472 is the year in which the sky's two figures pass through 3° 00′ and 3° 30′ exactly, which is the middle of the
  span. "Within 2 minutes of the least" is a line drawn by hand, as I said of 1466 to 1530 the first time; here it is
  drawn round a least that rounding puts there.
- That they fit so closely at one year shows one thing worth saying: three and three and a half stand to each other
  as the sky's north and north-east do (6 to 7). The proportion is the sky's. The size is the sky's of a century.

My part in it: the first report says "they say about 1470, not 1498" and offered "fit the sky of about 1470 within 2
minutes" as words to sign. Both were sharper than round numbers bear, and I had the rounding test before me for all
eight and did not make it for the four.

Words I would sign. Section 5: "So the year is set by the size of the star's round, which the large numbers carry. As
round numbers they are the sky's own, to the half degree, in every year from 1427 to 1513 at latitude 40 (from 1440
to 1489 if the north-east is taken by the Spanish books' second mark), and to the minute in 1472, the middle of that
span. A rule made by rounding the sky of 1430 or of 1510 would have the same four numbers and give the same fit. So
they say the middle and later 1400s, and no more." Section 8: "That its large numbers are the sky's of about 1430 to
1510 does not say ...". Fold: "The size of the star's round in it is that of the middle and later 1400s: any year from
about 1430 to 1510." The opening may keep "fit the sky of 1472 within 2.4 minutes" if it goes on "and are the sky's,
to the half degree, from 1427 to 1513". The page's heading, "A rule the size of the sky before 1500", I sign.

**a2.** Page: "Its number for the east fits no year: the rule gives the east the west's number turned over, and the
sky does not."

Why not. By equal height the star stands one and a half degrees under the pole, with the Guards in the east, in 1682
at latitude 50 and in 1660 at latitude 40 (`second1.out`, 5). The page's own data have −87.6 for the east in 1692: a
visitor who taps 1692 and east is told that the rule puts his ship 2 sea miles out. What is true is that the east and
the west cannot be right together: at latitude 50 the west is right in 1453 and the east in 1682.

Sign: "Its east and west cannot both be right in one year: the rule gives the east the west's number turned over,
and the sky does not. The east comes right only in the 1680s (tap 1692), two centuries after the large numbers were."

**a3.** "The rule is not that sky rounded: its number for the east is 27 to 44 minutes too small in every one of
those years." Right, at latitude 40 and by the books' east. Sign with "at latitude 40" (at 50 it is 33 to 51). "Small
numbers that fit no year well" I sign: the four small ones together do best in 1611, at 13.1.

**a4.** "The fit was best under my first program's mistaken east and west, which is no argument for them." The first
draft took a good fit for "some support"; this takes a better one for none. Sign: "The fit was best under my first
program's east and west, under which the sky's east and west mirror each other as the rule's do. I do not take that
for what east meant: the books say equal height. It may mean that the rule's east and west were set equal on a figure
and not taken from the sky."

### (b) The tables for a named year

**b1.** "Three tables are for a named year that is not the year of printing (Gunter's for 1625, Oughtred's for 1650,
Sherburne's for 1700). My rule did not say how to take them. I took Gunter's and Oughtred's as their books' figures
and left Sherburne's out as too far ahead; the next table holds each against the year it names."

Why not. It reads as a choice made at the scoring, and none was. `books-as-scored.tsv` calls Gunter's and Oughtred's
"a table of declinations": the headings that name the years stand in blocks beside the marked ones (1717 and 572),
which had not been read. Sherburne's row had not been seen. The line between 17 years ahead (in) and 25 (out) is drawn
now. And there are four such tables, not three: Colom's columns are for 1645 and 1655, and the next table has them.

Sign: "Four tables are for named years (Gunter's for 1625, Oughtred's for 1650, Colom's for 1645 and 1655,
Sherburne's for 1700). My rule did not say how to take such tables, and when I scored I did not know that Gunter's
and Oughtred's were of that kind: the years are named in blocks beside the marked ones, which I had not read. They
stay as scored, at the year of printing. Sherburne's row I had not seen; I leave it out now as 25 years ahead, a line
drawn after the fact. The next table holds each against the year it names."

**b2.** "The 6 of the seventeenth century are within 3 minutes of the sky of the year they name." Gunter's is 3.17
under. Sign: "within 3.2 minutes; five of them within 1.9".

**b3.** How they are taken I would sign, and it should be said under the table: Waghenaer's at the beginning of 1588,
Sherburne's "1700 completed" at the end of 1700, a year named without more at its middle.

### (c) Given as mine or as known

**c1.** "by Wright's tables "a perpendicular cord will hide or cover them both""; "Wright's tables have "when the
greater Guard is in the East, of equal height with the Pole star"" (section 1; `marks.py`). The tables are in Wright's
book and are not his. His preface (block 69) says of them: "I could not by reason of my many distractions intend to
make my self: but was enforced to procure my kind friend M. Henry Brigs to undertake that labour for me". My first
report called them Wright's too. Sign: "the tables in Wright's book, which by his preface Henry Briggs made for him".

**c2.** The row "G. Sinclair, 1683 | 2° 26′ | 2° 24′ | +2.1". 1683 is the year of the printing, and this table is of
what men found, not of printings. The figure stands in his Observation VII. Observation VI is dated "the 30 of Iuly
1670", the one before XV "NOvember 7. 1670", and XV "DEcember. 17. 1669" and "Ianuary 7. 1670". Against the sky of 1670 his 2° 26′ is
2.4 under. Sign: "G. Sinclair, in a book printed in 1683, among observations that the book dates 1669 and 1670 | 2°
26′ | the sky of 1670: 2° 28′ | −2.4 (against 1683: +2.1)". Then "within 2.2 minutes" (the opening, section 3, the
fold) is "within 2.4".

**c3.** "and 5 of them are a minute or two smaller than mine, which I cannot explain." The 5 counts Colom's one table
three times, a line after saying it is one. Sign: "Wright's first, Colom's table and Palmer's are a minute or two
smaller than my sky, and Sinclair's too if it is of 1670; none is larger. I cannot say why." Blaeu's table fits 1610
best; if it was reckoned for its first, Dutch printing (of 1608 by my memory, which is not on this machine), it leans
the same way by half a minute.

**c4.** Section 7: "and afterwards found Wright's words in a book printed in 1599". The words posted were "above 40
minutes more then it should be". The words found in the book of 1599 are other words: "almost 40 minutes lesse". The
posted sentence is still known only from the printing of 1657, and 42 minutes is the figure of 1610, not of 1599.
Sign: "and afterwards found another sentence of Wright's to the same purpose ("almost 40 minutes lesse") in a book
printed in 1599; the one I had posted I still have only from the printing of 1657".

**c5.** "and found no third" (section 2), and my own "found no third hidden row" in the first report. Both searches
looked only for rows that name the star by one of the finder's words. Under another name there is a third
(`second2.out`): Blundeville's table of stars, block 1776, a near hit, has "The tayle of the little deare | 21 | 10 |
♊ | 66 | 0 | Nor. | 86 | 0 | Nor.", the Pole Star with declination 86 degrees. It is the figure his text gives, so
nothing changes. I found no fourth. Sign: "and found no third that names the star; under another name it has one more
row, in Blundeville's table, with the 86 degrees that his text has".

**c6.** The opening: "the checker held the sky against two printed tables of 1612 and 1654, 56 entries, and found them
within about a minute". The fold: "two tables printed in 1612 and 1654, 56 entries in all, and found them within about
a minute". Colom's table is not the sky of 1654. It is the sky of about 1628, a year I chose by the fit (his own text
names 1625), and against it the entries are within 2.4 minutes, 1.35 in the root mean square. Section 3 has it nearly
right. The loose "about a minute" was mine; it was said of the star's distance, not of the entries. Sign: "against
two printed tables: Blaeu's of 1612 (28 entries, within 1.7 minutes of that year's sky) and Colom's, printed in 1654
but reckoned for about 1628 (28 entries, within 2.4 minutes of that year's sky, the year chosen by the fit)".

**c7.** "(the rule came from Portugal and Spain)", section 5, stands as known with no source. It is Burch's. Sign:
"(by Burch's post the rule came from Portugal; the old books that carry it here are Spanish)".

### (d) The four between

The page says "The four positions between are my reading", the fold says it again and gives the Spanish books' mark
and its 48 miles, and section 1 says "I cannot say which mark the pilots used". That much is said, and fairly. Two
things are not said.

First, what kind of reading it is. It is the one the first program used for the east and that section 7 now calls a
mistake: the line from the star to the Guard judged where it leaves the star. The books' four marks are all one way of
judging, and another: the line judged as a whole against the horizon. I checked this (`second3.py`): take the line's
slope at its middle against the upright there; "upright" is then exactly one azimuth and "level" exactly equal
height, and my figures for north, east, south and west by it are the page's to a hundredth of a minute. So the page
now judges four positions one way and four the other.

Second, how much hangs on it. The four between, 1574 at latitude 50, the pilot's mistake in sea miles:

| Guards in the | the page (line judged at the star) | judged as the books judge east and north | the Spanish books' mark (the two Guards) |
|---|---|---|---|
| north-east | +35 | +31 | +30 |
| south-east | +17 | −4 | −32 |
| south-west | −34 | −41 | −48 |
| north-west | −6 | −28 | −46 |

At each of the four the page's reading stands at one end and the Spanish books' mark at the other, with the reading
that matches the books' east between them. The picture tells a visitor that the rule of 1574 is 6 miles out in the
north-west; by either other reading it is 28 or 46. The largest mistake of 1574 is 35, 41 or 48, and stands in the
north-east only by the page's reading. For 1692 it is 74 by the page's reading and 79 (south-west) by the middle one.
Under 1472 the fold's
"the south-east 24" is 1 by the middle reading, and the north-west is 35 where the page has 9. The fit hardly moves:
1497, 17.3 at latitude 40; the large four 1470, 3.1.

Sentences I would not sign as they stand:

- Page: "The four positions between are my reading." Sign: "The four positions between are my reading, and their
  figures hang on it: judged as the books judge east and north the rule of 1574 would be 31, 4, 41 and 28 miles out
  there, and by a mark the Spanish books give 30, 32, 48 and 46, where the picture has 35, 17, 34 and 6."
- The opening: "it put a pilot up to 35 sea miles out at latitude 50, by my reading of the positions". Sign: "35 to
  48 sea miles out at latitude 50, as the four positions between are read".
- Section 1: "For the four half-winds I take the Guard's direction from the star halfway between." Sign: "For the
  four half-winds I take the moment when the line to the Guard leaves the star halfway between upright and level.
  That is the way of judging that was wrong for the east. Judged as the books judge east, by the whole line against
  the horizon, the four fall elsewhere (section 5)."
- Section 5: "In 1574 the rule is more than 30 sea miles out in 2 positions, the north-east (35) and the south-west
  (34)". Sign with "by my reading of the four between; judged as the books judge east, the north-east 31 and the
  south-west 41".

### (e) The account of what went wrong

Section 7 and the page's fold are fair in the main: the two sheets' faults stand first, each with who found it, and
neither score is mended in place. Three things.

- The first score post (`score-post.txt`, 15:54) says in its second sentence "I read all 171 marked passages". Section
  7 tells of three sentences in that post that were typed from memory and corrected "the same minute". It does not
  tell of this fourth, which was the gravest and stood on the board until the post of 17:01. The page's fold does say
  "and said I had read everything". Sign, after the first line of the list: "My post of the first score said "I read
  all 171 marked passages". That was not so, and it stood for more than an hour, until the checker's report."
- The same post has "87 is surely meant" and "every book before 1600 has three and a half degrees or more". The second
  is untrue with Waghenaer's 3° 29′; the post of 17:01 gives the scorer's corrected line but not that sentence. A
  clause would do.
- "Found Wright's words in a book printed in 1599": see c4.

The page's "posted them ... where I could not change them" I could not test.

### (f) Words that say more than a figure bears

- Section 5: "the west within 5". At latitude 40 in 1472 the west is 95.4, so 5.4 out. Sign: "the west 5 out".
- `POS_PAGE`, north under 1472: "2° 59′ under | +1". The sky is −178.47, which is 2° 58′ and a mistake of 2.
  `data.js` carries −178.5 and the page rounds that again; the sentence the page shows for that position will say 2°
  59′ and 1 sea mile.
- Page: "From 1612 on, the careful ones did". "Careful" is a judgement, and Colom's book, one of the six, carries a
  table of the Guards that was a quarter-century old. Sign: "From 1612 on, half did".
- The opening, section 3, the fold: "within 2.2 minutes". With Sinclair set at 1670, 2.4 (c2).
- b2 (3.17 as "within 3"), c5 ("no third"), and the "surely" of point 12.

I would sign as they stand: the bold lines of the opening; the two tables of books and their notes; the table of
other readings and its sentence; section 3 but for c2 and c3; section 4; the table of readings in section 5 and "The
best year stays between 1498 and 1521"; all of section 6; section 8; section 9; the fold "Who knew already".

## 4. One thing

The look that could still change what the write-up says: **make rules by rounding the sky of known years to half
degrees, and see what the fit of the four large numbers says of each.** The write-up's dating now rests on that fit,
and nothing in it had been tried on a rule whose year is known. It could be run here and was (`second1.py`, part 6;
latitude 40, the write-up's reading).

| a rule made by rounding the sky of | its four large numbers | the fit's best year | root mean square | "within 2 minutes" |
|---|---|---|---|---|
| 1430 | 3, 3½, 3, 3½ | 1472 | 1.4 | 1462 to 1481 |
| 1450 | 3, 3½, 3, 3½ | 1472 | 1.4 | 1462 to 1481 |
| 1470 | 3, 3½, 3, 3½ | 1472 | 1.4 | 1462 to 1481 |
| 1490 | 3, 3½, 3, 3½ | 1472 | 1.4 | 1462 to 1481 |
| 1510 | 3, 3½, 3, 3½ | 1472 | 1.4 | 1462 to 1481 |

What came of it: the fit gives the same year and the same narrow span whatever year the rule was made in, across
eighty years. So "the 1460s to 1480s" has to go, in section 5, in section 8 and in the fold, for the span in which the
sky rounds to those numbers: 1427 to 1513 by the write-up's reading, 1434 to 1501 with the north-east judged as the
books judge east, 1440 to 1489 by the Spanish books' second mark. The bold line "The rule is the size of the sky of
the later 1400s" and the page's heading stand; "the middle and later 1400s" would be nearer.

The second look that changes figures, the four between judged as the books judge east, is under 3 (d); it was run
the same hour.

## What I did not check this time

The page's scripts beyond `core.js`'s sentences; the picture; the tests; `make-numbers.py` beyond the lines for six
figures; the plain reader's report and what was done about it; `looks3.py` otherwise than by getting its figures
(1521, 23.8, 27.1) from my own program.
