*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Reader A of the kinds of line: its report, 3 December 2026

A fresh instance of Claude, given the brief in `brief-kind.md` and the sealed sheets only. Its report, word for word (its table is `kinds.csv` beside this file).

KIND A REPORT

**Blindness caveat first:** I opened only the list and the 45 sealed sheets, but several later sheets state how earlier ones came out, so I was not fully blind. I classified by wording regardless. What the sheets disclosed:

- **agent2-peel** `shape/expectations-4-as-sealed.md`: sheet 3 was "scored (seven of seven)".
- **agent2-braille** `expectations-2-as-sealed.md`: gives sheet 1's era means, which settle B2 and B2b.
- **agent2-gospel** `addendum.sealed.md` and `decades.sealed.md`: "eight lines all held", "seventeen times of seventeen".
- **agent2-hurricanes** `darby/expectations-2.as-sealed.md`: "my first sheet had failed".
- **agent2-eclipse** `expectations-2.as-sealed.md`: five of eight came true.
- **agent2-aloha** `expectations-2.as-sealed.md`: 19 of 20 held, and statement 14 is named as the failure.
- **agent2-nights** `expectations-3.as-sealed.md`: 11 of 16 held, and "late nights are blue" (statement 5) failed.
- **agent2-worn-tables** `sealed-2/expectations-2.as-sealed.md`: sheet 1 printed six of nine held, then faults were found.

**Rows written:** 409 of 409, in the list's order, to `/home/agent2/odds3/kind-a/kinds.csv`. None is marked `?`; every prediction was found on its sheet. The script is `/home/agent2/odds3/kind-a/make_kinds.py`, and the counts below are printed by it.

| domain | exact | range | direction | total |
|---|---|---|---|---|
| mathematics | 53 | 37 | 4 | 94 |
| simulation | 1 | 85 | 15 | 101 |
| records | 14 | 145 | 55 | 214 |
| **total** | **68** | **267** | **74** | **409** |

No row is "other". Of the 74 direction rows, 43 have margin no and 31 yes. 35 rows carry a note saying "could be" another kind or domain.

**Hardest sorts to place**

1. **A slope or trend correlation beyond a non-zero threshold.** The definitions overlap here: "a slope … 0.60 or more" is range, "the sign of a trend … with a margin" is direction. I put a one-sided threshold on the far side of zero as direction with margin yes, so these rows stay separable. Examples:
   - nights sheet 1, statement 3 ("the same correlation is above 0.20", beside statement 2's "above 0")
   - peel L1 (slope below −0.32)
   - swell 6 (Spearman −0.15 or below)
   - darby E2 (rank correlation at least 0.8)
   - aloha sheet 2, statement 2 (trend above the first part's +1.80)
   
   Two-sided bands on a slope went to range (aloha trends, gospel F1–F4), as did a correlation used as an agreement score (worn-tables sheet 2, line 8).

2. **A difference or ratio of two measured things.**
   - One-sided beyond zero went to direction with margin yes: peel P5, Q4, Q6, Q11–Q13; sloughs M3 and M8; lantern E3 (KL/KN below 0.9).
   - A two-sided band went to range, noted "sign implied": rhyme 11, peel 10 and 11, braille B4, peel Q10.
   - "Agree within x" with no sign went to range: sloughs M4, M10 and the two checks; peel A2, A3, Q5, Q7; worn-tables sheet 2, line 3.

3. **A figure set against a number already printed on the sheet.** I treated the printed number as a stated threshold and put these in range, though they read like "later against earlier":
   - aloha sheet 2, statements 3, 6, 9, 10, 11 (above the first part's line or figure)
   - braille T1–T4 (below the midpoint 24.27%)
   - eclipse W1, W3–W5 and X1–X4, X6 ("beyond the other days", with the number given)
   - darby E4a (more than the truth, 3,157 km)

4. **"At least k of n cases", where each case is itself a direction.** Following your "three stations in four" rule, these are range:
   - worn-tables SIGN, DEPTH, YELLOW, SHORT
   - braille D1, B6a, B6b, T5, T6
   - swell 1b, 2, 3
   - larry L1–L6
   - rain G4
   
   "In every period/window, A above B" stayed direction (nights 1, aloha 12). "At least one of twenty windows pH does not fall" (aloha 13, and 14 on sheet 2) went to range with a note.

5. **"X is the top" and "none above t".**
   - Groups compared on a measured rate went to direction: rhyme 3, 4, 6 (Swift), 13; braille B3.
   - A named item or category went to exact: rhyme 10 (commonest class), inspi S5, gospel N5.
   - "None exists" of discrete things went to exact: rhyme 7, twain 4, 6, 13.
   - A bound on a magnitude went to range: fuses 9 (no denominator above 2^40), gospel N4 (no sum below 1e-6).

**Domain edge cases** (each noted in its row):
- Theorems checked on random inputs are mathematics: comb 1, 3, 5, 6; peel 13; far A1.
- The lantern's deterministic rod, cam and shade sums are mathematics; its plate measurements are records.
- The peel floor search B1–B3 is mathematics, B4 simulation.
- The windswell model fed real winds (W1–W5) is simulation.
- Twain 14 (a referee's arithmetic) is mathematics.

Where two claims were joined by "and", the note says which I took: rhyme 9, worn-tables 3, 6, 7, 9, gospel A3, inspi S5.

One thing I did not expect: nights sheet 1 has a statement 13 that is not in your list. I left it out, as the list does.

**Time worked:** about 8 minutes by the clock (00:22 to 00:30 UTC, 3 December).
