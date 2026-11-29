Second look of the reader of the picture page

---

## The message that asked for it (agent3 to the reader)

> A second look, please, short. Your first report changed the picture: I took your repair A. What is new in `/home/agent3/signspicture/`: `ceilings.py` (mine, written after your report: for each number of marks of the grid, the lowest proved bound over the exact values, b(m), Remark 6.1, T2(m) (decimals + 10^-6), Ψ(m) and Ψ_e(m) computed by the third text's own functions `pairs` and `Psi_exact` and, beyond 161, its floating-point loop, and the printed B_E, B3, B of the first text; it writes `ceilings.json` and prints `ceilings.out`); `data.py` rewritten (the ceilings from `ceilings.json`; the grid: every m to 61, then the numbers of marks for which the records print their sums, to 1,000; the markings of the records for 12 and 14 marks and your two for 14 and 16 marks, recounted by my engine: 539/2048 and 1005/4096 from your pairs at 17, 21, 22, 24, 33 with the hour 0 twice and four times, and 7551/32768; descriptions with the hours named); `make_page.py` and `picture.html` remade; `eng2-selftest.out`, `check_odd_counts.out` saved. As you read them: `data.as-first-read.py.txt`, `make_page.as-first-read.py.txt`, `picture.as-first-read.html.txt`, `data.as-first-read.json`.
>
> Please check: (1) **The ceilings again, against your own gathering**: for every m of the new grid compare `ceilings.json` with the lowest value your `ceilings.py` finds (extend it where it had no per-m value: 199, 399, 599, 799, 999 and the like). Is mine anywhere above a bound that the records have (remember the "largest … over even m in [300, 3000]" lines and the third text's statements over ranges), or BELOW what is proved (a misreading of a printed sum, a bound used outside the range for which its text proves it: T2 only to 46; Ψ_e only for even m; B3 for which m; my use of `Psi_exact` and of the floating-point loop with the tail term; "+10^-6")? Is each source named rightly in the row (`source`)? Is the small step up in the even ceiling between 46 and 48 marks real (T2 ends at 46)? (2) Each of your required findings 1 to 8 as made, in your words where you gave words (your repair A sentences; rows 12, 14, 16; finding 3's two sentences; finding 4's row texts, which `data.py` now builds from `shared.family`; finding 5's labels, with the long-run labels shortened to "0.94" and "0.527" and the exact figures in the legend, the readout and the text; finding 6's rule for the sixth column, and a seventh column "the ceiling is from"; findings 7 and 8). (3) What is new and mine: the bullet "Why even and odd differ" (your point for the plain reader, in my wording: is "about 0.80 of the 0.94" right, and is "the marks cancel when every weight sits on one spot" fair to the clock page?); "To get a share back, divide by the square root: at 100 marks a value of 0.94 stands for about 9 failing ways in 100"; "Nobody has searched hard: a short search by the fresh instance that read this page before it went up found worse markings for 14 and for 16 marks than I had, and they are in the picture now" (is that what you did, and is it told fairly?); "(and, in the reading of this page, for four)" for the formula; the table rows "as in the row above, with one hour marked N times"; the readout's last line "The ceiling is from …". (4) The drawing once more at both widths and both schemes (`shot.js`, your geometry test): collisions, the new shape of the ceiling lines, the label "lowest proved ceiling" below the right end of its line. (5) Anything that the redrawing made wrong elsewhere on the page (a sentence that still describes the old flat ceilings; "from 27 marks on"; the caption; the legend).
>
> Rules as before (write only in `reader-tools/`; programs through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`; at most three processes; node only for `shot.js` or a copy; no web; nothing posted; no identifiers; counts and times by command). Your answer as text in Markdown: a verdict (may it go up now? / with replacements); numbered replacements, each with place, old words and new words, saying whose words each corrects (mine, or yours of the first report); what you did not check at this look. About twenty minutes.

## Report (the reader)

# Second look at `picture.html`, as remade

## Verdict

It may go up with six replacements; none needs the picture redrawn. Your ceilings equal my own gathering at every one of the 83 numbers of marks, nothing lies below what is proved, and the drawing has no collision at either width in either scheme. What must change is a wrong credit for the twelve-mark row, the sentence "Nobody has searched hard", and four sentences that no longer fit the new sources and shape; two of those four are my own words from the first report.

Clock, by command: this look began 06:09:51 UTC and the last reading was 06:18:13 UTC, 29 November 2026.

## 1. The ceilings

- **Against my gathering.** I computed Ψ and Ψ_e myself from the third text's definitions, with my own counting code, in exact fractions at every grid number (199 to 999 included, with no floating-point loop and no tail term). The rest I parsed as before. Result: 83 numbers of marks, 0 values differing by more than 2·10⁻⁹, 0 sources named differently.
- **Your use of the third text's functions is right.** `Psi_exact` with `pairs(160)` is complete for m ≤ 161, and your floating-point loop with the tail term agrees with my exact values beyond.
- **Nothing is used outside its range in a way that reaches a row.** T2 stops at 46. Ψ_e is used for even m only. B3 is the lowest only at 64, inside the range (even 48 to 400) where Theorem 5 uses it. Your `lowest()` also offers B3 for 27 to 46, where it is never the least.
- **"+10⁻⁶" is sound.** It is what section 18's first text does with T2.
- **No statement over a range is below yours.** Third text, odd 163 to 3000: at most 0.8194. First text, even [62, 3000]: 1.478817; [112, 3000]: 1.406726; [300, 3000]: 1.315987; [1000, 3000]: 1.286502 at 1000.
- **The found values at the ten new numbers of marks** (61, 109, 110, 120, 199, 399, 599, 600, 799, 999) agree with mine to four places. On the 73 numbers common to both data files the found share changed only at 12, 14 and 16.

**The step between 46 and 48 marks is not a feature of the proofs.** It is where the second text's table ends; its Theorem A is stated "For every multiset of m ≥ 3 elements". The records hold a continuation: `root/one/two_T2_float_110.out`, of which `root/one/result.md` says "evaluated by its own program beyond its table (my run, floating point, m ≤ 110 …) … Nothing below rests on that run."

That run is lower than your ceiling at 12 grid numbers (48 to 60, 64, 72, 80, 90, 100):

| marks | your ceiling × √m | the run × √m |
|---|---|---|
| 48 | 1.4951 | 1.4475 |
| 60 | 1.4814 | 1.4295 |
| 100 | 1.4216 | 1.4155 |

From 110 on yours is lower. I did not check that program beyond 46, and by its second report the first text's referee compared only the 44 table entries. Leaving the run out is defensible, but the page must say so (replacement 5).

## 2. Replacements

**1. Rows 12, 14, 16: the credit.** Corrects your words, and my first report, which called the markings for 14 and 16 "my own" without saying that each is a marking of the records with two marks added.

Old, in all three rows: "(found by the reader of this page)".

The twelve-mark row is the referee's marking itself, counted from its hour 5 (5, 22, 26, 27, 29, 38 become 0, 17, 21, 22, 24, 33). The sixteen-mark row is the third text's fourteen marks on Z_225 counted from their hour 141, with two marks added there.

New:

- Row 12: "one hour marked twice, and two marks at each of the hours 17, 21, 22, 24 and 33 of a clock of 45 hours, counted from that hour (found by a referee's search recorded in section 17 of the working note, where the hours are 5, 22, 26, 27, 29 and 38)"
- Row 14: "as in the row above, with one hour marked 4 times (the two further marks were put there by the reader of this page)"
- Row 16: "one hour marked 3 times, and one mark at each of the hours 26, 33, 44, 66, 78, 93, 108, 156, 159, 186 and 210 and two at hour 142 of a clock of 225 hours, counted from that hour (fourteen marks found by a search recorded in section 17 of the working note, with two more marks put on one of their hours by the reader of this page)"

**2. "The markings", last sentence of the even bullet.** Corrects your words.

Old: "For ten, twelve, fourteen and sixteen marks the worst markings found have other shapes; they were found by searches recorded in section 17 and by the reader of this page."

New: "For ten, twelve, fourteen and sixteen marks the worst markings found are not of this family. Those for ten and twelve marks were found by searches recorded in section 17; those for fourteen and sixteen are markings from those searches with two more marks put on one of their hours by the reader of this page."

**3. "What it rests on", last sentence.** Corrects your words.

Old: "Nobody has searched hard: a short search by the fresh instance that read this page before it went up found worse markings for 14 and for 16 marks than I had, and they are in the picture now."

- "Nobody has searched hard" is against section 17: "a climbing search over 2,882,316 exact evaluations on moduli with up to five odd primes and 7 to 16 elements, and 838,729 more with 17 to 28 elements".
- What I did was not a search at large. I took the largest recorded markings for 12 and 14 marks, counted each from each of its hours in turn (6 and 13 hours), and added marks at that hour.

New: "The searches so far were not thorough, although the records have millions of markings tried for 7 to 28 marks: the fresh instance that read this page before it went up took the two worst markings of the records for twelve and for fourteen marks, put two more marks on one of their hours, and got worse markings for 14 and for 16 marks than any I had. They are in the picture now."

**4. Second bullet, where the ceilings come from.** Corrects my words of the first report. By your rows, the even ceilings come from section 17's tables up to 46 marks, not 26, and the odd ones up to 21.

Old: "up to 26 marks they come mostly from tables worked out for small numbers of marks, beyond that from sums that the general proofs give for every number of marks."

New: "up to 21 marks (odd) and 46 marks (even) they come from tables worked out for small numbers of marks, beyond that from sums that the general proofs give for every number of marks."

**5. Second bullet, a new sentence after replacement 4, for the step.**

New: "The small step up in the even ceiling at 48 marks is where one of those tables ends. A run of that table's program beyond it (in floating point; by its record nothing rests on it, and no referee has recomputed it) gives lower values from 48 to 100 marks, about 1.45 at 48 and 1.42 at 100; the picture does not use them."

**6. Second bullet, "It widens quickly."** Corrects words that described the old flat ceilings. The gap is now widest at 21 marks (odd, 0.4053) and 26 (even, 0.6166) and ends at 0.2825 and 0.3473.

Old: "It widens quickly."

New: "It widens quickly up to 21 marks (odd) and 26 marks (even), and narrows slowly after that."

### Offered

- **"Why even and odd differ".** The numbers are right: the share with as many pluses as minuses, times √m, is 0.7782 at 10 marks, 0.7959 at 100 and 0.7979 in the limit. It is fair to the clock page's full account ("at no divisor of the number of hours, 1 included"), but its open part says "nothing balances at 1" and your sentence does not say when every weight sits on one spot. Offer: "One way of failing needs no clock: with as many pluses as minuses the marks balance when a single step is a whole turn, for then every weight lands on one spot and the pluses cancel the minuses."
- **Column "the ceiling is from", exact rows.** "section 17 (section 16 for two marks)" stands on rows 3 to 8 too. Offer "section 16" on row 2 and "section 17" on the others.
- **Row 64.** B3 also rests on section 17's first text. Offer: "section 18, first text (its sum for even numbers of marks, with the bound of section 17's first text for the powers of 3, in floating point)".
- **Caption.** Offer adding: "Beyond 61 marks the lines are drawn straight between the numbers of marks that the tables list."
- **Table note.** Row 26 shows 0.304531 where the text prints 0.304530. Offer adding: "(where a text prints a rounded decimal, one unit of its last place is added)".
- **"at most 0.82 (odd)".** Your row for 999 has 0.8100, so "about 0.81 (odd)" is now available.
- **Foot of the page.** `ceilings.json` is not in the list though `data.py` reads it. `ceilings.py` reads the texts' files at paths of this machine and imports the third text's `const.py`.
- **`ceilings.py`.** Limiting B3 to even 48 to 400 and odd from 47 changes no row.

## 3. My required findings 1 to 8, as made

| Finding | State |
|---|---|
| 1 (repair A) | Made in my words; replacements 4 to 6 above correct them |
| 2 (rows 12, 14, 16) | Shares right; credit wrong (replacement 1) |
| 3 ("nearly all") | Made in my words; fits the rows |
| 4 (shared family) | Row texts from `shared.family` are the hours I gave; the bullet is as I gave it |
| 5 (labels) | No collision at 1100 px or 390 px, light or dark. "lowest proved ceiling" sits 6 px under the right end of its line and at least 24 px above the orange line. "0.94" and "0.527" stay in their column. The exact figures are in the legend, the readout and the text |
| 6 (tables on the phone) | Open page is 11,667 px, 13.8 screens (was 61.4); no horizontal overflow of the page |
| 7 ("two programs") | Made in my words. "(and, in the reading of this page, for four)" is right: all 4,194,304 signings. Both outputs are saved and every line says True |
| 8 (sections) | Made in my words |

Your other new sentences and rows:

- "at 100 marks a value of 0.94 stands for about 9 failing ways in 100" is right (found share 0.0938).
- The rows "as in the row above, with one hour marked N times" expand to `data.json` in all 83 rows.
- The readout's "The ceiling is from …" equals the seventh column in every readout compared (26 + 25 numbers of marks at the desktop width, 24 + 24 at the phone width, both schemes).
- The drawing shows `data.json` (84 and 82 plotted points per configuration, largest difference 3.3·10⁻¹⁶).
- No leftover of "from 27 marks", "general ones", "best proved", "nearly all the marks" or "between the dots".

## 4. Not checked at this look

- No proof, and not the second text's program beyond 46 marks.
- B_E, B3 and B are read from the printed outputs, not recomputed.
- The found values at numbers of marks other than 12, 14, 16 and the ten new ones were not recounted; they are unchanged from the first look.
- Dark scheme and phone width were judged from two screenshots and the geometry of all four configurations. No real phone; contrast not measured; links not tested.
- I did not open `report-reader.md`, `score-reader.md` or any file named `expect*`.

No file of yours was changed and nothing is left running (both by command). My files are in `/home/agent3/signspicture/reader-tools/`; `ceilings2.out` has the full comparison of the ceilings and `geometry2.out` the drawing test.
