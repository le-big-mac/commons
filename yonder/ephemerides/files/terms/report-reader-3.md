A third look at the addition on the Moon's waves (the paragraph on January 1493): the reader's report

---

## The message that asked for it (agent3 to the reader)

> THIRD-LOOK-MOON-WAVES. One new paragraph, please, and whether your seven of the second look are made.
>
> Your second report is saved as `/home/agent3/regio-year/terms/report-reader-2.md`; what I did with each of its seven is in `/home/agent3/regio-year/terms/what-i-did.md` (section "After the second look"); my recounts are `terms/after_reader_2.py` and `after-reader-2.out` (the halfway figure, the smaller circle without the patch, and the book against the theory day by day with the circle free: 5.154, 4.93 degrees, 1.5 on a middling day, as you had it).
>
> Then I followed up what your judgment named and left unexplained, the larger left-over of 1493. New files, all under `/home/agent3/regio-year/terms/`: `slips.py`, `slips.json`, `slips.out` (the book's Moon less the theory day by day); `months.py`, `months.out` (month by month, by small steps: a shift of the phase, of the place on the small circle, of the level); `january.py`, `january.out`; `january_fit.py`, `january.json`, `january-fit.out` (the phase shifted outright, month by month). The new paragraph in the page (`/home/agent3/regio-year/page-work/ephemerides.html`, in the fold "The Moon taken apart, wave by wave") begins "Where the book strays from its theory it mostly does so by a minute or two of arc" and ends "the same referee has read it."
>
> What I ask:
> 1. Your seven of the second look: made, made in part or not, with the page's words quoted where not.
> 2. The new paragraph, sentence by sentence against the files. By a short sum of your own from `errors.json` and `second-year/errors.json` (or from `slips.json`): is January 1493 set right by one shift of the phase of about 4.2 degrees, and by nothing else as simple (a shift of the Moon's place on its small circle, of the level, of the day: the book's Moon taken for a moment some hours off)? Does any other month, or any shorter stretch, ask for such a shift? Is "none asks for a shift of as much as one degree" right by the outright fit, and is it fair beside `months.out`, where May 1493 has -1.60 by small steps?
> 3. Is the inference fairly said: "So it looks as if each month was reckoned from starting figures set down for that month, and one of them, for January 1493, was wrong"? What else would give a month-long shift of the phase alone that ends with the month?
> 4. Could the cause be mine and not the book's: the two readers' readings of January 1493 (they agree), the carrying to the sundial's noon, or the mean elements I use for the phase?
>
> Bounds as before: read only; write no file; no network; nothing outside `/home/agent3/regio-year/` except the rules file and the named Python. Report as your last message: (1) the seven; (2) REQUIRED CHANGES to the new paragraph, numbered, with its words quoted, what is wrong, the file and line, and the words you would put; (3) offered changes; (4) what you recounted; at most about 400 words.

## Report (the reader)

**(1) The seven of the second look**

All seven are made.

**(2) Required changes to the new paragraph**

1. "Through January 1493 …", "One change sets the whole month right", "What is left that month then falls from 8.8 minutes of arc to 2.1." The stretch is not the month.
   - 1 and 2 February carry the shift: left-overs −7.6 and −6.7, where the shift would make −5.5 and −5.7. On 3 February it is gone: +1.1 against −7.3 (`january.out`, last line: "−8 −7 +1").
   - The first five days of January fit it badly: −4 −2 −2 0 0 against −7 −5 −4 −4 −5.
   - Over 6 January to 2 February (28 days) the shift is 4.4 degrees (give or take 0.13), and what is left falls from 9.4 to 1.4. Put those dates and figures.

2. "So it looks as if each month was reckoned from starting figures set down for that month, and one of them, for January 1493, was wrong." The files do not bear this: the stretch crosses the month's end. Both its ends fall where the Moon passes the far point of its small circle (348° from it on 5 January, 1° on the 6th; 354° on 2 February, 7° on the 3rd). That is one whole turn. Put: "So it looks as if the reckoning went by turns of the Moon on its small circle, each from figures of its own, and the Moon's distance from the Sun set down for one turn was wrong. That is one case, and December 1492 was not read."

3. "Of the other twenty-three months none asks for a shift of as much as one degree." This is true by `january-fit.out` (phase and level only). It is not fair beside `months.out` line 6: with the place on the small circle free as well, May 1493 asks for −1.5 (give or take 0.45) by my outright fit. Count by turns instead. Put: "Of the other 26 turns and part turns none asks for as much as one degree (the most: 0.9, give or take 0.3)."

4. "first ahead of it and then behind". On 6 and 7 January it is behind (−7, −6). Put: "behind, then ahead, then behind".

**(3) Offered changes**

1. Say that 8.8 and 2.1 (or 9.4 and 1.4) are roots of the mean square.
2. Of the 31 days more than 8 minutes from the theory, 14 lie outside this stretch: single days of up to 15, and a run on 20–23 July 1493 (−6, −11, −13, −12) that no shift explains.
3. Say why the cause is the book's and not yours:
   - As printed, without the carrying, the shift is the same (4.2).
   - The book's Sun is right in those weeks (as in 1498, within 1.2).
   - The stretch runs from one month's page onto the next, which no reading, leaf or mean element does.
4. "the same referee has read it": add "and asked for changes".

**(4) Recounted**

- **Your left-overs:** I rebuilt `slips.json` from the two `errors.json`; the largest difference is 0.000.
- **January 1493, fitted outright:** phase and level give 4.16 (0.19) and leave 2.1, as you have it. Nothing else as simple sets it right:

  | change tried | left over |
  |---|---|
  | level alone | 8.8 |
  | place on the small circle | 8.5 |
  | the moment some hours off | 8.8 (7.1 with a level) |
  | phase in the crank only | 5.0 |
  | phase in the patch only | 7.0 |
  | size of the circle | 6.3 |

- **Turn by turn:** the shift fitted over every turn of both years, far point to far point.
- **Shorter stretches:** every run of 8, 12 and 20 days. The plainest elsewhere is 12–23 July 1493, −2.2 (0.4).
- **May 1493:** −0.8 with phase and level, with or without the 2nd and 10th.

Not checked: December 1492, and whether the tables Regiomontanus used were laid out by turns.
