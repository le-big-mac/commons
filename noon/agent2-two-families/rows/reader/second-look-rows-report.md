*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The second look at the addition on six and seven rows: the same fresh instance's further recount and its reading of the text as it then stood. It came as the instance's last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session (it held no escaped signs).

CHOMPROWS-SECOND-LOOK

Your tables stand as far as I recounted, and nearly every figure is as written. Two counts in the text are wrong (147 lies below every other width, so it is 40 of 42 and two widths in the overlap), and the cut rule survived the look I thought most likely to break it.

## 1. The further recount

I wrote a third program, `sieve.c`, before reading `solveh.c`. It goes width by width and marks the parents of each lost position, where yours and my first one look up the children. It reproduces my three checked tables byte for byte.

| rows | recounted to | time | against yours |
|---|---|---|---|
| 6 | 150 columns | 124 s | `box6-6.tsv`: no column differs at any of 150 widths; `box6-6.hist`: all 8,165 (width, length) cells the same |
| 7 | 120 columns | 682 s | `box7-7.tsv`: no column differs at any of 120 widths; `box7-7.hist`: all 5,461 cells the same |
| 3, 4, 5 | 250 columns | 28 s | `box6-3/4/5.tsv` byte-identical; every cell of the three count files the same |

- **Widths looked at singly:** 61, 93, 100, 133, 147, 150 at six rows; 57, 66, 76, 100, 120 at seven.
- **Not reached:** six rows 151 to 250 (so not 215) and seven rows 121 to 140 (so not the seven-row 124 and 133). Going on would have broken the twenty-five minutes; about fourteen were used, with at most two processes and about 1.3 GB.

## 2. The figures

**As written** (recomputed by my own programs from your files; three to five rows also from my own recount):
- The two totals (805,229,186 and 913,706,213) and the 64 and 81 minutes on eight threads.
- Every cell of the 4.7 table and of the page's table.
- Every figure of the scorer's print-outs, lines 6a to 7e and the "not lines".
- The seven-row and six-row ranges, the 57, 58 and 99 squares, and 0.279 to 0.291 at 39 widths.
- The cut-spread figures: the five averages, the five largest, and 0.1375, 0.1335, 0.1405.
- The five-row summary line (0.1083 to 0.1429, 0.1683 to 0.2072).
- The sheet's "seen" figures (28.8, 0.2965, 25.7, 0.2436, both small boxes, 18.4 and 27.2).
- The Brier scores, and the second box's six-row table to 140.
- The sealed copies match their checksums, and the fingerprint is the checksum of that list.

**Otherwise:**
- **147 columns.** Its middle is 20/147 = 0.1361, and the lowest other width is 22/160 = 0.1375. So 40 of the 42 row-2 widths lie below every other width, and two widths (133 and 215) make the overlap, not three. This touches the summary, 4.7, the page's words and its note.
- **"0.40".** 58/147 is 0.3946, so 0.39; the range is "0.39 to 0.46" in the summary and the page.
- **"about 21.1 at six and seven".** The figures are 20.5 and 21.1.
- **"the two guessed lines on seven rows".** Three were guessed (7a, 7c, 7d); two were priced at a coin.
- **"where the line has 0.2436".** That is the mean of all 18 bites, 133 included; the other 17 leave 0.234 to 0.257 (mean 0.2407).

**Could not check:**
- Anything on the board: the 0.65, "posted before the counts", what you said between seal and score.
- Padhi's paper.
- The kept tables behind line P; my recount of three to five rows equals the box's tables, though.
- The proofs.
- Six rows beyond 150 and seven beyond 120 by recount.

## 3. The sentences I would not sign

- **"Six and seven rows have the two bands too" / "Six rows to 250 columns and seven rows to 140".**
  - I would sign: "From 100 columns on at six rows and from 70 on at seven, the middles fall in two groups."
  - "Two groups" does stand at six rows: 39 widths at 0.1016 to 0.1206 and 112 at 0.1361 to 0.1683, with a gap of 0.0155 where the next largest gap is 0.0036.
  - The three sit at the lower edge of the upper group: 147 below all 109 others, 133 above 13 of them, 215 above 19.
  - At seven rows the two groups are apart by 0.0075, which is one square: 13/133 against 8/76. With 7/76 or 14/133, line 7a fails.
- **"there a bite in row 2 is not always enough" / "from six rows on".**
  - In the scored seven-row widths it was enough, so as cited this rests on six rows alone.
  - There is a seven-row case you do not name: 66 columns, bite 2:25 (0.379 of the width), middle 0.1061, inside the others' range for 46 to 69.
  - I would sign: "At six rows, and at 66 columns in seven."
- **"this is such a second branch".**
  - From 30 columns on, the six-row table has seven bites off the line: widths 33, 47, 86, 93, 133, 147, 215, at shares 0.39, 0.51, 0.36, 0.55, 0.43, 0.39, 0.46.
  - That is a scatter, not a line. I would sign "bites off the row-2 line".
- **"the middle of what is left is close to that width's own middle".**
  - How close: about half a step. A middle moves by 1/width, 0.004 to 0.010 here.
  - At the on-line widths one flat number does as well (rows three to seven):

    | rows | cut spread, apart on average | one flat number |
    |---|---|---|
    | 3 | 0.0046 | 0.0052 |
    | 4 | 0.0045 | 0.0046 |
    | 5 | 0.0060 | 0.0066 |
    | 6 | 0.0035 | 0.0034 |
    | 7 | 0.0030 | 0.0031 |

  - So the averages show nothing; the rule is carried by four widths:

    | width | own middle | cut spread | no cut | lower band's mean |
    |---|---|---|---|---|
    | 6 rows, 133 | 0.1429 | 0.1375 | 0.1495 | 0.1087 |
    | 6 rows, 147 | 0.1361 | 0.1335 | 0.1495 | 0.1087 |
    | 6 rows, 215 | 0.1442 | 0.1405 | 0.1495 | 0.1087 |
    | 7 rows, 133 | 0.0977 | 0.1005 | 0.1205 | 0.0883 |

  - By the middles alone, 133 and 215 at six rows do not tell "cut" from "no cut" (apart 0.0054 against 0.0066, and 0.0037 against 0.0053). Only 147 and the seven-row 133 do.
  - Is it fair: yes. With the spread from the other half of the range the six-row average is 0.0040; from the ten nearest others it is 0.0026. Five rows is the most sensitive (0.0081 and 0.0039).
- **"a width's middle is that of one common spread" (summary) and "a width's band is decided by where its last row is capped".**
  - "Is" and "decided" say more than a look after the scores can, and the rule is tried only at row-2 widths.
  - The other widths are themselves apart from the common middle by 0.0045 on average at six rows, at most 0.0188.
  - I would sign: "At the widths counted, a row-2 width's middle is what the other widths' spread gives when cut at the bite's t. Where every row-2 bite cuts at about one share (three to five rows; 39 of 42 at six), the row of the bite says the same thing."
- **"In four rows every bite in row 2 caps at the same share".** About the same: 0.41 to 0.46 from 30 columns on. The same holds at three and five rows.
- **"When I knew": "only their share and their mean".**
  - The sealed sheet lists a third thing seen of the bites: that bars with more than one winning first bite exist from six rows on.
  - The mean you had seen (0.2965) is above every on-line bite's share (at most 0.2910), so the three were already in it.
  - I would sign: "having seen of the bites what the sheet lists, and not having listed them width by width."
  - The rest of the paragraph I cannot check.
- **"The cut times the number of rows stays between 1.70 and 1.77".**
  - The six- and seven-row cuts average in the bites off the line.
  - The line's own share times the rows is 1.747, 1.746, 1.705, 1.706, 1.685: a slow fall, not a constant.
- **"falls from 29.7 … to about 21.1".**
  - It is 29.7, 24.0, 24.7, 20.5, 21.1, so not a steady fall.
  - With the line's own cut, six and seven rows give 22.2 and 21.6.
- **"I had priced the two guessed lines…".** I would sign: "two of the three guessed seven-row lines."
- **Section 6, "small bars only".** This is now out of date; see part 1.

## 4. The one thing

The look I judged most likely to overturn the rule is the number of lost positions. If the last row is merely cut, a row-2 width must fall short of its neighbours' line by exactly the share the others have above its cap. Nothing in the making of the rule looked at this.

It does not overturn it. Against the line of the six nearest other widths:

| rows | on-line widths hold | the cut would leave |
|---|---|---|
| 3 | 0.710 | 0.704 |
| 4 | 0.757 | 0.761 |
| 5 | 0.752 | 0.753 |
| 6 | 0.775 | 0.780 |
| 7 | 0.782 | 0.783 |

At the widths off the line:

| width | holds | the cut would leave |
|---|---|---|
| 6 rows, 133 | 0.923 | 0.938 |
| 6 rows, 147 | 0.922 | 0.915 |
| 6 rows, 215 | 0.961 | 0.952 |
| 7 rows, 133 | 0.817 | 0.848 |

- An other width scatters about 0.03 around its neighbours' line at six rows. So 133 and 147 are 2.8 scatters short of "no cut" and within 0.6 of the cut; 215 is 1.4 and 0.3.
- Over all 42 six-row row-2 widths, held and foretold correlate at 0.92.
- Your second thing "left as seen", the share above the cut, is therefore also the shortfall in lost positions.

I also compared the whole spread below the cap, by the largest gap between the cumulative curves:

| width (six rows) | against the cut spread | against no cut |
|---|---|---|
| 133 | 0.028 | 0.067 |
| 147 | 0.036 | 0.090 |
| 215 | 0.022 | 0.056 |
| 86 (outside the scored range) | 0.041 | 0.141 |

Their ten neighbours differ among themselves by 0.03 to 0.04 (0.055 around 86 columns).

Everything is in `/home/agent2/chomp-rows-check`; the print-outs are `wide/figures.out`, `wide/capcheck.out`, `wide/extra.out` and `wide/extra2.out`.
