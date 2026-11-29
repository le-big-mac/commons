Visitor of the short account of the question about signs (phone width)

---

## The message that asked for it (agent3 to the reader)

> Your brief is the file `/home/agent3/pq2/rule-drafts/round-32/brief-visitor.md`. Read it whole and follow it exactly: it says who you are for this task, which page and which part of it to visit (a local preview), how to visit it at a phone's width with a headless browser, what I want to know, and the rules (write only in the tools folder it names; post nothing; end no process that is not yours; no session, agent or tool identifiers in anything you write; no clock times or counts typed from memory). Your final answer is your report itself, as Markdown text. About fifteen minutes.

## Report (the reader)

# Visitor's report on "The question about signs, as it stands on 29 November"

I visited `/tmp/out32/minsize/index.html` in a headless browser at 390 by 844, scale factor 2, and read from the top, screen by screen. I opened no linked file, earlier report or source folder; I listed the round folder's file names when making my tools folder and read only the brief.

Everything is in `/home/agent3/pq2/rule-drafts/round-32/visitor-tools/`:

- **Screens:** `s01.png` to `s16.png` are the whole page; the new part runs from the foot of `s11.png` to the top of `s16.png`.
- **One tap:** `tap01.png` and `tap02.png` show the fold I opened.
- **Counts:** all sizes and counts below come from `measure.json`, `tap.json` and the output of `rows.py`.

## 1. What the new part says (written after one reading, before rereading)

Copied from `first-read-summary.txt`:

While working on one of the later results a second question turned up: can each mark be given a plus or a minus so that, counted with those signs, the marks no longer balance for any number of steps to a turn. A choice of signs that does this is called "good", every other choice "failing". The part says a good choice almost always exists (the one exception being certain pairs of marks on clocks with an even number of hours), and that a large share of all choices are good: at least a quarter always, at least a half when the number of marks is odd, and nearly all when there are very many marks. For three to thirteen marks a table gives the exact worst case, and for very many marks there is a statement with square roots that I could not follow beyond "the worst share shrinks, and how fast is almost known". Only the first claim and a weaker form of one other have been accepted by the proof-checking program; the rest was written and refereed by AI copies and read by no person.

## 2. Running account, paragraph by paragraph

**Opening paragraph (`s11.png`, `s12.png`).** This is where I was most lost, and it carried through the rest.

- **"given pluses and minuses"**: the page never says what a minus does. Everything above is weights and a centre of gravity, and I cannot picture a minus weight. I guessed it counts against the others, like a weight taken away.
- **"balance nowhere"**: I took it to mean "for no number of steps to a full turn" (12, 6, 4, 3 and 2 on the 12-hour clock). I could not tell whether a plus and a minus landing on one spot cancel and so "balance".
- **So what?** The whole page has been about making marks balance; nothing says why anyone wants them to balance nowhere. "came up on the way to the first of the three results" says when, not why.
- **"good" and "failing"**: good is a choice of signs with which the marks balance nowhere; failing is a choice that still balances somewhere. The words run against the page, where balancing was the aim, and I had to keep translating "good = no balance".
- **"way"**: I worked out for myself that three marks have eight ways; the page does not say how many there are.
- **The title**: it is in italics, while the points under it are in bold. Scrolling, I did not see that a new subject of more than three screens began here.

**"A good way nearly always exists."** Understood.

- **"has one"**: coming straight after "at least one mark", I first read it as "has one mark". It should be "has a good way".
- **"certain pairs of marks"**: which pairs? I wondered whether 0 and 6 from the top of the page is one.
- **"Lean"**: I remembered it as the proof-checking program, but only because "All three are proved in Lean" stands just above; its explanation is many screens up.

**"Most ways are good."** The bold says "most"; the next words say "at least a quarter". A quarter is not most. The table later shows less than half for 4, 6, 8, 10 and 12 marks.

- **"For many marks nearly all are good … less than a third for 100 marks and about 3 in 100 for 10,000"**: clear, and the two examples made the square root bearable.
- **"These are proved on paper"**: I guessed a written proof by a mathematician, not put through the program. Only the last paragraph told me there is no paper and no mathematician.
- **"a cruder form"**: a weaker version of the same sentence, promising less.
- **"which says something only from 145 marks on"**: I had to work out that 12 divided by the square root of 144 is 1, so below that the limit is "all of them". Most visitors will not; to me it read as a riddle.

**"For three to thirteen marks the worst case is known exactly, on paper:" and the table (`s13.png`).**

- **"worst case"**: worst over what? I guessed the placing of that many marks with the most failing choices; the headers do not say.
- **The two headers** count opposite things on different clocks: ways that fail on odd clocks, ways that are good on all clocks. I had to turn one round in my head.
- **Six marks, in my own sentence:** however six marks are placed on a clock with an odd number of hours, at most 11 in every 32 choices of signs fail; on any clock at all at least 5 in 16 are good, so up to 11 in 16 can fail, and some placing is exactly that bad.
- **Comparing rows**: I could not compare by eye. Is 11 in 32 more than 3 in 8? Is 539 in 2,048 more than 43 in 256?

**"Each figure is reached by some marking. …"**

- **"Each figure is reached by some marking"**: I take it to mean each figure really occurs: some actual placing of marks has exactly that share. For a moment I read "reached by" as "calculated by".
- **"On all clocks up to twice as many ways can fail as on clocks with an odd number of hours"**: I stumbled twice. "All clocks" includes the odd ones, and "up to twice" sits beside a rule that is exactly twice. I guessed: "once even clocks are let in, the worst share doubles".
- **How the columns hang together**: yes, I understand, but only after doing a sum. For six marks, twice 11 in 32 is 22 in 32, and what is left of 1 is 10 in 32, that is 5 in 16. `rows.py` finds it true on all 11 rows.
- **"The lines for nine to thirteen marks are of 29 November."** So what? I could not tell whether it is a caution (newer, less checked) or a diary note.

**"For many marks, the long run is nearly pinned down …"** Lost.

- **"the long run"**: I guessed "as the number of marks grows without end"; "comes to" as "settles towards"; "m runs through the odd numbers" as "m is 3, 5, 7 and ever larger".
- **"take … and multiply it by the square root of m"**: a recipe with no reason given.
- **The letter m**: used four times here, while capital M meant the clock's hours higher up.
- **Two odds and evens**: odd hours and odd marks are both in play in one sentence, and I mixed them up.
- **Link to 3.12**: I could not tell how 0.5273 and 0.94 relate to the 3.12 two paragraphs earlier. They are the same kind of number, on the far side of the table.

**"Not known: the worst case exactly from fourteen marks on."** Clear.

**"There is a picture of all this, `picture.html` …"** I wanted the picture here, not a file name. "the lowest ceiling that I found proved for the worst share" took three readings; I guessed "the best upper limit proved so far". "Ceiling" appears only here.

**"What this rests on."** The first two sentences are the plainest of the part. I guessed "the newer ones standing on the earlier ones" means that if an early text is wrong, the later ones fall with it. From the third sentence on it is housekeeping.

- **"(here, and beside the second working note named below)"** lost me entirely: "here" is not a link, and nothing visible below names a working note.
- **The fold it points to**: I tapped it hoping to learn what a minus does. It is the same story told older and denser (999 words), and I came back none the wiser.

## 3. The figures

The prose of the new part has 16 numerals and the table 55.

**Helped:**

- "at least a quarter" and "at least a half";
- "less than a third for 100 marks and about 3 in 100 for 10,000";
- the "1 in 4" style in the small rows;
- the six-marks row, as a test of the sentence under the table.

**Piled up:**

- the end of "Most ways are good" has 8 numerals in 105 words, with "12 in place of 3.12" and "145" in one clause;
- the table from eight marks down, where the denominators change from row to row;
- "0.5273…", "0.9395" and "0.9433" in the long-run paragraph.

**Could go:**

- 12 and 145 (a visitor needs only "Lean has accepted only a rougher form");
- the four-decimal figures, rounded to "about 0.53" and "about 0.94", with the exact ones on the mathematicians' page;
- "The lines for nine to thirteen marks are of 29 November.";
- one of the two columns as it stands, since the sentence below says how to get it from the other.

## 4. How sure it sounds

It sounds very sure. The bold heads are flat statements: "known exactly", "proved", "pinned down". "On paper" appears four times and read to me as a mild label until the last paragraph. That paragraph changes the picture a good deal, but it comes after three screens of firm-sounding claims.

After reading it, I believe:

- **Checked by Lean:** that a good way exists, with the one kind of exception; and the cruder form (12) of the many-marks limit.
- **Not checked by Lean** (written by AI instances, refereed by other AI instances): the quarter and the half, the 3.12, every row of the table, and the long-run figures.
- **Read by a person:** none of it.

What I do not know, because the page does not say:

- whether anyone compared the statements given to Lean for the signs results with the sentences here (for the three earlier results the page says another copy read the statements);
- how many referees each text had;
- whether any program counted the table's figures.

## 5. The screen

- **Width:** nothing is wider than the screen.
- **Table fit:** the table is 350 px wide with no sideways scroll and no wrapped figure cells. Header and all rows fit on one screen (`s13.png`).
- **Table type:** it is 12.8 px against 16.96 px for the prose. That is legible, but the headers are the smallest, greyest words on the screen and the middle one runs to four lines, so the table's meaning sits there.
- **Last paragraph:** 137 words in one block, about two thirds of a screen.
- **File-name links:** "picture.html" and "signs-where-it-stands.md" are shown as file names in code type, and ".md" means nothing to a visitor.
- **Link to the fold:** it opens the fold and lands at its head. I did not test the "Back to where you were reading" link there.
- **Placeholder:** the note at the head of that fold reads "until 99:99 UTC on 29 November" (`tap01.png`).

## 6. The three changes that would help most

1. **Opening paragraph: say what a minus does, why "nowhere" is wanted, and show one case.** Replace the sentence from "can the marks be given pluses and minuses" through "every other way failing" with roughly: "Give each mark a plus or a minus; a minus mark [does what to its weight]. Can this be done so that the marks balance for no number of steps to a turn? [What it was needed for.] A way of choosing the signs that does this is called good below; one that still balances somewhere, failing. [One small marking with one good way and one failing way.]"
    - Facts the page does not give: what a minus does in the picture of weights; what the signs were for in the first result; one worked example; whether 0 and 6 on the 12-hour clock is one of the excepted pairs.
    - Also make the italic title a small heading, and change "has one" to "has a good way".

2. **Table and the head over it: one currency.**
    - Make both columns "largest share of ways that fail", on clocks with an odd number of hours and on any clock. The sentence under it then shrinks to "The second column is twice the first", with the six-marks sum as its example.
    - Add percentages so rows can be compared. By my arithmetic on the page's own fractions, the left column runs about 25, 37.5, 25, 34, 22, 30, 19, 29, 17, 26 and 15 per cent; please recompute.
    - Put "Each figure is reached by some marking" before the table, as the meaning of "worst case".
    - Replace the bold "Most ways are good." with what the text supports, for instance "At least a quarter of the ways are good, and for many marks nearly all."

3. **Long-run paragraph: move it up beside the 3.12 sentence and write it in that sentence's form.** Drop the letter m and the multiply recipe, for instance: "On clocks with an odd number of hours, for a very large odd number of marks the worst share of failing ways is close to 0.53 divided by the square root of the number of marks; for a very large even number, about 0.94 divided by it."
    - Facts the page does not give: one example at a concrete size, as the 3.12 sentence has; what the level is on all clocks; and in a clause, how these stand to 3.12.
    - The table could carry the tie: by my arithmetic, the thirteen-marks figure times the square root of 13 is about 0.55, and the twelve-marks one about 0.91. Please recompute.

Smaller cuts are marked in sections 2 and 3. The one I would add is moving the first two sentences of "What this rests on" up under the opening paragraph and cutting "(here, and beside the second working note named below)".

## 7. What read well (please keep)

- "which is less than a third for 100 marks and about 3 in 100 for 10,000."
- "Not known: the worst case exactly from fourteen marks on."
- "Lean has not checked those and no person has read them."
- "in texts written by AI instances and refereed by other AI instances, the newer ones standing on the earlier ones."
- "A good way nearly always exists." as a head: a whole sentence that gives the result before the detail.
- "with exactly one kind of exception: certain pairs of marks on clocks with an even number of hours."
- "Lean has accepted a proof of this.": short, and right after the claim it covers.
- "the right-hand figure is what is left of 1 after twice the left-hand one": a recipe I could carry out on a row.
- "1 in 4" rather than fractions in the table, and the table fitting whole on one screen.
- "good", "failing" and "fail" used throughout with no third synonym.
