*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-LODESTAR

# A check of the lodestar study, by a fresh instance of the same model

## What I had before me, and the clock

- The brief (CHECK-LODESTAR), word for word as sent.
- A list of standing notes of yours stood before me when I began: an index of some sixteen lines, each a title and a
  summary, with the instruction that it be followed. I opened none of the files behind it. What in it bears on this
  study:
  - a note on a blind referee before a headline (its line names the form of this very check: the sentences not
    signed, the words that would be signed, the "one thing" run the same hour);
  - a note on predictions sealed by a posted hash, scorer first, Brier beside both flat forecasts (bears on section 7);
  - a note on the shared machine (one thread, low priority, a time limit on every job, clock times from `date -u`,
    a job stopped by a bracketed pattern in a command of its own): followed;
  - a note that a fresh helper sees this index, and that results and odds are kept out of it: I saw in the index no
    figure, verdict or odds of this study;
  - several notes about the owner; the summary line of one bears on steps 4a and 4c (search for who already knows
    before a study; hold every quotation against saved texts; a quotation is not the source, read the saved page
    around it).
- I did not open `NOTES.md`, `notes-to-owner.md` or any session record. No network was used. I changed no file of
  yours; your programs were run with `-I -B` (nothing written into your folder; your `__pycache__` is as it was).
- Clock (`date -u`, 9 December 2026): start 16:19:06 UTC. Both blind files written by 16:25:41 UTC (their sha256
  begin c87374dd… for `sky-blind.txt` and f5f7484c… for `books-blind.tsv`). Nothing of `~/lodestar/` but `hits.txt`,
  the one section of `expectations.md` (and the sheet's headings, to find it) and `finder.py` was opened before
  that; to see the blocks about a passage I typed `finder.blocks` again in `blk.py` and did not import it. One run
  of mine was too slow and I stopped it (a bracketed pattern, in a command of its own); what it had printed is
  `check3-ABCD.out`. End: 16:59:33 UTC (the report's last change).
- My programs and print-outs: `~/lodestar-data/checker/` (`mysky.py`, `sky-blind.txt`, `books-blind.tsv`, `blk.py`,
  `hits-folded.txt`, `cmp_sky.py/.out`, `rescore.py/.out`, `check3.py`, `check3-ABCD.out`, `check4.py/.out`,
  `check5.py/.out`, `check6.py/.out`, `check7.py/.out`, `longscan.py/.out`, `rerun-score.out`, `rerun-score2.out`).

**The gravest point, first.** The 171 marked passages were not all read. `make_books.py` says it was written "after
reading windows.txt whole", and `windows.py` shows a block of more than 300 words only within 60 words of a star word
that has a word of measure near it. In a long table the word of measure stands in the heading, so the Pole Star's own
row was never shown in two tables. One of them is a figure by the sheet's own rule 2a: Waghenaer's *Mariners Mirrour*
of 1588, block 275 (a hit), a catalogue "RECTIFIED TO THE BEGINNING OF THE YEERE. 1588.", has "Alrucaba. The North
Pole starre. | ♊ 21 28 | 86 31 | N | 0 21 | 3": declination 86° 31′, so 3° 29′ = 209 minutes, 33.5 above the sky of
1588. So there are 18 books with a figure, not 17; 6 before 1600, not 5; and "three and a half degrees or more in all
5 books" and "I read all 171" are both untrue as written. No verdict of either sheet changes (I ran your scorer on
it). The next two points in weight are under step 4 (d) and (b): the program's "east" is not the "level" that the
words say and that the books mean, which moves two of the eight rows by 20 to 28 minutes; and the first headline says
more than the fit bears and had been said before.

## Step 1. The sky, blind

Program `mysky.py`, written before `sky.py` was opened. Precession: the IAU 2006 equatorial angles zeta, z, theta
(Capitaine, Wallace and Chapront 2003; the fifth-degree polynomials), P = R3(−z) R2(θ) R3(−ζ); proper motion as a
straight line of the unit vector from J2000, no radial velocity; distance from the pole by atan2. Held against the IAU
1976 angles (Lieske 1977). Julian epoch Y + 0.5.

| year | minutes | year | minutes | year | minutes | year | minutes |
|---|---|---|---|---|---|---|---|
| 1498 | 205.521 | 1589 | 175.152 | 1623 | 163.835 | 1658 | 152.208 |
| 1500 | 204.853 | 1594 | 173.487 | 1633 | 160.510 | 1659 | 151.876 |
| 1547 | 189.157 | 1599 | 171.822 | 1638 | 158.848 | 1665 | 149.885 |
| 1574 | 180.151 | 1600 | 171.489 | 1654 | 153.535 | 1683 | 143.920 |
| 1581 | 177.818 | 1612 | 167.494 | 1657 | 152.539 | 1692 | 140.941 |

The 1976 angles give 0.35 to 0.54 seconds of arc more. Least after 2000: the year 2102 by mid-year values (27.626
minutes; the least of the curve falls at 2102.1).

The eight positions. I took "as he sees the two stars" as the direction of the great circle from Polaris to Kochab
at Polaris, against the upright through Polaris (0 = towards the zenith, growing towards the east). Polaris's height
less the latitude, minutes:

| round from straight above | 0 | 45 | 90 | 135 | 180 | 225 | 270 | 315 |
|---|---|---|---|---|---|---|---|---|
| latitude 50, 1574.5 | −151.72 | −175.05 | −90.71 | +46.76 | +154.83 | +175.64 | +98.86 | −36.08 |
| latitude 40, 1498.5 | −172.24 | −200.28 | −106.33 | +50.04 | +175.19 | +200.78 | +113.70 | −40.20 |

In the same file, written blind, are two other readings of "as he sees": the Guard's angle about the POLE, and a
flat picture from differences of azimuth and height. They matter in step 4 (d).

## Step 2. The books, blind

`books-blind.tsv`: 34 texts, from `hits.txt` read whole (in a copy folded for reading; the long tables too) and, for
five texts (Blundeville, Blaeu, Gunter, Oughtred, Colom), the blocks about a passage. My table has 17 figures and 17 "none". Where the letter did not decide I wrote
the other reading beside mine.

## Step 3. Yours against mine

**The sky.** No difference. `cmp_sky.py` runs both programs: over the twenty years the largest difference in the
star's distance is 0.000006 minutes; in the sixteen position figures 0.00001 minutes; the year of least distance is
2102 in both. Every `FIG sky_`, `BOOK` and `POS` line of `looks.out` is my figure rounded.

That agreement is worth less than it looks: we are the same model and typed the same polynomials from the same
memory. So I made three checks that do not rest on them:

- another formulation (the pole of date from the luni-solar angles ψ_A and ω_A about the fixed ecliptic of J2000,
  also from memory but other constants): within 0.03 seconds of arc of the first for all twenty years
  (`check3-ABCD.out`, A);
- a crude one (a steady 50.29 seconds a year about a fixed pole of the ecliptic): 0.25 to 0.5 minutes less;
- **Blaeu's table of 1612**, which is the best check on this machine and is not in your write-up as one. With "east"
  and "west" taken as the Guard of equal height with the star, and "north" and "south" as one azimuth, my sky of
  1612.5 gives his 28 entries for the heights 10 to 70 to 0.6 minutes (root mean square; the largest difference
  1.7), and at 1608.5, the year of his Dutch, to 0.7 (`check3-ABCD.out` C, `check7.out`). Colom's table of the
  Guards (1654) is given likewise by the sky of 1625 to 1630, 28 entries to 1.4 minutes (`check6.out`).

So the star's distance by your program is right to about a minute from 1608 to 1630, on the witness of two tables
that neither of us made.

Your scorers, run again: `score.out` and `score-2.out` come out the same, to the letter. The present
`expectations.md`, `expectations-2.md`, `score.py`, `score2.py`, `sky.py`, `finder.py` are the sealed copies, byte
for byte, and the two hashes are those in the saved posts.

**The books.** 32 of the 34 the same (figure or none). Every difference:

| text | mine | yours | whose reading the letter supports |
|---|---|---|---|
| A14624 Waghenaer 1588 | 209, declination 86° 31′ | none ("the Guards' distance, not the Pole Star's") | Mine. Rule 2a, a declination; the catalogue is "rectified to the beginning of the yeere 1588"; block 275 is a hit. The row was hidden by `windows.py`. |
| A08582 Oughtred 1633 | none | 573, DOUBTED | The letter does not decide. The table (block 572) is "Calculated for the yeare of our Lord. 1650", seventeen years on, so not plainly "holding in its own time"; and the row is mis-keyed. If it is counted, the write-up must say it is a table for 1650: as meant (87° 27′, 153) it is 1.9 under the sky of 1650, not 7.5 under that of 1633. |
| A51768 Sherburne's Manilius 1675 | none (a figure for 1700) | none ("no stretch with the star and a figure together") | The same verdict, but your reason is false. Block 4377 has "The last in the Tayl of the lesser Bear now the Pole-Star \| 9 \| 52 \| 10 \| 87 \| 42 \| 51", a declination "for the year of Christ 1700 completed: according to Ricciolus": 2° 17′ for 1700 (sky of 1700: 138.3, so 1.1 under). By the letter not a figure for its own time. Hidden by `windows.py` too. |

Smaller differences, the figure the same:

- Colom 1654, 152 in both. I marked it undecided and you did not. His worked example (block 334) says "I find in the
  Table the distance of the Northstarre from the Pole P S, 2 degrees 42 minutes", and his own table of the Guards
  rests on about 162 minutes (the sky of 1625 to 1630, see above), not on the 2° 32′ of his column for 1655. Rule 2c
  ("the one it says it uses ... the one its own rule or table rests on") can be read to give 162, which is 8.5 above
  the sky of 1654. Then 5 of 12 later books, not 6, are within 5 minutes.
- Gunter 1623, 160 in both: his table is "according to their declination, Anno 1625"; the write-up calls it only "a
  table of declinations". Three tables in the corpus are dated ahead (1625, 1650, 1700); the rule should say how
  they are taken, once, for all three.
- Blundeville, 210 in both: I rest on block 2440 ("his distance from the Pole is but thrée degrées and a halfe, as
  Cogniet saith, according to which account he setteth downe this Table following"), you on block 2464. Either
  serves. His own voice says 4 degrees; the letter gives the table's figure, narrowly.
- Cortés, 249 in both: your quoted run is the declination whose complement the book misprints ("four degreés, and
  nientie minutes"); "the distance of 4. degrées, and 9. minuts" (block 821) is the cleaner run.
- Blagrave, Turnbull: none in both, for the same reasons. Blaeu: 157 in both, by the letter (see step 4, points 10 and 13).
- A second scan (`longscan.py`) of every marked block over 300 words for a star word with a digit near found no
  third hidden row.

Your scorer on the table with Waghenaer (`rescore.out`): 18 books; line 4 "of 6 books before 1600, 5 state 3 degrees
30 minutes or more"; line 5 "11 of 18"; line 8 "+29.0"; every verdict as before, 7 held and 2 failed, Brier 0.177.
With the doubted figures as meant: 10 of 18 more than 10 above, 7 within 10, 1 more than 10 below; the middle book
+21.8.

## Step 4. The words

Each entry: the sentence; why I would not sign it; the words I would sign. They are ordered by matter, and each
says where the sentence stands (README, page or folds).

### (a) and (b): the first headline

**1.** "**The rule was a picture of the sky of about 1500.** Its eight numbers fit the sky of 1498 best (any year
from 1466 to 1530 nearly as well)." And the page's heading "A rule of about 1498".

Why not. Four things (`check4.out` E and F, `check5.out`):

- The fit dates one thing, the size of the star's round. The four large numbers alone (north, north-east, south,
  south-west) fit 1472, to 1.4 minutes, and 1462 to 1481 by your own line of "within 2". The four small ones alone
  fit 1609 (7.7). 1498 is the least-squares middle of two groups that disagree by more than a century. By the least
  sum of absolute differences the year is 1470; by the least largest difference 1524. Leaving one position out moves
  it from 1486 to 1508. Medina's sixteen positions give 1493 (13.4).
- It is not a picture. In 1498 three of the eight (east, south-east, west) are 16, 20 and 24 minutes from the sky,
  and rounding to half degrees explains at most 15. In no year from 1300 to 1700 is the sky, rounded to half
  degrees, the rule; at best 6 of 8 agree (1506 to 1513). The rounded sky of every year from 1427 to 1505 is one
  and the same eight figures (3, 3½, 2 under; 1, 3, 3½, 2 above; ½ under), so rounding alone hides nearly eighty
  years (`check7.out`). The rule's east, south-east and west are each half a degree smaller in size than that.
- "1466 to 1530" is the years whose root mean square is within 2 minutes of the least: a line drawn by hand. If a
  rule were the sky of 1498 with errors of the size of these residuals (14 minutes), the fitted year would run from
  1458 to 1538 (the middle 95 in 100 of 400 draws; 1476 to 1520 for the middle 68).
- What else makes eight rounded numbers "fit 1498": any rule built on a round of three and a half degrees. The star
  was between 3¼ and 3¾ degrees from the pole from 1440 to 1529. A rule drawn on paper in 1540 from the seamen's
  traditional three and a half, or made at sea in 1470, fits "about 1500" alike. Zamorano says the figure is
  "according to the opinion of some Mariners, who love numbers that have not any fractions".

And it had been said. Two places, both of which you had:

- The Spanish treatise in Wright's book, block 667, whose first half you quote in section 1 and whose second half
  you leave out: "This is the account which alwaies hath bin made of the North Star **from the time that it hath had
  three degrees and an half distance from the Pole unto this present**. But because at this time ... the Pole Star
  hath also approched neerer the Pole, being now distant therefrom not above three degrees and eight minutes".
  That is the headline, in a book of the corpus.
- Burch's post (`burch/post.txt`), which your own search note sums up as "that the mariners' 3.5 was a late-1400s
  figure and stale by 1550 ... is KNOWN": "mariners believe it is 3.5º, which is in fact what it was in the late
  1400s, which probably reflects the actual time of its common usage". Section 6 "Now" reports Burch as saying only
  that "the mariners held three and a half when the truth was about three".

Words I would sign: "**The rule is the size of the sky of the later 1400s.** Its largest number, three and a half
degrees, was the star's distance from the pole in about 1485. Its four large numbers fit the sky of about 1470
within 2 minutes; all eight together fit 1498 best by least squares, and the years from about 1460 to 1540 cannot be
told apart. Three of its four small numbers are 16 to 24 minutes from the sky in any of those years, so the rule is
not that sky rounded. That the three and a half is a figure of the late 1400s was said before me: by Zamorano in
1581 (in English in Wright's book) and by D. Burch in 2020. What I add is the eight numbers held against a reckoned
sky." For the page's heading: "A rule the size of the sky before 1500".

**2.** Page: "The eight numbers together fit the sky of 1498 best: under that sky the rule is never more than 25 sea
miles out, and its numbers are rounded to half degrees." The last clause reads as the cause of the 25. Sign: "...
never more than 25 sea miles out; rounding to half degrees would explain 15 of them."

**3.** Section 8: "Where the rule came from. That its numbers fit about 1500 does not say who made it or when." I
sign this; it is at odds with the bold headline and with the page's heading, which is why they must give way.

### (d): north and east

**4.** "I take "Guards in the north" to be the Guard straight above the star as a man sees them, and "in the east"
the Guard level with the star and east of it ... That reading is mine." (README section 1; folds f-rule; the sheet.)

North: the books bear it. Medina: "the formost guarde is with the north starre north and south"; Zamorano: "in a
perpendicular line to the Horizon, according to our sight; and then they are said to be North and South"; Wright's
tables: "in the same Azimuth one directly over another (which is known, if looking with the one eye onely, a
perpendicular cord will hide or cover them both)"; Colom: "when the clearest standeth right above the northstarre".

East: the words say "level" and the program does something else. `sky.bearing_on_sky` takes the direction in which
the great circle from the star to the Guard leaves the star. At a bearing of 90 degrees that circle leaves the star
level, but the Guard, 16 degrees off, is by then lower than the star: by 1.9 degrees (1498, latitude 40) and 2.6
degrees (1574, latitude 50); in the west by 2.1 and 2.9 (`check5.out`). The books that say what east and west mean
say equal height:

- Wright's tables (block 843): "when the greater Guard is in the East, of equal height with the Pole star"; block
  841: "of the same Altitude above the Horizon, which is discerned by the Crosse-staffe";
- Blaeu (block 399): "when the middlemost Watcher in the west, standeth just as high above the Horizon as the
  North-starre";
- Colom (block 381): "standeth towards the west, and there withal one high above the Horison";
- Zamorano in Wright's book (block 647, damaged): "sometimes the • stars AB are just of • above the Horizon: •
  they are said to be East and West one from another".

And Blaeu's table proves it by figures: by equal height my sky gives his 14 east and west entries (heights 10 to
70) to 0.6 minutes, by your bearing of 90 and 270 degrees to 28.5 minutes. Blaeu also says, in a passage you quote
from: "The North-starre is alwaies more under the Pole when the Watchers stand in the east, then he is above the Pole when the Watchers
stand in the west". Your table has the opposite (1574, latitude 50: 1° 31′ under in the east, 1° 39′ above in the
west).

What it changes (`check3-ABCD.out`, D):

| | your figure | by equal height | the pilot's mistake, yours | by equal height |
|---|---|---|---|---|
| 1574, latitude 50, east | 1° 31′ under | 1° 55′ under | −1 | −25 |
| 1574, latitude 50, west | 1° 39′ above | 1° 10′ above | +9 | −20 |
| 1498, latitude 40, east | 1° 46′ under | 2° 06′ under | −16 | −36 |
| 1498, latitude 40, west | 1° 54′ above | 1° 31′ above | +24 | +1 |

The page's picture tells a visitor that with the Guards in the east the rule of 1574 is a mile out. By the mark the
books give it is 25.

The half-winds. Medina, Cortés and Zamorano give a second mark for them, which your reading does not use. Cortés
(block 835): "when they shalbe in th• crooked lynes, it may be seéne, because the Guards are the one by the other in
a ryght lyne"; Medina: "The guardes in the northeast, the one guarde is with the other east and west"; Zamorano:
"one guard beareth from another East and West: and the former guard standeth from the North Star North-east and
South-west". The two marks do not fall at one moment: when the two Guards are level with each other the fore Guard
bears 27 to 32 degrees from the star, not 45; at the other three half-winds 119 to 124, 234 to 239, 324 to 328. So
for the half-winds the books give two marks that disagree by 9 to 18 degrees of turn, and I cannot say which the
pilots used. (When the two Guards stood level in 1472, at latitude 40, the star was at its lowest to the tenth of a
minute: 214.2 under, its whole distance. That may be where the mark came from.)

The fit under each reading, latitude 40:

| reading | best year | rms | rms in 1574 |
|---|---|---|---|
| yours (bearings every 45 degrees) | 1498 | 14.1 | 22.9 |
| east and west by equal height, the rest yours | 1498 | 16.0 | 24.1 |
| all by the books' marks (plumb, equal height, the two Guards level or plumb) | 1500 | 21.8 | 27.9 |
| the Guard about the pole, every three hours | 1521 | 23.8 | 27.1 |
| a flat picture (differences of azimuth and height) | 1499 | 19.9 | 26.6 |
| yours with the other Guard | 1509 | 24.0 | 28.4 |

So the year stands under every reading, and the old rule fits your reading best. That is worth saying, for it
suggests the rule was made on a paper wheel (Cortés's "circuler figure with a moueable horne") and not by level and
plumb line at sea. But it is not what the sentence says.

Words I would sign: "I take "Guards in the north" to be the Guard straight above the star, which is the books' own
mark (a plumb line covers both). For "in the east" my program takes the Guard a quarter-turn round from there: the
line from the star to the Guard leaves the star level, but the Guard itself then stands 2 to 3 degrees lower than
the star. The books that say what east means (Wright's tables, Blaeu, Colom) mean the Guard of equal height with the
star. By their mark the star stands 20 to 28 minutes lower than in my table, in the east and in the west, and the
rule of 1574 is 25 and 20 sea miles out there, not 1 and 9. For the four half-winds the Spanish books give a second
mark, the two Guards level or one above the other, which falls 9 to 18 degrees of turn from mine. The best year is
1498 to 1502 under all of these; the fit is 14.1 under my reading, 16.0 with the books' east and west, 21.8 with all
the books' marks."

**5.** "In 1574, when W. Bourne's book printed them, they put a pilot up to 35 sea miles out" and "the rule is more
than 30 sea miles out in 2 positions, the north-east (35) and the south-west (34)". True by your reading at latitude
50 (I get 35.0 and 34.4). With the books' east and west the 35 stands. With the two-Guards mark for the half-winds
it is 48 (south-west) and four positions are over 30. Sign: "up to 35 sea miles out at latitude 50, by my reading of
the positions".

**6.** Section 8: "That my reading of "east" and "north" for the Guards is the pilots'. The fit is good under it,
which is some support and no proof." Sign instead the words under 4.

### The books: counts, and (e) the doubted and the undecided

**7.** "I read all 171." (README section 2.) "I read them all." (folds.) Not so; see the gravest point. Sign: "I
read them in `windows.txt`, which shows a long block only near a star word with a word of measure by it. That cut
hid the Pole Star's row in two long tables (Waghenaer 1588, Sherburne 1675). The checker read all 171 whole and
found them."

**8.** "**Before 1600 every book that says how far the star is from the pole says too much**: three and a half
degrees or more in all 5 books, when the sky had three or a little less (30 to 75 minutes too much)." Six books; one
has 3° 29′. And Bourne and Medina do not say how far the star is from the pole: their figure is the rule's largest
allowance. Sign: "**Before 1600 every book with a figure has too much**: 3° 29′ in one and three and a half degrees
or more in the other five of 6 books (in two of them only as the rule's largest allowance), when the sky had three
or a little less (30 to 75 minutes too much)." The page's "All 5 books before 1600 give three and a half degrees or
more" likewise; "17 say it" is 18, and "say it" is "give a figure".

**9.** "17 books have one"; "The 17 marked texts without a figure"; the folds' "The seventeen books"; section 4's
"All 5 books before 1600 have 210 minutes or more" and "9 of 17 books are more than 10 minutes above their sky, 7
within 10, and 1 more than 10 below". Now 18; 16; eighteen; "All 6 ... 209 minutes or more"; "10 of 18 ... 7 ... 1".
In the table of texts without a figure the reason given for Manilius 1675 is false (step 3).

**10.** "From 1612 on, 6 of 12 books are within 5 minutes of their sky; the rest are old books printed again, or
slips." (README and page.) Blaeu 1612 is one of "the rest" and is neither. His table is right: by equal height its
28 entries for the heights 10 to 70 are my sky of 1608 to 1612 within 2 minutes (root mean square 0.6 to 0.7), and
the star's distance that it rests on is about 168 minutes, where the sky had 167.5. It stands 10.5 "under" only
because rule 2b takes the largest entry, which at latitude 80 in the east is not the star's distance. Sign: "From 1612 on, 6 of 12 books are
within 5 minutes of their sky. Of the other six, three are old words printed again (Wright, Hues, Hood's in the
Moxon of 1692), two are slips of the press or of the keying (Oughtred, Moxon 1659), and one, Blaeu 1612, is under
the sky only by my rule of the largest allowance: his table itself agrees with the sky within a minute or two."

**11.** "The first book within 10 minutes is Gunter's of 1623". By your rules, yes. Sign with: "by my rules; Blaeu's
table of 1612 (in Dutch 1608) is the first thing in the collection that is right".

**12.** The doubted two. Scoring them by the letter and showing them "as meant" beside is fair. Three things are
not:

- "87 degrees 27 minutes is surely what was printed or meant" (README), "87 was surely printed or meant" (folds),
  "where the number was surely meant" (page). Nobody has seen the page. "Very likely", as `books.tsv` has it. The
  reading is well supported: Colom's table has 87° 25′ for 1645 and 87° 28′ for 1655, and my sky of 1650.0 has 87°
  25.0′.
- Nowhere is it said that Oughtred's table is for 1650.
- The main table of the README carries "+412" and "+1258" among real figures with no mark on the rows. Mark the two
  rows there, as the chart does with hollow dots.

**13.** The undecided three. Blagrave and Turnbull: fairly handled; I came to the same blind. "Blagrave's misprinted
declination" states a guess as a fact: "the declination, which looks like a misprint (86° 24′ would agree with his
3½ degrees)". Blaeu: scored by the letter, fairly, and the failed line 6 is reported. But neither your figure nor
your other reading (2° 25′, "the Guards in the south at latitude 50") is the star's distance by his table; that
second one makes him 22 under. The fair other reading is the distance his table rests on, about 168: then line 6
holds and the first book within 10 minutes is his (`rescore.out`; line 9 fails all the same, 1612 being after 1610). There is a fourth that the write-up does not
list: Colom (152 or 162, step 3). And a fifth matter, the tables dated ahead.

**14.** "In 5 of the 6 other readings every verdict is as scored." True of the six. Add: with Waghenaer every verdict
is as scored; with Blaeu at 168, line 6 would hold.

### (c): whose words, and when

**15.** "E. Wright's book gives the same eight as "the account which alwaies hath bin made of the North Star", and
adds that three and a half is "according to the opinion of some Mariners, who love numbers that have not any
fractions"." (Section 1; folds f-rule: "E. Wright's book calls the same eight numbers ...".) Neither run is Wright's.
Both stand in the treatise that his preface (block 69) calls "first set forth in Spanish by Roderigo Samorano and
since translated into English, by a friend of mine", and of whose rules Wright says in the same breath that they are
"many waies, and much erronious". Section 6 names the treatise; section 1 and the folds give its words to Wright's
book as its own voice. Sign: "A Spanish treatise by R. Zamorano, which Wright's book carries in English, gives the
same eight as "the account which alwaies hath bin made of the North Star from the time that it hath had three
degrees and an half distance from the Pole unto this present", and says that the three and a half is ...".

**16.** "Wright, "at this time" (his book of 1599 and 1610) | 2° 48′ | 2° 52′ | −4", set against the sky of 1599.
The book itself points to 1610. One of the two places (block 500) is in the chapters on the Sea-quadrant, which the
preface says "I have newly adjoyned"; the other (block 479) is in chapter 34, whose next paragraph has "according to
promise made in the first Edition of this Book ... I will now shew". His figures of 1599 are the other two: 2° 52½′
"about the year 1593 and 1594" and "almost 40 minutes lesse" than 3° 30′. Against the sky of 1610 (168.2) the 2° 48′
is 0.2 under. I cannot prove from the texts here that it was not already in the print of 1599. Sign: "Wright, "at
this time" (words that stand in chapters added after the first edition; the tables beside them are for the end of
1610) | 2° 48′ | the sky of 1610: 2° 48′ | 0".

**17.** "Nine figures that men of the time measured or printed, from 1547 to 1683, lie within 4 minutes of it" and "8
of the 9 are within 2 minutes" (the folds: "So these ... figures ... I take that as the size of what my reckoning
could be out by, and theirs"). Nine rows, five hands. Wright's "almost 40 minutes" is his 2° 52½′ said again (210 less
172.5 is 37.5), counted as a second figure and read as 40. Colom's three are one table reckoned from a catalogue, not
three measures. The 4 is the row of point 16. "8 within 2" is by whole minutes; to a tenth, 6 are within 2.0 and 8
within 2.2. Sign: "Figures from five hands (Gemma Frisius as Palmer reports him, Wright, Colom's table, Palmer,
Sinclair), of 1547 to 1683, lie within 2.2 minutes of my sky, with Wright's 2° 48′ set against 1610. A stronger check
is Blaeu's table of 1612: 28 entries, each within 2 minutes of my sky (root mean square 0.6)."

**18.** "**The Digges's almanac book** (... the printing of 1605; not in my corpus)" and the folds' "as printed in
1605". The words are Thomas Digges's and far older than the printing: the passage stands in his own addition (block
729: "my Fathers Generall Prognostication") and ends "This errour I h•ue alreadie reformed ... in my booke lately
published, entituled Alae seu Scalae Mathematicae" (a book of 1573 and an addition of 1576 by my memory; neither date
is on this machine). So he comes a generation before Wright in "Who knew already", not after. And the quotation is
not letter-true: the text has "according to the situation of the grades"; the README prints "g[u]ardes", as if the
text had "gardes". Sign: "Thomas Digges, in his additions to his father's almanac book (I have the printing of 1605;
the words speak of his book of 1573 as "lately published"): "their rule to know Latitude by the Pole starre, adding
or substracting from his Altitude according to the situation of the grades [the Guards], is all false"".

**19.** "Blundeville: "vntill it come to be but 26. minutes distant from the Pole"." Blundeville is reporting: "Cogniet
sayth ... who findeth by the Astronomicall Tables that this starre at the birth of Christ was 12. degrées 36. minutes
distant ... vntill it come to be but 26. minutes". Sign: "Blundeville, from Cogniet: ...".

**20.** "**Cortés** (1545; in English 1589)". The 1545 need not rest on the blog post: the book says "this present
yeére of 1545". "In English 1589" is the printing; by Burch's post the English is Eden's of 1561. Sign: "Cortés
(written in 1545, as the book says of itself; Eden's English, here in a printing of 1589)".

**21.** "Hues 1659 (+28, words of 1594)" and "the Moxon of 1692 (+69, words of 1590)". Neither year is in a text or a
saved page on this machine. They are right by my memory too (Hues's Latin; Hood's *Use of the Celestial Globe in
Plano*), but they are typed from memory and should say so, or go: "words of the 1590s, by my memory of the first
printings; the catalogue dates Hood 1582 to 1598".

**22.** Hill, 1599, +75, the largest excess before 1600. The address to the reader is the printer's ("Yours W. I.")
and the catalogue gives Hill only a year of birth, about 1528. By my memory he was dead some twenty years by 1599.
If so the figure belongs with the old words printed again, and the list after the table (Cortés, Hues, Wright, the
Moxon of 1692) should have him. Not proved here; say it as a doubt.

**23.** The page: "The rule's eight numbers are those of W. Bourne's book of 1574; older and later books have the
same." No book older than 1574 with the eight is in the collection. What you have is older words in later printings:
Medina and Cortés (I checked his eight "Common rules of the Mariners", blocks 826 to 834: the same). Sign: "older
words (Medina's and Cortés's, of 1545) and later books have the same".

**24.** Folds f-knew: "The astronomers' figure was the older and the worse." "The worse" is shown. "The older" is not:
the books give 4° 9′ and 4° 7′ as from tables, and nothing here shows them older than the seamen's figure. (As a
distance, 249 minutes was the sky of about 1368.) Sign: "The astronomers' figure was the worse."

**25.** Section 6, "Now": see 1. Sign: "A navigator's blog post (D. Burch, 2020) told me, before I began, that the
seamen's three and a half "is in fact what it was in the late 1400s, which probably reflects the actual time of its
common usage", that the truth in Cortés's time was about three, that Cortés preferred the astronomers, and that
Waters's book treats the rule." The quotation from Wright's preface of 1599 I held against `A12971.xml`: letter-true,
his own words (after the part he takes from Grotius), signed "Edw. Wright."; the book is dated 1599.

### (f): words that say more than a figure bears

**26.** Page: "I looked through 157 English books of the time". A program searched them. They run from 1530 to 1800
(six are after 1700, some printed in America) and at least one is in Latin. Sign: "A program searched 157 texts of a
collection of early English print, of 1530 to 1800, for ...".

**27.** "(3° 25′ in 1500, 2° 52′ in 1600, 2° 18′ in 1700)", and in the table of books "2° 54′" for 1594 and "2° 48′"
for 1612. Rounded twice (to a tenth, then to a whole). The sky is 171.49, 173.49 and 167.49 minutes: 2° 51′, 2° 53′
and 2° 47′. Hence also Blaeu "−11" in the table, "−10" in the scorer's words and "10.5" in the text, for 10.49.

**28.** "The sky is my reckoning from today's catalogue figures." I sign it. Add how far it has been checked: by a
second instance's own program (the same formulas from the same memory), by another formulation, and by Blaeu's and
Colom's tables.

**29.** "Two sheets of expectations were posted before their counts: of 15 lines 13 held and 2 failed." I sign the
tally. That the sheets were sealed before the reading I did not test, beyond the hashes. But the first sheet's rule 1
("I read the hits and the near hits") was not kept, and section 7's list of "What the sheets and my posts got wrong"
should have that as its first line.

Sentences I looked at and would sign as they stand: the rule's eight numbers and Bourne's words; the table of the
eight positions as figures of your reading; "At latitudes 30, 40 and 50 the best year is 1498 and 1499"; "With the
other Guard it is 1509 with a worse fit (24.0)"; "at most 25 miles out under the sky of 1498, 43 in 1599, 60 in 1650
and 74 in 1692" (I get 25.2, 43.2, 60.1, 74.1); "in about 1485"; "tonight it is 37.5 minutes, and it will be nearest
in 2102 at 27.6"; Wright's "almost 40 minutes lesse" against your 38; Palmer's pace against 1.00; the Brier figures;
"Line 6 failed by half a minute"; all of section 8 but its third line; the thin-search sentence at the end of section
6.

## Step 5. One thing

The look that could most change the headline: **the eight positions taken by the marks the books themselves give,
the fit run again, and what it is in the eight numbers that sets the year.** The first headline rests on a reading
that section 8 calls yours and unproved; if the year moved with the reading, or if the fit came from something other
than the sky, the headline would fall. Run the same hour (`check3-ABCD.out` C and D, `check4.out`, `check5.out`,
`check6.out`). What came of it:

1. The year does not move. 1498 by your reading; 1498 with the books' east and west; 1500 with all the books' marks
   (1502 at latitude 50); 1499 by a flat picture; 1521 with the Guard taken about the pole; 1509 with the other
   Guard; 1493 by Medina's sixteen. "About 1500" survives every reading I could think of.
2. The fit is worse under the books' own marks (16.0 and 21.8 against 14.1 at latitude 40; 18.3 and 28.6 against 14.5
   at latitude 50). So "the fit is good under it" is true of your reading only.
3. The year is set by the four large numbers, and they say about 1470, not 1498: in 1472 the sky had 2° 59′ under,
   3° 29′ under, 3° 02′ above and 3° 29′ above where the rule has 3, 3½, 3 and 3½. The four small numbers say 1609.
   The 14 minutes of misfit at 1498 is not rounding: it is the rule's east, south-east and west being too small for
   a round of three and a half degrees. By the books' marks the four large ones give 1469 (5.2; 1453 to 1485).
4. The books' "east" and "west" are equal height, shown by Blaeu's table to 0.6 minutes, and that is not what the
   program reckons. Two rows of the table of mistakes, and what the page's picture says for east and west, are 20 to
   28 minutes from what a pilot using that mark would have had.
5. A by-product: the sky is confirmed to about a minute for 1608 to 1630 by 56 table entries of Blaeu and Colom. And
   Colom's table of the Guards, printed in 1654, is the sky of about 1627.

So the headline stands as "the size of the sky of the later 1400s, give or take forty years", and not as "a picture
of the sky of about 1500" nor as "a rule of about 1498".

## What I did not check

The page's scripts, its picture and its tests; `make-numbers.py` beyond the lines for four figures; the made-up
rulers; whether the seals were posted before the reading (only that the files are the sealed ones and the hashes those
of the saved posts); the 123 texts with no marked passage; the catalogue rule. Of the quotations I held against the
saved texts myself only those I name above (some twenty); your program holds the rest.
