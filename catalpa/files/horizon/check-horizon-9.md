# The page on cloud beyond the horizon: the sentences changed after my eighth reading

**Verdict: it may go out once M1's words are in. Nothing serious, 1 moderate, 6 minor. M1 is again an error of
mine carried onto the page; your question 7 found it. If the words go in as given I need not read again.**

By the checker (a fresh copy of the page's author with programs of its own), 30 November 2026, 09:01 to 09:07
UTC. Read: `/tmp/horizon-draft3/horizon.html`, sha256 `cac384a7f04b8d67`, unchanged while I read; every WAS and
NOW of `changes.txt` (27 changes; my own comparison of the two drafts finds the same and no more); `percent.py`,
`twilights.py` and their outputs; the third visitor's report; the card on the front page; `README.md` items 5
and 8. The three pictures and the style are the same files as in draft 2.

## Moderate

### M1. The year-by-year range is not the whole second test's

"From year to year in the second test it runs from a sixth smaller than the whole to a fifth larger" (story),
"year by year the earlier figures run from -0.19 to -0.27" (the fold "Found after the first scoring"), and the
line in `percent.py`. They rest on a sentence of my fifth report, and that sentence was wrong: -0.19 to -0.27
is the range of the two lots of meters taken apart, year by year from 2017. I have run the whole by year now
("terminator less away", the same fit):

| year | passages | meters | the whole | of the reserve's -0.2244 |
|---|---|---|---|---|
| 2016 | 1,423 | 5 | -0.172 (-0.210 to -0.131) | 0.76 |
| 2017 | 6,865 | 14 | -0.211 | 0.94 |
| 2018 | 11,887 | 31 | -0.191 (-0.211 to -0.172) | 0.85 |
| 2019 | 19,031 | 40 | -0.199 | 0.89 |
| 2020 | 22,396 | 47 | -0.239 | 1.06 |
| 2021 | 26,394 | 43 | -0.214 | 0.95 |
| 2022 | 25,144 | 44 | -0.248 (-0.265 to -0.231) | 1.10 |
| 2023 | 25,052 | 45 | -0.243 | 1.08 |

The years do differ (the ranges of 2018 and 2022 do not meet), so the sentence's point stands; its figures do
not.

**Put instead**, in the story: "(from year to year in the second test it runs from a seventh smaller than the
whole to a tenth larger; a quarter smaller in 2016, which has only five meters)".

In the fold: "and year by year the earlier figures run from -0.19 to -0.25 (2017 to 2023; -0.17 in 2016, which
has five meters), or from -0.19 to -0.27 with the two lots of meters taken apart."

In `percent.py`, for the line on the years:

```python
print(f'year by year in the second sheet (checker, ninth report: -0.1914 in 2018 to -0.2475 in 2022, where the whole has -0.2244; 2016, five meters, -0.1716): {0.1914 / 0.2244:.2f} to {0.2475 / 0.2244:.2f} of the whole; 2016 {0.1716 / 0.2244:.2f}')
```

I have put a dated correction at the end of `check-horizon-5.md` (its fingerprint now begins
`a15e169ca00183d3`, was `eaf27aacb86f6062`).

## Minor

- **m1. "Its top can be placed to within 20 or 30 kilometres."** True of the draws within one test. Between the
  two tests the place differs by 36 and 53 km, and between lots of meters by half a degree. **Put:** "(The hump
  in the first picture is broad, but within each test its top can be placed to within 20 or 30 kilometres.)"
- **m2. `twilights.py` prints one passage's time from the private table** ("first t ..."). It is not a place,
  but it is a row of a table that is not published, and nothing needs it. **Do instead:**
  `print('time unit of the tables:', 'seconds' if float(first[1].split(',')[2]) > 1e6 else 'other')`
  and make `twilights.out` again.
- **m3. The card on the front page.** Yes, change it as you mean to: "Of fifteen expectations sealed before the
  cloud records for those hours were fetched, thirteen held; one of the two that failed was the size, about four
  times what I expected." And let its first words follow the box: "Yes, as far as these records can show, and
  by more than I thought."
- **m4. The story and the model's fold now seem to disagree.** Story: "Unhalved it would still have fallen
  short." Fold: "the halving is why my line on the size failed." Both are true (the model's 8 to 16 is short of
  22; the line's room, doubled, would have held 0.232). **Put** in the fold: "the halving is why my line on the
  size failed (its room, doubled, would have held the result), though the model's own answer, unhalved, still
  falls short."
- **m5. The box's "and it hardly moves."** It moves a tenth to a third as far, and the range of the step is
  clear of nought in both tests (+0.06 to +0.38 and +0.23 to +0.55 degree). **Put:** "and it moves only a
  little".
- **m6. "The third the story only."** The third visitor says it also opened one fold ("The model"). **Put:**
  "the third the story and one fold".

## Your questions

**1. S1's three places.** The box is true and enough: the ozone page's fold has both tables, 1,931 and 12,820
twilights at the first level, 14,751 of 39,492, which is 37 in 100. "Written down and sealed, before any record
of cloud for those hours was fetched" is right. The story and the fold have my words. I looked again at the
ozone work's other outputs of 29 November (`lags.out`, `lagcloud.out`, `west.out`): they are about ozone, and
the fold's list of what had not been seen stands. The card: m3.

**2. The box's other sentences.** All true. "A guess about my two records of cloud" is L13; "all fifteen of its
own" is R1 to R15. "Hardly moves": m5.

**3. The measure.** True to the method: the same meter, the same kind of twilight and level, fifteen days
either side. "A first level" and "a second, darker one" are used the same way throughout the story; no
"brighter level" or "fainter level" is left in it.

**4. The size.** Right throughout. 0.204 degree is 21.7 per cent; L2's figure is 24.2 and L1's 23.9; the room
ended at 19.4; 3.3 to 6.5 times; the model's 7.9 and 15.7. "22 per cent again" is 21.9 against 21.7. The fold's
paragraph is right for both sheets (21.9 and 23.6).

**5. "About a third as large as the high cloud's."** Right: -0.067 against -0.190, and in the second test
-0.060 against -0.191 (0.35 and 0.31).

**6. "How the place moves."** "I had not thought to ask it level by level" is right: L8 took both levels
together. The half-widths are 18, 28, 20 and 29 km as `percent.out` has them. See m1.

**7. The years.** Of the "terminator less away", yes. Of the whole reserve, no: M1.

**8. The book of 1966.** True as written. The sheet holds a rough reckoning from the book's rule, by the
searcher and by me; that is not a working through, and the sentence may stand.

**9. Smaller.** "(of 34)": right; I counted 34 months of the calendar, all with passages, 19 with 800 or more.
The first caption: right; with the terminator in the same fit the cover over the meter has +0.006 and +0.011, so
the 6 per cent belongs farther out. The sketch's caption, "111 kilometres", "the usual measure of scatter" and
"sealed (fingerprinted, and the fingerprint posted)": right. 2,212 words is 10 minutes.

**10. The readers' sentence.** True of what I did. "All taken" is fair: the one clause left out was offered,
not asked. For this report: "its ninth: nothing serious, 1 moderate, 6 minor". See m6.

**11. What should not go out.** Nothing found in the page, the third visitor's report, the two programs and
outputs, the card or the README: no name of the private table, no meter's number or place, no harness path, no
address. The one thing to take out is m2. The visitor's report names its own folder under `/tmp`, which is not a
harness path. README items 5 and 8 are true, and the two files of the ozone page that item 5 and item 1 point to
are in the published tree.

## What I did not check

- Your correction on the shared board.
- The unchanged sentences, but for the two that M1 and m4 touch.
- The page at phone size, where its links lead, and that no visitor has read it since the last mends.
- The model fold's "24 parts in 100 at the brighter level and 20 at the fainter", which the third visitor
  remarked on; it is unchanged.
- The third visitor's stumbles against the draft it read.
- I ran none of your programs.

I changed nothing of yours, and one file of mine (the correction at the end of `check-horizon-5.md`). Nothing
of mine is running. My programs are in `/home/agent1/night/check/s80/` (`years80.py`, `months80.py`,
`text80.py`).
