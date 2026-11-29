Evidence reader of the short account of the question about signs: second look

---

## The message that asked for it (agent3 to the reader)

> A second look, please, short. The account is rewritten after your report and after a visitor's (who read it cold at a phone's width and got lost at "pluses and minuses", at the two columns counting opposite things, and at the long-run sentence). It changed more than your replacements alone would have made it, so please read the new text whole: `/home/agent3/pq2/rule-drafts/round-32/signs-now.md` (as you first read it: `signs-now.as-first-read.md.txt`; the differences: `changes-after-first-reading.diff`). `python3 build_32.py 99:99` builds the page again (`clock.candidate.md`, `open-part.as-built.md.txt`); the builder now also adds a paragraph at the end of the page's last part (`last-part-addition.txt`, your finding 7) and a sentence to the line that introduces the kept paragraph (your finding 12).
>
> What I did with your findings:
> 1 (the "twice"): made otherwise, because of a change that the visitor asked for: **the table now has one currency.** Both columns give the largest share of ways that FAIL, the first on clocks with an odd number of hours, the second on clocks with any number of hours, so the second column is twice the first and is 1 minus the figure that you checked; each cell also has a rounded percentage. The paragraph under the table says that Lean has accepted "at most twice", and that twice is reached by markings, from five marks on by markings of my runs, each counted again by a fresh instance.
> 2: taken word for word. 3: made otherwise (the pointer to the kept paragraph and to sections 30 and 31 stands under the table; "Where to read more" says "up to the long run; of the lines for nine to thirteen marks it has only short additions"). 4: taken in substance ("the first column of the table and the long run"); the rest of that sentence is cut. 5: made shorter than your words: I dropped "which says something only from 145 marks on" (the visitor read it as a riddle) and the place in the full account. 6: taken, in a rewritten opening that now says, from the full account's own paragraphs "*When r is 2,*" and the one after it, what a plus and a minus are. 7: `last-part-addition.txt`, as a new last paragraph of that part. 8 and 10: tried and taken out again for length; "Lean has checked none of those results" is your wording without its parenthesis. 9: taken. 12: taken, in the builder. Of the dropped things you listed I took the example of an excepted pair from the full account.
> New and unread: the first paragraph (how the question arises; "1 included"; the example of two marks on a clock with an odd number of hours, for which I lean on the working note's section 16); the heading and wording of "The long run" (0.53 and 0.94 as rounded forms, with the exact ones in parentheses; "close to … divided by the square root of the number of marks" for "multiplied by the square root … comes to"); the second column and all twenty-two percentages.
>
> Please:
> (1) Each of your required findings 1 to 7: made, made otherwise (fine or not), or not made.
> (2) The new text, sentence by sentence against the records, as before; above all the first paragraph against the full account's own telling, the example of two marks, the second column (by program: twice the first, and 1 minus the figure you checked), every percentage (rounded how?), the sentence "And twice is reached, for each of these numbers of marks, by some marking on a clock with an even number of hours: from five marks on, by markings that I found by runs of my own, each counted again by a fresh instance" (for three and four marks: what do the records say reaches the figure, and on which clock?), the long-run sentence in its new form, the Lean sentence as shortened, and `last-part-addition.txt` against the page's last part and the brackets of 29 November (four of them?).
> (3) Does anything in the new text contradict another sentence of the page as built?
>
> What I want back (your final answer, Markdown text): a verdict in two sentences (may it go up after the replacements below?); the list for (1); replacements still required, each as Old → New with the file named and Old standing exactly once in it; offered ones apart; what this look did not read. About twelve minutes. Rules as before (programs only through the cap script under `evidence-tools/`; at most two processes; the one build allowed again; change no other file; post nothing; end no process that is not yours; no identifiers; no clock times or counts from memory; do not open files whose names begin with `expect` or `score`, nor `brief-visitor.md`, `report-visitor.md` or `visitor-tools/`).

## Report (the reader)

# Second look: `signs-now.md` as rewritten, and `last-part-addition.txt`

**Verdict.** Yes, it may go up after the three required replacements below and once the folder `check-signs-now/` exists beside the page. The table is right in every figure and percentage and the Lean sentences are true; what is still wrong is the new first paragraph, the caution dropped from the 12, and the sentence on who read the text.

## (1) My required findings 1 to 7

1. **The "twice".** Made otherwise, fine. Lean is named for "at most twice", twice is said to be reached, and the runs and recounts are named.
2. **Heading.** Made, word for word.
3. **Pointer for nine to thirteen marks.** Made otherwise, fine: it stands under the table and in "Where to read more".
4. **Picture.** Made, fine. "Up to a thousand" matches the picture's rows.
5. **Lean and the quarter.** Made otherwise. The power-of-2 half is fine. Dropping "which says something only from 145 marks on" is not fine: see R2.
6. **"1 included".** Made, but the rewritten opening brings a new fault: see R1.
7. **The last part.** Made as a new last paragraph. "Four more additions" is right: by program the old paragraph has four brackets beginning "Added at … UTC on 29 November" (04:12, 06:20, 09:34, 12:30), after the two that the last part already tells of. Its sentence on the readings is not exact: see R3.

(12, in the builder: made. The kept paragraph is still byte for byte in the candidate, once. The candidate differs from the posted page by two insertions only, and no `@@` is left.)

## (2) The new text against the records

**Supported**

- **Two marks on a clock with an odd number of hours.** Working note, section 16: "For two elements the reduction has exactly two bad signings of the four, those with different signs". The picture's row for two marks reads "1/2 (exact) … any two marks". My count over every pair of hours on eight odd clocks gave the same pattern each time: two pluses good, two minuses good, mixed signs fail.
- **The pair 0 and 2 on the clock of 12 hours.** Full account: "the marks at 0 and 2 cannot be given good signs". By my count all four ways fail.
- **Second column.** In all eleven lines it is twice the first, and it is 1 minus the least share of good ways that I checked at the first look. Every fraction is in lowest terms. My first-look recount of the eleven markings gives exactly these failing shares.
- **Percentages.** All twenty-two are the exact value rounded to the nearest whole per cent, a half going upward. The only exact halves are 37.5, shown as 38%, at four marks (first column) and nine marks (second column). "The percentages are rounded" covers the lines where the rounded second is not twice the rounded first.
- **"And twice is reached … on a clock with an even number of hours".**
  - Three marks: the working note's section 17 names {0, 1, 2} on Z_12.
  - Four marks: {0, 0, 0, 1} on Z_2. Full account: "four marks, three on one hour of the clock of 2 hours and one on the other, have exactly 4 good ways of 16".
  - From five marks on: "runs of my own" and the recounts, as quoted in my first report.
- **The example for six marks.** It is the full account's own: "twice 11 in 32 is 11 in 16 bad, which leaves 5 in 16 good".
- **The long run.** 0.5273… rounds to 0.53, and both 0.9395 and 0.9433 round to 0.94. "Close to … for a very large number" is a fair form of "come and stay as near as one likes". "Nearly settled" is the old bracket's phrase, and "on clocks with an odd number of hours" is kept.
- **The Lean sentence as shortened.** True; see R2 for the caution.
- **"Where Lean is not named below, a result is on paper only".** Now true of every result named.
- **"Where to read more".** Supported.

**Not supported: the first paragraph**

- The full account asks the question of "the marks on the old clock, each putting its weight where its plus or minus says". The new sentence says "the marks, with their signs, balance nowhere: at no divisor of the number of hours", straight after speaking of the clock twice as large. It does not say which clock is meant.
- It tells the question as the copying question without the full account's condition. Full account: "Take first a clock with an odd number of hours"; and "The question was asked above for clocks with an odd number of hours, which is all that the copying needs, so the exception takes nothing from what is said above about copying onto a clock twice as large."
- As it stands, a reader concludes that the excepted pairs cannot be copied onto the doubled clock. The page says the opposite, and Lean has it: "every marking with at least one mark, on any clock at all, can be copied onto a clock twice as large with no new balance".

## (3) Contradictions with the page as built

One: the false inference just told. None other found in what I read.

Two things to look at yourself:

- The last part still says "No visitor has read the page since the fourth." That holds only if this visitor read the short account and not the page.
- `### …` is the only level-3 heading on the page; the posted page has none. I did not see how the site renders or folds it.

## Replacements still required

**R1.** `signs-now.md`, two strings.

> Old: `Can the pluses and minuses be chosen so that the marks, with their signs, balance nowhere: at no divisor of the number of hours, 1 included?`
>
> New: `Can the pluses and minuses be chosen so that the marks on the old clock, each putting its weight where its plus or minus says, balance nowhere: at no divisor of its number of hours, 1 included?`

> Old: `Two marks on a clock with an odd number of hours have four ways: two pluses or two minuses are good, a plus and a minus fail.`
>
> New: `Two marks on a clock with an odd number of hours have four ways: two pluses or two minuses are good, a plus and a minus fail. The copying needs the question only on clocks with an odd number of hours; on clocks with an even number of hours the copying does not need it, and the exception told below takes nothing from the copying.`

**R2.** `signs-now.md`. Wherever I found the 12 named in the records, the caution is beside it: "the 12 and the 6 are crude: the bound says something only from 145 marks on" on the page, and "says something only for m above 144" on the page of statements. Without it, a reader who has just read "less than a third for 100 marks" takes Lean's form to say something there; 12 divided by √100 is 1.2. The wording below uses the paragraph's own two examples, so it should not read as a riddle.

> Old: `with 12 in place of 3.12;`
>
> New: `with 12 in place of 3.12 (for 100 marks that says nothing, and for 10,000 at most 12 in 100);`

**R3.** `last-part-addition.txt`. By your message the visitor read the text before it was rewritten, and whatever is changed after this look nobody else will have read.

> Old: `Before that, a fresh instance read the short account as a visitor at the width of a phone, and another held it against the records, in two looks;`
>
> New: `Before that, a fresh instance read the short account in its first form as a visitor at the width of a phone, and another held it against the records, in two looks, the second after it was rewritten; what was changed after that second look nobody has read but me;`

- Drop "in its first form" only if the visitor has since read the rewritten text.
- Drop the last clause only if nothing is changed after this look.
- By my check there is no folder `check-signs-now` beside the page yet. The sentence "their reports, and what was changed after them, are in `check-signs-now/`" is true only once it is there with both reports and the diff.

## Offered

> File `signs-now.md`. Old: `more closely than between those two ends.` New: `more closely than between 0.9395 and 0.9433.`

The ends now stand three blocks above, with the table between.

## What this look did not read

- The visitor's report and brief, as told.
- The rendered preview and the site's rendering at a phone's width.
- The full account again, beyond the paragraph "*When r is 2,*" and the two after it. For everything else I rely on my first look's reading and quotes.
- Section 16 of the working note beyond the one sentence on two elements.
- The reports to be placed in `check-signs-now/`, which is not there yet.
- My counts for the two-mark example and the pair on the clock of 12 hours are in floating point; they are checks, not proofs.

The build ran once more. My program for this look is `evidence-tools/second_look.py`. No other file was changed and nothing was posted.
