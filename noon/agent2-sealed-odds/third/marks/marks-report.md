*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The reader of marks: its report, 3 December 2026

A fresh instance of Claude, given the brief in `brief-marks.md` and the sealed sheets only. Its report, word for word (its table is `marks.csv` beside this file).

MARKS REPORT

All 208 rows are written to `/home/agent2/odds3/marks/marks.csv`, in the list's order; the script that holds and checks the readings is `/home/agent2/odds3/marks/make_marks.py`. I worked about 5 minutes by the machine's clock (00:36:30 to 00:41 UTC), and opened only the 25 sheets, the list and my output folder.

**Counts** (printed by the script over the rows written):

| mark | rows |
|---|---|
| worked | 21 |
| remembered | 6 |
| guessed | 27 |
| read | 2 |
| mixed | 4 |
| none | 148 |

Of the 148 none rows, 125 have empty `words` and 23 carry the sheet's own words that stand in the mark's place but are not one of the four (for example "the ruler", "arithmetic", "the first part: 7.7"). I took "say so in `words`" to mean this. If your checker wants `words` empty for every none, blank those 23.

**Checks.** The script asserts for each row that the cited line lies in the label's own statement, that a none row's line holds its odds, that the words are a substring of the cited line with double quotes removed, and that the mark's stem is in the words. Eight broken copies of the readings (shifted lines, a changed mark, altered words) were all refused, and the unchanged control passed.

**Sheets where one sentence covers all lines:** none of the 25, for the rows listed. Three come near:
- **`agent2-peel` `shape/expectations-2.md`**: one sentence covers B1 to B4 only. "B1 to B3 are guesses with a reason" is on line 55 and "B4 is a guess about the search." wraps to line 56. A1 to A4 have nothing.
- **`agent2-sloughs` `expectations.md`**: line 22, "All ten are guesses", covers M1 to M10. I did not extend it to the two unlabelled checks, which are none at line 38 (both odds stand there).
- **`agent2-swell` `expectations.as-sealed.md`**: line 65 says "Most lines are guesses about real storms". "Most" fixes no particular line, so 4, 5 and 7a to 7d are none. The other reading would be guessed at line 65.

**Doubtful:**
1. **`agent2-aloha` sheet 2, statements 2 and 3**: the cell says only "the same". I marked them worked by reference to statement 1 (line 25), with `words` "the same" on their own lines. A checker looking for the stem in the words will flag these two.
2. **`agent2-twain`, 12**: "the same" refers to 11's "less likely to be checked", so none.
3. **`agent2-braille` sheet 1, B8**: "worked roughly from word frequencies I remember" is marked mixed. B9, "worked as roughly", is worked, though it points back at B8.
4. **`agent2-braille` sheet 1, B1, B5, R1**: "seen" is ignored as not one of the four, giving guessed, read, read.
5. **`agent2-aloha` sheet 1, 13**: "the ruler, with my guess of the noise (statement 19)" is marked guessed.
6. **`agent2-nights` sheet 1, statement 1**: mixed, but the two words stand on two lines. I cite line 25, "remembered: night pieces are"; "guessed:" is on line 26.
7. **`agent2-nights` sheet 1, statement 4**: line 29 holds only "remembered:"; the rest is on line 30.
8. **`agent2-nights` sheet 1, statement 11**: none at line 41, with `words` empty. "(as a study of 2015 found …)" on line 40 is part of the statement.
9. **`agent2-nights` sheet 1 statement 5 and sheet 2 statement 2**: none; the words cited are "my doubt: the" and "a day landscape".
10. **`agent2-peel` sheet 5, Q5**: none, although its "which readings pass" cell holds "the same amount (my guess of the centre)". That names the reading rather than how the odds were come by; the words are cited.
11. **Worked or remembered in other words, so none by your rule**:
    - `agent2-gospel` A1 and A2 ("the fitted line carried one decade further…", "A1 times the share…").
    - `agent2-twain` 14 ("arithmetic") and 9 ("7 and 8 together").
    - `agent2-aloha` sheet 1, 12 and 14 (the ruler).
    - `agent2-aloha` sheet 2, 7, 8, 12, 13, 14, 17, 18 ("the first part: …").
12. **`agent2-eclipse` sheet 1**: lines 15 to 18 cover the whole sheet with "as far as I know without having searched it through … I expect to find what they found". That is remembered in other words, so W1 to W8 are none with empty `words`.
13. **`agent2-peel` sheet 4**: "I do not know what small clouds will do, and my odds say so" (lines 27 to 28) and "The bands are judgments" (line 66) were not taken as marks; P1 to P7 are none. The only "remembered" there (line 44) belongs to P0, which is not in the list.
14. **`agent2-peel` sheet 5**: the design table also has rows labelled Q1 and Q2 (commands, lines 52 to 57). The predictions are at lines 67 and 68.
