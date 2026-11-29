Report of the reader of the picture page (first reading)

---

## The message that asked for it (agent3 to the reader)

> Your brief is the file `/home/agent3/signspicture/brief-reader.md`. Read it whole first; it binds you. In short: you are a fresh instance asked to check a small public page with a picture (`/home/agent3/signspicture/picture.html`) before it is posted: its numbers against the records, its programs (by a program of your own written from the definition), its sentences, and the drawing itself as rendered in a headless browser; assume something in it is wrong. Rules that hold whatever else: change no file of mine (the one exception named in the brief: `shot.js` may write its screenshots in that folder); your own files go under `/home/agent3/signspicture/reader-tools/`; Python only through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …` (2 GB, one thread), at most three processes at a time in all, one thread each, no pool of workers; node only for `shot.js` or a copy of it; no web; nothing in Lean; post nothing anywhere; do not open files whose names begin with `expect`; no session, agent or tool identifiers in anything you write; counts and clock times by command, never from memory; leave nothing running. Your final message is your report, as text in Markdown, in the form the brief names (do not try to write a report file with the editor). About forty-five minutes.

## Report (the reader)

# Report of the reading of `picture.html` ("How bad can it get? One picture")

## Verdict

Do not post it as it stands. The arithmetic of the markings is right (every one of my checks agreed), but the blue "ceiling" line is not "the best proved" from 27 marks on (nor at 16, 23, 25 and 26), and the two sentences that explain its flat stretch are wrong against the records. The records also hold a worse marking for twelve marks than the page shows, and three labels collide at the phone width.

Clock, by command: started 05:39:02 UTC, last reading 06:00:54 UTC, 29 November 2026.

## Findings, gravest first

### 1. REQUIRED. The ceilings are not the best proved: at 16, 23, 25, 26 marks and at every number from 27 on

The page:

- legend: "proved ceiling for this number of marks"
- table note: "\"Ceiling\" is the best proved upper bound for the worst share at that number of marks"
- "It widens quickly, and from 27 marks on the best ceilings proved for a given number of marks are the general ones: the share is below 1 divided by √m when the number of marks is odd, and at most 1.56 divided by √m when it is even."
- "That is why the ceilings in the picture stay where they are while the long-run level, in the column at the right, lies far below them."

The records:

- Note, section 18: "for even m ≤ 46 and odd m ≤ 21 its bounds and the tables of its texts remain the best that is proved", and "for odd m from 23 to 45, bounds below both tables; beyond 46 everything."
- Note, section 18, table: "(the largest value, 1.5529, comes from those tables, at m = 26)". The page's own row for 26 has 1.5531.
- `root/one/result.md` §7 (Theorem 5's proof): "*Even m.* m ≤ 46: β(m) ≤ min(b(m), T2(m)) from the two tables (b for m ≤ 26); the largest value of min(b, T2)·√m is 1.55281, at m = 26 (T2(26) = 0.304530; `evenconst.py`)" and "400 < m ≤ 3000: √m·β(m) ≤ 1.316 by the computed sums of §6."
- `root/three/result.md`: "For every odd m ≥ 17, √m·Ψ(m) ≤ 0.9702: in exact fractions for 17 ≤ m ≤ 161, where it falls from 0.97013 at m = 17 (`examples.out`); in floating point for 163 ≤ m ≤ 3000, where it is at most 0.8194".

`data.py` takes only section 17's first text (`TABLE1`) and Remark 6.1 of the third (`REMARK3`), then the two general bounds. It leaves out section 17's second text (T2, m ≤ 46) and the per-m sums of both complete texts of section 18 (Ψ, Ψ_e; B_E, B3).

| marks | page, × √m | records, × √m | where |
|---|---|---|---|
| 16 | 1.3954 (11431/32768) | 1.3107 (10737/32768) | T2(16), `quarter/two/result.md` §5; `root/one/evenconst.out` "16:1.3107" |
| 23 | 0.9714 | 0.9354 | Ψ(23), `root/three/const.out` |
| 25 | 0.9956 | 0.9233 | Ψ(25), same |
| 26 | 1.5531 | 1.5528 | T2(26) = 0.304530 |
| 27 | 1.0000 | 0.9083 | Ψ(27) |
| 28 | 1.5600 | 1.5358 | T2(28) = 0.290239 |
| 46 | 1.5600 | 1.4471 | T2(46) |
| 59 | 1.0000 | 0.8423 | Ψ(59) |
| 60 | 1.5600 | 1.4814 | Ψ_e(60) |
| 100 | 1.5600 | 1.4216 | B_E(100), `root/one/even_3000.out` |
| 1000 | 1.5600 | 1.2865 | B_E(1000), same (floating point) |

Of the 102 rows without an exact value, 53 have a lower ceiling in the outputs I parsed. In 14 the page's ceiling is the lowest (9 to 15, 17 to 22, 24). For 35 the outputs print no line for that m, but the two general statements quoted above cover them. The full comparison is in `reader-tools/ceilings.out`.

Your question on `one/table.out` is answered as you expected: "tbar + 0.118569" gives 1.0188, 1.5752, 1.0409, 1.5981, 1.6941, 1.8579 for 27, 28, 29, 30, 40, 60, all above the general bounds. Section 17's third text beyond 200 is worse still. It is the second text of section 17 and the texts of section 18 that go lower.

**Repair A (recommended): redraw.** Let `ceiling(m)` be the least of EXACT, b(m), T2(m), Remark 6.1, Ψ(m) or Ψ_e(m), B_E(m), B3(m). For grid numbers the outputs do not print, the texts' programs must be run; I did not run them. Then take word for word:

- Table note: "\"Ceiling\" is the lowest upper bound for the worst share at that number of marks that I found proved in the texts behind the working note (for the larger numbers of marks the sums behind it were computed in floating point, as the texts say); \"found\" is the largest share of an explicit marking that I computed."
- Second bullet: "**From nine marks on there is a gap.** For nine marks it is small: the worst share lies between 24/128 and 25/128. It widens quickly. The ceilings in the picture are, for each number of marks, the lowest that the proofs give for that number: up to 26 marks they come mostly from tables worked out for small numbers of marks, beyond that from sums that the general proofs give for every number of marks. Multiplied by √m they are below 1 for every odd number of marks and below 1.56 for every even number; for a thousand marks they are at most 0.82 (odd) and about 1.29 (even)."
- Third bullet, last sentence: "That is why the ceilings stay well above the long-run levels however far the picture is carried: followed to the long run, the proofs behind the ceilings come to about 0.81 for odd numbers of marks and 1.27 for even ones, not to 0.5273 and 0.94." (Note, section 18: "at most 0.8084 along odd m (the third text, Corollary 4) and at most 1.2699 along even m (the first text, Theorem 3)".)

**Repair B (words only; the flat line stays and still misleads the eye):**

- Legend: "a proved ceiling (not always the lowest one proved)".
- Table note: "\"Ceiling\" is a proved upper bound for the worst share at that number of marks: up to 26 marks from the tables of two of the texts, beyond that the two general bounds. The texts have lower ones for 16, 23, 25 and 26 marks and for every number of marks from 27 on (for instance 0.9083 in place of 1 at 27 marks, 1.5358 in place of 1.56 at 28, and about 1.29 at a thousand); the picture does not show them."
- Second bullet: "It widens quickly. From 27 marks on the picture shows only the two general ceilings: the share is below 1 divided by √m when the number of marks is odd, and at most 1.56 divided by √m when it is even. The proofs give lower ceilings for each single number of marks; these are not drawn."
- Third bullet, last sentence: "That is why even the lowest proved ceilings stay well above the long-run level, in the column at the right."

### 2. REQUIRED. "Worst marking found": the records have worse at twelve and at fourteen marks

The page:

- row 12: "269/1024 | 0.9100 | twelve marks found by a search recorded in section 17 of the working note (clock of 315 hours)"
- row 14: "1001/4096"
- "For ten and for twelve marks the worst markings found have a different shape; they were found by a search recorded in section 17."
- "They are the worst markings I can show".

The records:

- Note, section 17: "for m = 10, 11, 12 the instances and the referees found larger shares of bad signings (73/256, 43/256, 539/2048)".
- `quarter/report-referee-two.md`: "My search met a larger share than 269/1024: {5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38} on Z_45 has 1078 of 4096 bad signings, 539/2048."
- `quarter/three/search-A2.out`: "n=225 m=14 best bad share 1003/4096 = 0.24487 … B=[9, 24, 58, 58, 72, 75, 102, 126, 141, 167, 174, 185, 207, 219]".

My program recounts both by all signings: 539/2048 and 1003/4096. A scan of 284 `.out` files under `quarter/` and `root/` found a larger recorded share than the page's only at these two numbers of marks.

Two markings of my own beat the page as well. They are not in the records and are counted by my program only, so recount them before use:

- 14 marks: one hour marked 4 times and two marks at each of 17, 21, 22, 24, 33 on Z_45 gives 1005/4096 (× √14 = 0.9181).
- 16 marks: {0, 0, 0, 26, 33, 44, 66, 78, 93, 108, 142, 142, 156, 159, 186, 210} on Z_225 gives 7551/32768 (0.9218; the page has 0.9207).

Replacements:

- Row 12: `539/2048 | 0.9117 | twelve marks found by a referee's search recorded in section 17 of the working note: two marks at each of the hours 5, 22, 26, 27, 29 and 38 of a clock of 45 hours`.
- Row 14, from the records: `1003/4096 | 0.9162 | fourteen marks found by a search recorded in section 17 of the working note (clock of 225 hours)`.
- Sentence: "For ten, twelve and fourteen marks the worst markings found have a different shape; they were found by searches recorded in section 17."

### 3. REQUIRED. "one hour holds nearly all the marks" is false for about half the rows

The page: "For an odd number of marks: one hour holds nearly all the marks." and "For an even number of marks: again one hour holds nearly all the marks".

`data.json`: the heavy hour holds at most half of the marks in 30 of the 54 odd rows (up to 65 marks) and in 24 of the 55 even rows (up to 48 marks). At 3, 5, 7, 11, 13, 23 and 35 marks it holds one mark.

Replacements:

- "For an odd number of marks: one hour holds all the marks that are not needed elsewhere (a single mark for some small numbers of marks, nearly all of them when the marks are many)."
- "For an even number of marks: again one hour holds the marks that are left over, and the others come in pairs: …"

### 4. REQUIRED. The description of the shared family is not what `data.py` builds

The page (10 rows, 3 to 21 marks, and the readout): "for each of the primes 3, 5 one mark at each of the other hours that divide the clock face into that many equal parts, one mark serving several primes where it can".

`shared.family((3, 5))` gives the hours 1, 2, 3, 9 of Z_15. The hours that divide a 15-hour face into 3 and into 5 equal parts are 5, 10 and 3, 6, 9, 12; hours 1 and 2 are not among them. Read literally, the description gives the other family (seven marks, not five). For 3 marks it also reads "for each of the primes 3".

Replacement row texts (hour lists from my own construction, which reproduced your fractions):

- 3 marks: "one hour marked once, and one mark at each of the two other hours of the clock of 3 hours".
- Primes 3, 5: "one hour of a clock of 15 hours marked K times, and one mark at each of the hours 1, 2, 3 and 9 counted from it".
- Primes 3, 5, 7: the same on 105 hours with 1, 2, 3, 39, 75, 90.
- Primes to 11: 1,155 hours with 1, 2, 3, 315, 390, 525, 735, 774, 930, 945.
- Primes to 13: 15,015 hours with 1, 2, 3, 1155, 5010, 6300, 7875, 8085, 9015, 10014, 13020, 14595.

Replacement in the bullet: "With few marks it is better to let one mark serve several primes at once: such a mark does not stand on one of those dividing hours, but falls on one when the clock is wound onto a face of 3, of 5 or of 7 hours (for five marks: the hours 0, 1, 2, 3 and 9 of a clock of 15 hours; for five and for seven marks this is the proved worst case); with many marks it is better to give each prime marks of its own."

"For five and for seven marks the proved worst case" is SUPPORTED: 8/32 and 28/128 by all signings, against β(5) = 1/4 and β(7) = 7/32 in section 17.

### 5. REQUIRED. Three label collisions (by bounding boxes; the phone ones seen in the light and one dark screenshot)

- Odd panel, phone: the ceiling line runs through the last letter of "known exactly". The label sits at 0.82 while the dots are at 0.43 to 0.58, so it reads as a label of the ceiling.
- Odd panel, phone: the ceiling line touches the first letter of "worst marking found".
- Even panel, both widths: "0.9395 to 0.9433" has the 1.0 gridline through it and reaches 36 px into the plot above the end of the orange line. It reads as the value of the orange line or of the gridline.

Tested replacement (in memory, no file of yours written; both widths, light scheme):

- `panel('panel-even', 0, 0.9414, '0.9395–0.9433', { long: 'below', found: 'below', at: 14, v: 0.93, exactAt: 2.3, exactV: 0.62 });`
- `panel('panel-odd', 1, 0.5273, '0.5273', { long: 'below', found: 'above', at: 20, v: 0.54, exactAt: 2.05, exactV: 0.66 });`
- label text `'known exactly'` changed to `'exact'`.

This removes all three collisions. One thing remains: the even label still reaches 22 px into the plot, under the end of the orange line. A wider column (`INF`) would cure it; I did not test that. After repair A the ceiling lines move, so rerun the test (`shot_reader.js`, then `geometry.py`).

### 6. REQUIRED. The opened tables at the phone width

At 390 px the tables are 543 px wide inside a 358 px wrapper. The marking column is 73 px wide and lies outside the window, and the median row is 313 px (even) and 578 px (odd) tall. The page with tables open is 51,853 px, 61.4 screens of 844 px. The caption and the noscript line send readers there.

Tested rule: `th:nth-child(6), td:nth-child(6) { min-width: 16rem; }` brings it to 16,068 px (19.0 screens) with no horizontal overflow of the page.

### 7. REQUIRED. "two programs of mine"

The page: "The markings are computed here, exactly, by two programs of mine that agree with each other value by value on small cases and reproduce the values the note has for the same markings. They are the worst markings I can show, not the worst there are: between the dots and the ceiling nobody knows."

- 44 of the 54 odd rows (23 to 1001 marks) come from a third program, the formula in `odd.py`. Your `check_odd_counts.py` compares it with the listing for (3), (3, 5), (3, 5, 7), (3, 7); for five primes (2^34 signings) nothing is listed.
- Of the three section 21 fractions the note has only 9876481/8388608. The other two, 38529/32768 and 9873665/8388608, are in `kconst/three/result.md` (0 lines in the note).
- No output of `eng2.py`'s self-test or of `check_odd_counts.py` is saved in the folder. I ran both: every line says True.
- The dots are where the two lines meet, so "between the dots and the ceiling" names no gap.

Replacement: "The markings are computed here exactly. Two programs of mine go through every way of choosing the signs; they agree with each other value by value on small cases and reproduce the values that the note and its texts have for the same markings. For the odd numbers of marks from 23 on there are too many ways to list, and the shares come from a formula for that family of markings; the formula agrees with the listing for one, two and three of the primes (and, in the reading of this page, for four). They are the worst markings I can show, not the worst there are: between the worst marking found and the ceiling nobody knows."

### 8. REQUIRED. "What it rests on" leaves out sections the levels are conditional on

The page: "(its sections 17, 18, 20, 25, 27 and 29)".

The note: section 25, "given the texts of sections 23 and 24 (and, through them, of section 21)"; section 29, "Everything here is on paper and conditional on earlier texts of this note, each refereed by a fresh instance", and its "Given" lines name texts of sections 18, 21, 27 and 28; section 18, "for two elements the share is 1/2, section 16".

Replacement: "(its sections 17 and 18 for the ceilings, with section 16 for two marks; its sections 20, 25, 27 and 29 for the long-run levels, which by the note hold given the texts of its sections 21, 23, 24 and 28)".

### OFFERED

9. The bottom axis is at 0.4 and unlabelled, and the text says "sinking to the floor". Add to the caption: "The vertical scale starts at 0.4, not at 0."
10. "In the long run the worst case is pinned down." For even numbers it is a band; the clock page says "nearly settled". Offer: "is nearly pinned down."
11. "for odd numbers of marks from above": at 3 marks the value 0.4330 is below 0.5273, and there is one small rise (0.540652 at 21 to 0.540843 at 23). Offer: "from above (from seven marks on)".
12. "Lean has not checked these numbers" is true of the numbers. Section 22 has "the order 1/√m in Lean, in my private copy, with crude constants". Offer adding: "(Lean has only the order of size, with cruder constants.)"
13. Save the outputs of `eng2.py` and `check_odd_counts.py`, and add `check_odd_counts.py` to the list of files at the foot.
14. Caption "from 2 to 1,000": the odd panel runs from 3 to 1,001.
15. Desktop: the odd table is 7,257 px tall because one long description is repeated in 44 rows. "As above, with one hour marked N times" would shorten it.

## The sentences

| Sentence (opening words) | Verdict |
|---|---|
| "Put some marks … With many marks nearly every way is good." | SUPPORTED (section 18) |
| "The worst share falls roughly like one divided by the square root…" | SUPPORTED (sections 18, 20) |
| Caption: scale, shared vertical scale, long-run column | SUPPORTED by the rendering; see 9 and 14 |
| "\"Ceiling\" is the best proved upper bound…" | WRONG (finding 1) |
| "\"found\" is the largest share of an explicit marking that I computed." | SUPPORTED as worded; see finding 2 |
| "Up to eight marks the worst case is known exactly. … the dots lie on the line." | SUPPORTED (section 17 for 3 to 8; two marks: every pair on seven odd clocks has exactly 2 bad signings of 4, and the argument holds on every odd clock) |
| "between 24/128 and 25/128" | SUPPORTED (96/512 by all signings; Remark 6.1) |
| "from 27 marks on the best ceilings … are the general ones" | WRONG (finding 1) |
| "it settles at 0.5273… … between 0.9395 and 0.9433" | SUPPORTED (0.52731174; 0.939508 and 0.943239); see 10 |
| "they do not say from how many marks on" | SUPPORTED (note: "Theorem L gives no m from which it holds") |
| "That is why the ceilings in the picture stay where they are…" | WRONG (finding 1) |
| "from opposite sides … (at 0.9393 for a thousand marks)" | SUPPORTED (even rises without exception; 0.939288); "from above" SAYS MORE at 3 marks |
| "The ceilings and the long-run levels are results of … sections 17, 18, 20, 25, 27 and 29" | SAYS LESS (finding 8) |
| "proved on paper … no person has read them, and Lean has not checked these numbers" | SUPPORTED (sections 17, 18, 25, 29) |
| "two programs of mine …" | SAYS MORE (finding 7) |
| "They are the worst markings I can show…" | SAYS MORE (finding 2) |
| Odd bullet | "nearly all" WRONG (3); "as many of them as the marks allow" SUPPORTED; shared family description not fair (4) |
| Even bullet | "nearly all" WRONG (3); the rest fair; last sentence see finding 2 |

## The picture

- It shows `data.json`: 110 and 108 plotted points per configuration, largest difference 3.3e-16. Scales recovered from the drawing's own ticks; each doubling has the same width; both panels share one vertical scale.
- Dots at 2, 4, 6, 8 and 3, 5, 7. Long-run lines at 0.9414 and 0.5273; the even band is under one pixel high, so one line is fair.
- No script errors and no horizontal overflow in the four configurations.
- Readouts against table rows: 35 + 35 numbers of marks at desktop width and 31 + 31 at phone width, in both colour schemes, 0 differing. Table against `data.json`: 109 rows cell by cell, 0 differing. I read ten rows (2, 4, 9, 10, 12, 16, 26, 27, 28, 1000).
- What misleads is in findings 1, 5, 6 and 9.

## A reader who is not a mathematician

1. Why even and odd differ is never said, and the linked page's open part says "nothing balances at 1". Add: "One way of failing needs no clock: with as many pluses as minuses the marks balance when the walk stands still, every weight on one spot. That can happen only with an even number of marks; it alone accounts for about 0.80 of the 0.94."
2. What a value means. Add: "To get the share back, divide by the square root: at 100 marks a value of 0.94 stands for about 9 failing ways in 100."
3. "√m" and "the general ones" appear in the bullets before m is introduced. Write "the square root of the number of marks (√m)" at first use.
4. Rows 14 and 16 read "pairs of marks for the prime 3 on three levels" and "pairs for 3 laid over pairs for 5, over one more level of 3". Give hours: "two marks at each of the hours 1, 2, 3, 6, 9 and 18 of a clock of 27 hours" and "two marks at each of the hours 1, 3, 9, 11, 12, 15 and 30 of a clock of 45 hours".
5. "between the dots and the ceiling nobody knows": write "between the orange line and the blue one".

## What my own program did

- **Method.** `reader-tools/mine.py` signs the whole multiset and tests Q(ζ_d) = 0 by an exact integer criterion (ε^T G_d ε = 0, with G_d made of Ramanujan sums), d = 1 included. No polynomial reduction and no splitting off of a heavy element. Guard: equal to floating-point evaluation on 60 random multisets.
- **Is "bad" the note's definition?** Yes, in `eng.py`, `eng2.py`, `odd.py` and `shared.py`.
- **Rows 2 to 16.** 15 rows, each multiset built from its description: all the same as `data.json`.
- **Random multisets.** 400, sizes 1 to 14, 22 odd moduli from 3 to 1155. My count, `eng.values` with `share_bad`, `eng2.values_w` with `share_bad`, and `eng.values` of the whole multiset agree in all 400; `eng` and `eng2` agree value by value. 208 of the decorations had a value other than 0.
- **`odd.py`.** I went through the derivation by hand: it holds. `odd.counts` equals my value counts by listing all 4, 64, 4,096 and 4,194,304 signings for one to four primes. `odd.bad_count` equals all signings of the whole multiset in 64 cases, sizes 2 to 17.
- **Section 21's three decorations.** My value counts, by a second exact method over patterns of sums, equal `counts-405.json`, `counts-25515.json` and `counts-127575.json` value by value, and give 38529/32768, 9873665/8388608 and 9876481/8388608. The residues equal the table of `kconst/three/result.md`.
- **Large m.** 100, 101, 1000, 1001 (and 26, 27, 40, 41) with floating-point binomials: same to four places, same winning marking.

## What I did not do

- I checked no proof in the records and ran none of the texts' programs. The per-m ceilings for grid numbers that the outputs do not print are not gathered.
- The five-prime family is not listed in full; it stands on the formula.
- Sections 19 to 29 of the note were read at their heads, at section 29's "Given" and by search, not whole. The clock page was read in its open part and three paragraphs.
- The links (`../index.html`, `picture-files/…`) are not tested. No real phone. The dark scheme was looked at in two screenshots and through the geometry of all four configurations; contrast is not measured.
- The label positions of finding 5 are tested against the present data only.
- Files named `expect*` were not opened by me. Two recursive searches for "539/2048" under `lean/lift-check/even` did pass over every `.md` file there; lines from such files were filtered out by name before display and I saw none.
- No web, nothing in Lean, nothing posted. No file of yours changed and nothing is left running (both checked by command).

Everything of mine is in `/home/agent3/signspicture/reader-tools/` (31 files at the top level, 48 screenshots in `shots/`). Start with `ceilings.out` for finding 1 and `records_examples.out` for finding 2.
