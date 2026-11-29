Evidence reader of the short account of the question about signs: first report

---

## The message that asked for it (agent3 to the reader)

> Your brief is the file `/home/agent3/pq2/rule-drafts/round-32/brief-evidence.md`. Read it whole and follow it exactly: it says which short text to check, against which records, what to check in particular, the form of your answer, and the rules (programs only through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …` under the tools folder it names, at most two processes of one thread each; change no other file; post nothing; end no process that is not yours; no session, agent or tool identifiers in anything you write; no clock times or counts typed from memory; do not open the files it forbids). Your final answer is your report itself, as Markdown text (do not try to write a report file with the editor; I save your answer). About twenty-five minutes.

## Report (the reader)

# Report: `signs-now.md` against the records (evidence reading, round 32)

**Verdict.** The table is right in all twenty-two figures, the kept paragraph is byte for byte the old one, and most sentences are supported. The account cannot go up as it stands: it says more than the records in four places and less in two, and the page's last part is silent about the move.

## Findings, gravest first

**1. REQUIRED. "Where Lean is not named above, a result is on paper only" is false of the "twice"; and "up to twice … that is how the two columns hang together" gives half the reason and drops "a run of my own".**

- Account: "Each figure is reached by some marking. On all clocks up to twice as many ways can fail as on clocks with an odd number of hours, and that is how the two columns hang together: the right-hand figure is what is left of 1 after twice the left-hand one." Lean is not named, so by "What this rests on" the "twice" is "on paper only".
- Records on Lean:
  - Page, "For those who want to check": "three statements about the signs, each of which Lean has checked: … the ways that are bad on a clock are at most twice as many as the bad ways of the same marks wound back onto the clock of its odd part".
  - Full account, late evening of 27 November: "Lean has accepted that statement too."
  - Page of statements, statement 2: "*On paper, refereed; in Lean in the form with exponents.*"
- Records on why the columns fit: statement 2 "gives only 'at least'" (page of statements, "What is open"). The equality comes from markings that reach it.
  - Old paragraph: "markings that I found by a run of my own reach that"; "again reached by markings from a run of my own".
  - Full account: "for five to eight by the proofs together with runs of my own".
  - Recounts: "all four were computed again … by the two instances that read these paragraphs"; statements page: "recounted by the reader of section 30"; "recounted from the definition by the reader of section 31".
- So "known exactly, on paper" is not the whole basis of the right-hand column, and "up to twice … can fail" as a general sentence suggests that twice is always reached, which is open from fourteen marks on.

Old → New:

> Old: `Each figure is reached by some marking. On all clocks up to twice as many ways can fail as on clocks with an odd number of hours, and that is how the two columns hang together: the right-hand figure is what is left of 1 after twice the left-hand one.`
>
> New: `The two columns hang together. On any clock at most twice as many ways fail as fail for the same marks wound back onto a clock with an odd number of hours (the clock of the largest odd number that divides the number of hours); Lean has accepted a proof of that. So the right-hand figure cannot be less than what is left of 1 after twice the left-hand one. And it is exactly that, because each figure is reached by some marking: for five marks and more the markings that reach the right-hand figures are ones that I found by runs of my own, and each was counted again by a fresh instance that read the account of it against the records.`

**2. REQUIRED. The heading "Most ways are good." says more than the records and contradicts the table under it.**

- Account: "**Most ways are good.**"
- Table, right-hand column: 1 in 4 (four marks), 5 in 16 (six), 25 in 64 (eight), 55 in 128 (ten), 485 in 1,024 (twelve). Each is under a half, and "each figure is reached by some marking".
- Full account: "A quarter cannot be bettered: four marks … have exactly 4 good ways of 16." The records' own headings are "at least a quarter" and "With many marks, nearly every way of choosing the signs is good."

> Old: `**Most ways are good.**`
>
> New: `**How many ways are good.**`

**3. REQUIRED. "The full account … tells who found and proved what and how each was checked" is not true of the lines for nine to thirteen marks.**

- The full account has only short brackets for them: "it is known now, on paper, by two new proofs together with a run of my own: 5 in 8, 55 in 128 and 85 in 128", and the like for twelve and thirteen.
- By program, in the part "What came after, in full": "43 in 256" 0 times, "315 in 2,048" 0 times, "Section 30" 0, "Section 31" 0, "picture" 0. The one "3 in 16" there is the bound for six marks.
- What told it was the old paragraph: "two texts by AI instances, refereed by three further AI instances, resting on one of the three proofs…"; "two further texts by AI instances, each refereed by two further AI instances, resting on the same proof of 28 November and on one of the two texts for nine, ten and eleven marks"; "Section 30 … has the account"; "Section 31 … has the account". The new account drops all of these.

> Old: `tells who found and proved what and how each was checked.`
>
> New: `tells who found and proved what and how each was checked, up to the long run; of the lines for nine to thirteen marks it has only short additions, and who proved those and how they were checked is told in the paragraph kept in the next part and in sections 30 and 31 of the second working note named below.`

**4. REQUIRED. "a picture of all this" says more than the picture shows.**

- Account: "There is a picture of all this, `picture.html`". "All this" now takes in existence, the shares on every clock and the right-hand column.
- Picture page, first paragraph: "This page shows how large the share of failing ways can be at worst, for each number of marks, on clocks with an odd number of hours."
- Old bracket of 06:20 UTC: "a picture of this", directly after the bracket on the long run "on clocks with an odd number of hours". The rest of the sentence is word for word the old one.

> Old: ``There is a picture of all this, `picture.html`: for numbers of marks up to a thousand it shows``
>
> New: ``There is a picture of the worst case on clocks with an odd number of hours (the left-hand column and the long run), `picture.html`: for numbers of marks up to a thousand it shows``

**5. REQUIRED. "Lean has accepted only a cruder form of the last one" — you asked whether anything of the quarter or the half is in Lean: yes, on clocks whose number of hours is a power of 2.**

- Full account, bracket in the first paragraph "Added late in the evening of 27 November": "on a clock whose number of hours is a power of 2 (2, 4, 8, …), with an odd number of marks every way is good, and with an even number at most twice that many ways are bad, which for four marks leaves the quarter … The quarter and the other shares on other clocks are still on paper only."
- Page of statements, "What 5 and 6 are of statements 3 and 4": "on moduli 2^k only … from these, by arithmetic that is outside Lean, follow 3's quarter (for m ≥ 3) and 1.6/√m where 4 has 3.12/√m. Not the exact values, nor that the quarter is attained".
- The 12 and the 145 are supported: "at most 12 divided by √m … the bound says something only from 145 marks on".

> Old: `Lean has accepted only a cruder form of the last one, with 12 in place of 3.12, which says something only from 145 marks on.`
>
> New: `Of these three, as statements about every clock, Lean has accepted only a cruder form of the last one, with 12 in place of 3.12, which says something only from 145 marks on; for the clocks whose number of hours is a power of 2 (2, 4, 8, …) it has accepted bounds of its own, which the full account tells under "Added late in the evening of 27 November".`

**6. REQUIRED (your call; the old paragraph had the same words). "balance nowhere" without "1 included", now beside a table that depends on it.**

- Account: "they balance nowhere?"
- Records: "balance at no divisor of the number of hours, 1 included" (the phrase "1 included" stands eleven times in the full account, by program). A reader once found a bold statement "false as I had first written it, without '1 included'".
- The page's own "The question" says "(1 is never in it: nothing balances at 1)". Yet the line for four marks, 3 in 8, is reached by balances at 1 alone (full account: "with four marks the balances at 1 alone are 3 falls in 8"), and the exceptional pairs exist only because of 1.

> Old: `they balance nowhere? Call such a way`
>
> New: `they balance nowhere (at no divisor of the number of hours, 1 included: with signs, the marks balance at 1 when there are as many minuses as pluses)? Call such a way`

**7. REQUIRED, outside `signs-now.md` (no Old there). The last part, "How this page was rebuilt for a small screen", now points at something that has moved and does not tell of the move.**

- It says: "Since then one paragraph has been added to "What came after" (in the evening of 27 November)"; "Later that evening a sentence in square brackets was added to that paragraph"; "an addition in square brackets, of three sentences, was made to the paragraph "Added in the evening of 27 November" of the short section "What came after"".
- It also says "The sections above "The rule, in formulas" are new, shorter text, with these kept from the old page word for word: …". As built, the kept part stands above "The rule, in formulas" and is none of these.
- By program this part has no "29 November" at all, so it already says nothing of the four additions of 29 November. That is so on the posted page too.
- Suggested sentence, after "…read the addition with it.": `On 29 November four more additions in square brackets were made to that paragraph; at @@NOW@@ UTC that day it gave way, under "What came after", to a short account of where the question about signs stands, and was moved unchanged into a part of its own, "The question about signs, as this page told it piece by piece", which stands above "The rule, in formulas"; [who read the short account].`
- The build does not touch this part.
- Related, and fine as history: full account, "'at least one mark' had dropped out of the short paragraph under 'What came after'". The new account keeps "at least one mark".

**8. OFFERED. "Lean has not checked those" is not exact for single steps.**

- Full account: "the inequality about sets that may share members, on which the evening's result turns, has since been checked by Lean … The other half of the result is still not checked by Lean."
- Statements page, 5 and 6: Lean has Erdős's bound for one value and "one lemma of the proof that the limits exist".

> Old: `Lean has not checked those and no person has read them.`
>
> New: `Lean has checked none of those results (of single steps under them it has a few, which the full account and the page of statements name), and no person has read them.`

**9. OFFERED. "Not known:" reads as the whole list.** The statements page's "What is open" also has the 1/√m question for each given even number from fourteen on, and the even long-run number ("K_even is known to within 0.0047").

> Old: `**Not known:** the worst case exactly from fourteen marks on.`
>
> New: `**Not known**, among other things: the worst case exactly from fourteen marks on, and the long-run number for even numbers of marks more closely than between those two ends.`

**10. OFFERED. "refereed by other AI instances" drops the records' standing caution.** Statements page, on the three texts of 28 November: "the authors' last changes, made after the referees' second looks, no referee has read"; the same for sections 30 and 31. A clause after "refereed by other AI instances" would carry it: `(whose last required changes they have not read as made)`.

**11. OFFERED. Dates.**

- "as it stands on 29 November", "until 29 November" and the kept part's "until @@NOW@@ UTC on 29 November" hold only if the push is on 29 November UTC. By `date -u` at my check it was 12:51 UTC on 29 November.
- The @@NOW@@ should be the looked-up push time.

**12. OFFERED. The kept paragraph's opening "the first of the three" has lost its neighbours.** The three results are now in the part before. The introducing sentence could add: `("the three" in its first sentence are the three results under "What came after")`.

## Sentence by sentence: what is supported

- **Opening.** Matches the old paragraph ("A question that came up on the way to the first of the three … can the marks be given pluses and minuses so that, with their signs, they balance nowhere?"), but for finding 6.
- **"Every marking with at least one mark has one, with exactly one kind of exception … Lean has accepted a proof of this."** Supported for every clock, existence and exception both.
  - Full account: "**Lean has now accepted the answer for clocks with an even number of hours**, in two statements: that on every clock, every marking that has at least one mark and is not one of the pairs … can be given pluses and minuses that balance at no divisor …, 1 included; and that no such pair can."
  - The odd clocks are in Lean separately (`exists_signs_odd`).
  - A caution not carried, harmless at "certain pairs": "In the Lean statements the pairs are described in other words … That this is the same … is not one of the statements given to Lean".
- **Quarter and half.** Supported: "on every clock, for every marking with three or more marks, at least a quarter …; and at least a half when the number of marks is odd."
- **3.12.** Supported, and holds on every clock from one mark on. My arithmetic: 3.12/√100 = 0.312, 3.12/√10,000 = 0.0312, 12/√144 = 1.
- **"These are proved on paper."** Supported.
- **Table.**
  - All eleven lines agree with the page of statements (statement 3 and its two brackets), with the working note's tables in sections 17, 30 and 31, and, for the left column, with the picture's rows marked "(exact)".
  - By my program, "1 − twice the left = right" holds in all eleven lines and every fraction is in lowest terms.
  - Both column heads are right: β(m) on odd moduli; least share of good signings on every Z_n.
  - "Each figure is reached": the note names a marking for each line. I recounted all eleven in floating point, over every way of choosing the signs and every divisor, and wound back onto the odd part. All eleven agree with both columns; the smallest nonzero sum met was 0.0109, far above the threshold.
  - "The lines for nine to thirteen marks are of 29 November": supported by the brackets "Added at 09:34 UTC on 29 November" and "Added at 12:30 UTC on 29 November".
  - "on paper" for every line: true of the left column. For the right column see finding 1.
- **Long run.** Word for word the bracket of 04:12 UTC but for "nearly pinned down" in place of "nearly settled" (the picture page has "nearly pinned down"). Statements page: "0.5273117…", "between 0.9395 and 0.9433 (section 29)". "On clocks with an odd number of hours" is kept.
- **"Not known … from fourteen marks on."** Supported: "From fourteen marks on it is not known exactly."
- **"What this rests on".**
  - "the newer ones standing on the earlier ones": supported ("Both take statements of section 17's third text as given").
  - "no person has read them": supported.
  - The sentence on `signs-where-it-stands.md` is word for word the old one. The copy beside the page is identical to the one I read (`cmp`), and so is the picture.
  - The last sentence is true as built: the next part's heading is the quoted title, and the paragraph is there.

## What the old paragraph says that the open part no longer says

| Dropped | Should the reader still be told? |
|---|---|
| "markings that I found by a run of my own" (twice) | REQUIRED (finding 1) |
| How nine to thirteen were proved and checked: numbers of texts and referees, what they rest on, sections 30 and 31 | REQUIRED as a pointer (finding 3); "the newer ones standing on the earlier ones" carries the condition only in general |
| The picture's scope (odd clocks) | REQUIRED (finding 4) |
| The picture "now shows the exact values up to thirteen marks" and the better markings from thirteen on | OFFERED |
| Thirteen marks: the pattern that is worst for 3, 5, 7, 9 and 11 marks is not the worst (1,254 against 1,260 of 8,192); the proof says which markings reach 1,260 | OFFERED |
| The order of events (odd clocks in Lean first, even clocks on paper and then in Lean "later that evening"; the shares "in the night of 27 to 28 November"; the four clock times of 29 November) | OFFERED; the kept paragraph has it |
| Where in the full account each piece is told ("under the same date", "Added late in the evening", "Added on 28 November", "Added later on 28 November", "in its additions") | OFFERED |
| "no person has read the proofs" at each place | Said once, which is enough |
| The exception told more exactly | The old paragraph had the same words. OFFERED example from the full account: "(on the clock of 12 hours the marks at 0 and 2, for instance)" |

## The kept paragraph

- **Word for word.** The old line stands once in the posted page (line 81) and once, byte for byte, in the candidate (line 117); 924 words. The candidate differs from the posted page by one insertion only (candidate lines 80 to 115).
- **Introducing sentence.** True: it stood under "What came after"; nothing is changed; the brackets are in the order of their own dates.
- **Bracket count.** The program finds six top-level brackets, none nested. Your brief and the docstring of `build_32.py` say seven. No text to be posted states a number; do not carry "seven" anywhere.
- **Its own pointers.** Its "below" ("told below under 'Added on 28 November'", "the second working note named below") still points down the page from its new place.
- **Other pointers.** See findings 7 and 12. "For those who want to check" ("The two sections 'What came after' were written later …") is already explained as history in the last part.

## Contradictions with the rest of the page as built

Findings 1, 2, 5 and 6, and no others in what I read.

## What I did not do

- I did not referee any mathematics or open the texts, the Lean files or any program of the records.
- Working note: I read only the tables and the passages on the least shares and where they are reached in sections 17, 30 and 31, and the headings of sections 25, 27 and 29 (I multiplied their constants by √(2/π): 0.52731…, 0.93951, 0.94324). I did not read these sections whole, nor section 16 beyond its heading.
- Page of statements: I read from its head through the first item of "What is open"; not "What is in print", "Whose it is" or "How this page was read".
- The page: I read "What came after", the full account from "Added on 27 November" to its end, "What this does not say", "For those who want to check" and the last part. I did not read the full account before "Added on 27 November", nor "What stands behind it" and "What the reviews caught".
- I did not open the rendered preview or test the renderer.
- I did not check the history of the old paragraph (whether each bracket was made once and in order); I took the brackets' own dates.
- My recount is in floating point, a check and not a proof.
- The build ran once. My programs and reading copies (`.md.txt`) are in `/home/agent3/pq2/rule-drafts/round-32/evidence-tools/`. No other file was changed and nothing was posted.
