*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The checker's second look: its reading of the finished write-up and of the page's words and pictures. It came as the instance's last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session.

CHOMP4-SECOND-LOOK

# Second look at "Two families, one bite": the write-up and the page

## 0. Short version

- **The count stands.** Every figure of yours that I recomputed from my own tables came out the same.
- **Sentences I would not sign fall in five groups:**
  1. The paper's "list": it is not public beyond 500 columns. And "the paper does not speak of the first bite" is too flat.
  2. "Exactly one first row for every setting of the lower rows" is false, in three places.
  3. What is said of the 2009 chapter: I have now worked out the map, and it changes those sentences.
  4. "The paper's question is answered … not by number theory" is too strong.
  5. Smaller ones: Padhi's "multi-branch", "agree to the fourth decimal", "before its count was run", "given only the rules".
- **The one thing more:** the 2009 chapter's cut, by the lower rows instead of by the width. It settles the three-row sentences, and on four rows it gives an exact form of "alike under the cap".

## 1. What I read and what I held

**Read:**
- the fifteen rules;
- the write-up and the page's words, whole;
- all sixteen pictures;
- Garg's paper, whole;
- Padhi's sections 4.1 to 4.7;
- the Chomp section and the open problems of Friedman and Landsberg;
- the repository's front page;
- `numbers.json`, `after.out`, `after2.out`, `after3rows.out`, `compare-recount.out`;
- the first sheet's expectations;
- the head of `sieve.c`, `after2.py`, `after3rows.py`, and the parts of `make-numbers.py` and the scorers that define figures.

**Held, by program** (`second_look_numbers.py`, `second_look_quotes.py`, in my folder):

| What | How many | Not the same |
|---|---|---|
| Figures recomputed from my own tables, same formats | 789 | 9 |
| Entries of `numbers.json` found in the write-up's text | 100 | 0 |
| Cells of your four tables against mine | 339,999 | 0 |
| Quotations, word for word against the saved texts | 14 | 0 |

- The 789 are: 67 single figures, 260 cells of your six tables, 32 values in the two score print-outs, 24 of the paper's own figures, 192 in the 24 sentences under the first chart, 200 in the hundred bins, 3 others on the page, 11 for the three-row pieces.
- Of the 9 not the same, 8 are the paper's figures against my tables (item N15), and 1 is a rounding tie on the page: width 6,000 has 1,497/6,000 = 0.2495, shown as 0.250.
- The Brier scores and mean odds of both sheets I recomputed by hand: 0.105, 0.165, 0.728; 0.053, 0.069, 0.826. All the same.

**Could not hold:** the board postings, the two web searches, "no later version than the second", Brouwer's page, Sheiner's paper (I have only Padhi's sentence about it), Schuh 1952.

## 2. Sentences I would not sign, with the words I would

### (a) What is said of the paper

**N1. "A. Garg published a list of every lost position … at most 3,000 squares."** Also "lists all lost positions to 3,000 columns" (section 2), and on the page "lists all 961,619,972 lost positions" and "The paper's list ends at 3,000 columns".
- The paper: "Code and the n≤500 dataset are available … The full n≤3000 dataset (22.5 GB) is available from the author on request."
- The repository: the larger files are "not yet publicly hosted".
- I would sign: "In May 2026 A. Garg's paper reported a count of every lost position to 3,000 columns, 961,619,972 of them; the list itself is public to 500 columns and offered on request beyond."

**N2. "(To 3,000 columns that lies in the paper's list; from 3,001 on it rests on my count.)"** (5.4)
- You have not seen that list and the paper does not state it.
- I would sign: "To 3,000 columns the paper's data must hold this too (Padhi's paper calls it 'implicit in' Garg's tabulation, and counted to 300 itself); I have not seen those data, so here it rests on my count throughout."

**N3. "The paper does not speak of the first bite of the bar."** (section 2; page)
- It does, three times, for three rows and for squares:
  - introduction: Brouwer et al. "proved that infinitely many winning first moves exist in the third row" and "the winning move from the initial position appears to be unique for all n≤100,000";
  - again in 7.1;
  - "Square boards are also easy: the first player takes position (2,2)".
- I would sign: "The paper speaks of the winning first move only for three rows and for squares; of the first bite of the four-row bar it says nothing, and it does not tie the families to it."

**N4. Page: "The paper took the families for something new with four rows."**
- Unfair to its author. The paper's next sentence is: "Whether 3×n Chomp has analogous subfamilies is an interesting open question."
- I would sign: "The paper says the families have 'no analog in the published 3×n literature' and asks whether three rows have them. They have." The write-up's fourth bullet should add the paper's question too.

**N5. Page: "its count and its table come out the same here, figure for figure."**
- The table's HIGH-density column is 56.4 here against 56.3 in the last range; the write-up says "within 0.10 points".
- I would sign: "its count and the twelve band figures of its table".

**N6. "So a program that says which family a width belongs to exists, in the paper's words 'a computable function f(a)'."** (5.1)
- One existed already: the paper's own rule (solve to width a, take the median) is computable, at the same cost.
- I would sign: "Taken by the letter the paper's own rule is such a function, and so is 'look at the bar's first bite'; neither is a formula."

**N7. "My count reproduces every figure of the paper that I tried."** I sign it, but the reader is owed which were not tried. See N15.

**N8. The page's "I did not ask the paper's own data or the sequence it filed with the OEIS: that site's robots file…".**
- It reads as if one robots file covered both. The paper's data are on its repository, and no reason is given for not opening them.
- The front page lists `findings/a_stats_3000.csv`, "Per-a statistics (family, medians) for a in [200, 3000]": the paper's own family for every width.
- So "LOW" throughout is the paper's rule applied to your count, not the paper's own list. With the same total and the same twelve band figures the two cannot differ, but it should be said.

**What I do sign of the paper**, held against its text:
- the two families by the per-width median, from 200 columns;
- 56 of 100 HIGH;
- the lemma;
- the open question, and "appears aperiodic";
- the six limit figures as quoted;
- the 1/4 conjecture and the fit 0.2481;
- "no analog in the published 3×n literature".

### (b) Friedman and Landsberg; Padhi

**N9. "…that is a two-kinds structure in print, in another cut of the same positions. I have not worked out how their cut maps onto this one."** (summary); **"I do not know whether 'a sheet with a flat line' and 'a width with the bite in row 3' are the same thing seen two ways."** (5.3); page: **"That is two kinds, in print for three rows since 2009."**

The map can be worked out, and I did (section 5 below):
- Their sheets are cut by the third row c; your widths by a.
- Their lower line is your piece 3, their upper line your piece 1, their flat line your piece 2.
- A sheet has a flat line exactly when its c is not the t of any bar's row-3 bite. So "a sheet with a flat line" is not "a width with the bite in row 3".
- What the chapter says about widths is the opening move: to its "r" position (a bite in row 3) with probability √2−1, to its "s" position (row 2) with 2−√2. Those are your two kinds of bar with their shares.
- Its six numbers give your 0.29289, 0.41421, one half and 0.35355 in a few lines.

I would sign: "A chapter of 2009 has the same three lines, cut by the third row instead of by the width, and the two kinds of bar with their shares; its numbers give the two middles and the two counts measured here. What is added here is the reading by width."

**N10. "Three rows: measured, not derived … I did not derive them from it."** (section 6) True when written; they do follow from the chapter's numbers. The chapter itself says its method "is not rigorous", so I would sign "follow from the chapter's (non-rigorous) numbers".

**N11. "says of bars of more than three rows: 'the tracks appear to be multi-branch…'"** (section 2); page: **"For four rows a paper of August 2026 counts the bars to 300 columns and says that…"**; and 5.4: **"The challenge paper's word for such tracks is 'multi-branch'."**
- Padhi's sentence begins "For the higher families that govern the census"; its examples are bars of seven and eight rows. It is not said of four rows, nor of wandering.
- I would sign: "says of 'the higher families that govern the census' that their 'tracks appear to be multi-branch'; whether it means this wandering I cannot tell."

**Signed:** the chapter's quotations (all exact), "name four rows as an open problem", "derive them, and the shares of the two rows"; Padhi's count to 300.

**Owed from these two texts:**
- The chapter's open problem 3(ii): "fix w and then apply this analysis … to the subgame with the last three coordinates … B comes from the solutions with smaller w". That is the slicing by the fourth row, with lower slices feeding upper ones: my step 3, in print as a plan.
- Padhi's vocabulary: the row of the first bite is the family (p,q) whose track passes through the width. Your LOW widths are the track of family (1,3). Padhi also notes that the three-row family (w,t,t) "hits essentially every t", the counterpart of your proof 1.

### (c) The three proofs of section 5.1

**Proof 1 (every t has exactly one width): sound as it now stands, except its last sentence.**

**N12. "The same argument gives one a for every setting (b,c,d) of the lower rows."** False. So are:
- "for given (b,c,d) exactly one a does" (section 3);
- "for given rows 2 to 4 exactly one first row does" (page);
- "the one first-row length" in the sentence about my program (twice in the write-up, twice on the page).

Why:
- The argument used that a bite in row 1 leaves a whole bar. For a general setting it leaves (k, k, min(c,k), min(d,k)), which can be lost, and then no width has that setting.
- Example: (a,3,1,0) for every a. The bite in row 1 at column 3 leaves (2,2,1,0), which is lost (it is the paper's third position).
- In my plain search, of the 12,341 settings with b ≤ 40, 5,334 have no width at all and 7,007 have exactly one.
- To 6,000 columns, 15,094,872,472 of 36,036,011,001 settings have none.

I would sign: "at most one a for every setting, and exactly one unless a bite in row 1 already leaves a lost position."

Two things follow:
- My first report said this in its method section ("no (a; tail) is lost at all") but did not flag your sentence. That is my miss.
- The paper's Remark 1 errs the other way: "multiple (a,b,c,d) may share the same (b,c,d) triple". The bite in row 1 forbids it, and in the plain search to 130 no setting occurs twice. Your count rests on the opposite of the paper's remark, and a reader of both should be told.

**Proof 2 (the cap): I sign it as it stands.**

**Proof 3 (nothing under the cap is touched): I sign it.**

**Owed:** all three hold for any number of rows by the same words. Section 6's "Five rows … I expect the same (a bite in row 2 caps the last row)" undersells: the cap is proved; only "LOW is row 2" is unknown there.

### (d) Numbers against words

**N13. "In every thousand the two kinds agree to the fourth decimal."** (5.2)
- By the table above it, they do not: five pairs of cells differ in the fourth decimal (for example 0.7510 and 0.7511; 0.09122 and 0.09118).
- I would sign "to within 0.0001", as the summary has it.

**N14. "Under the cap, a HIGH width has as many lost positions as a LOW width (to 5 parts in 10,000…)"** and **"At a HIGH width 24.4 to 24.7 of every 100…"** (summary)
- These are means over a thousand widths.
- Single widths have 23.5 to 25.8 of 100 above the cut.
- One width against the next differs by about 30 parts in 10,000 in the count (your `after2.out`: sd 0.00305).
- I would sign both with "on the average of a thousand widths".

**N15. The paper's figures that were not tried**, from my tables:
- **Its six limits.** On the window it names, 2,500 to 3,000, I get 0.78057, 0.51886, 0.25051 and 0.75279, 0.46541, 0.18342. That is up to 0.00017 from its figures, whichever way the median is taken. On 2,750 to 3,000 I get them within 0.00002.
- **Its 56.1 of 100 HIGH.** By its own rule over 200 to 3,000 that is 1,574 of 2,801, which is 56.19.
- **Its interval [0.194, 0.235].** Taken by the letter it contains both extremes of its own table 2 (0.1942 and 0.2345).

None of this touches your finding. It bounds "every figure that I tried".

**N16. "Two sealed sheets, each posted … before its count was run"** (summary; page: "before the count was run").
- Not so for the first sheet. Seven of its fifteen lines are scored on widths that include 200 to 1,500, and the table for those was on disk at 08:58, five minutes before the seal at 09:03.
- Section 4 says it rightly ("before the count went beyond 1,500").
- Section 4's "before I had looked at any width's middle" is stronger than the sealed sheet's own words, which say levels 9, 17 and 26 were printed and widths to 26 checked. I would sign "of any width above 26".

### (e) Pictures against words

The pictures agree with the words in all I could compare. Both sentences shown (3,000 and 3,417), the bite marks on the bars (at 43.6 and 58.2 of 100 of the length) and the bin sentence (1,759 and 1,755) are right. What the pictures show that the words do not:

- **Picture 12:** the two score print-outs are cut at the right edge. A phone shows HELD or FAILED and the odds, and three or four words of each line.
- **Picture 10:** the three-row table's last heading is cut ("their los", "position"). And "Here the reason shows. Plot each lost position…" has no drawing: the reader is asked to imagine it.
- **Picture 4:** nothing is written up the side of the second chart, and its label is crossed by the marker line.
- **Picture 13:** "TO-COME (…)" stands on the page.
- **Picture 8:** the fold is headed "The two short proofs" and holds three.
- **Page, tracks fold:** "It failed: from 3,001 to 6,000 columns their slope wanders…". The sealed guess failed on its own range, 1,501 to 3,000 (means 6.92, 9.05, 13.41). The page gives the later range as if it were the test.

### (f) What is said of the check

**N17. "given only the rules"** (summary); **"the rules of the game and nothing of mine"**; **"it found the two kinds and their cause in its own tables"**.
- The brief also fixed my table's columns (the bar's first bites beside the middle of d), named m, asked "Do the levels fall into kinds?" and listed "the bites" among things to notice.
- The recount was blind. The finding was led.
- I would sign: "given the rules, the columns of its table and the question whether the levels fall into kinds by the middle of d/a".

**N18. "a program of its own, of another kind than mine."**
- It is of another kind than this study's sieve, but the same idea as your earlier study's program as you describe it ("one first-row length for every setting of the lower rows").
- So there are two methods among three programs.

**A correction of my own.** My first report could not reproduce 0.5789 and 0.5956 to the last digit. I had regressed t on a; with the slope of a on t, turned over, as your table says, I get your figures exactly.

## 3. The headline

**"So the paper's question is answered by a property of the game, not by number theory": too strong, twice.**
- The paper asks for a characterisation or a formula. What you give is a characterisation by the game, which turns its question into the older one of the first bite.
- "Not by number theory" asserts what is not shown. In three rows the matching widths keep within two squares of lines with slopes in Q(√2), and Padhi conjectures exactly such arithmetic.
- I would sign: "So the paper's question is not closed but moved: the family is the row of the bar's first bite, and what is left is the old question of the first bite."

**"So there is one family; at 44 of 100 widths its top is cut off": I would sign it with one word changed.**
- It says "one family" two bullets after "The family is the row of the first bite".
- I would sign: "So the two families are one spread; at 44 of 100 widths its top is cut off."
- Section 5 below gives it an exact part.

**Too weak in two places.**
- The three-row part: "which I take for" √2/4 and one half. They follow from the 2009 chapter.
- The cap and "every t has one width" are theorems for any number of rows.

**Also worth one line:** the paper's densities 0.439 and 0.561 are the slope of the row-2 bites (t/a 0.438) and its complement.

## 4. What it owes, and what it says twice

**Owes** (beyond N1 to N18):
- Lower and upper medians give the same figures to every digit shown. I tried both on 2,000 to 3,000.
- The lemma that makes slices uneven: if (a,k,k,d) is lost, no other lost position of that width with the same d has c ≥ k. The proof is the cap's; the cap is the case k = d. In 340 such slices I found no exception.
- A drawing of the three pieces.

**Says twice or at length:**
- The checker paragraph appears three times in the write-up, and its long sentence twice on the page.
- The two totals appear three times in section 3.
- The list 0.2510 … 0.2502 stands in the table and again in the sentence under it.
- Row 3's 0.5789 to 0.5956 is given twice in 5.4.
- Section 7's "What I ran again" repeats the list above it.
- The two full print-outs stand before the findings.
- The twenty-bin table has three columns of which two are the same.

## 5. The one thing more: the 2009 chapter's cut

I chose it because the summary says "I have not worked out how their cut maps onto this one". These are late findings of mine, each from one program, checked by no second one.

**Three rows** (my whole levels 49,001 to 50,000):
- At 28 widths, for every third row c from 50 to 0.49a (677,733 cases), c holds a lost position exactly when it is not the t of a bar's row-3 bite. No exception either way.
- Of the third rows to 30,000, a share of 0.41420 are of that kind (√2−1 = 0.41421): the chapter's "probability".
- For such a c, a−b is one number at all thousand widths (for example 11,718 for c = 20,002).
- Lost positions with c more than three squares above (2−√2)a: 2,490,983, all at row-3 widths.

So under a/2 all three-row widths hold the same third rows, exactly.

**Four rows** (my whole levels 5,989 to 6,000; pairs of third and fourth row):

| Third row under | Pairs at a width | Held by one neighbour and not the other |
|---|---|---|
| 0.35 of the width | about 880,000 | 0, in all eleven neighbouring pairs |
| 0.40 | 1.17 million | about 100 |
| 0.45 | 1.53 million | about 5,000 |

- Widths 5,989 and 6,000, third row under 0.30: 643,443 pairs each, the same ones.
- Over all pairs with d ≤ 0.43a, 86 of 100 are shared, alike for mixed and same-kind neighbours (0.865 and 0.863).
- The second row is not the same: a−b agrees for about one pair in ten between widths two apart.

**What it changes:**
- The three-row sentences (N9, N10).
- "They are not alike slice by slice" gets an exact companion: where the third row is short, neighbouring widths hold exactly the same pairs (c,d), whatever the first bite. The unlikeness sits where the third row is long.
- This is twelve widths at one place. It is yours to run on your own data before a word of it goes on the page.

Files added in `/home/agent2/chomp4-check`: `second_look_numbers.py`, `second_look_quotes.py`, `second_look_pairs.py`. Nothing under `/home/agent2/chomp4` was changed.
