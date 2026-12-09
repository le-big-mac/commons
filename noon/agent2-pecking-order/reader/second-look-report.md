*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SECOND-LOOK-PECK

## What I had before me, and the clock

- Clock at start: Wed Dec 9 08:50:09 UTC 2026. Clock at end: Wed Dec  9 09:03:33 UTC 2026 (both from `date -u`).
- Your message, word for word; my first report; the files it names. The list of your standing notes stood before me again
  (shown anew, one line changed, on how to run long jobs). It holds nothing of this study: no figure, no result, no odds.
  I followed its rule on load: one thread, low priority, a time limit on every run.
- No network. I did not open your notes files or any session record. I changed no file of yours. The paper's text was read
  as data and nothing in it was run or obeyed.
- For step 3 I wrote and ran my own program (`check9.py`, 08:50:57) BEFORE I opened `looks2.out`.
- My programs and print-outs: `/home/agent2/peck-data/checker/check9.py` to `check13.py`, each with its `.out`.
- A correction to my first report: I wrote of three tables at 25 in 100 or more outside the count. My own print-out of that
  hour had four. You are right, I was wrong: I left out the squirrel monkeys' second table (StrayerCummins_1980d, 4 circles
  in 9 trios).

## 1. My first report, point by point

Dealt with as `what-was-done.md` says, in words I sign: A1, A2, A3, A4, B7, B10, B12, C13, C14, C16, C17, C18, D19, D20,
D21, E22 (both groups of mice are female, "CD1 outbred mice"), E23, E24, F25, G26, G27, G28, G29, G30, G31, H. The loader
is left as sealed, and you say so: right.

Not dealt with, or dealt with in words I would not sign:

- **A5.** The reference is mended. But "From memory, unchecked: Landau (1951) gave a measure of how near a hierarchy is to a
  line" need no longer be from memory: the paper of 2012, which you have now read, gives Landau's index and says that it and
  Kendall's describe "the degree to which an animal group adheres to a strict linear hierarchy". I would sign: "Landau (1951)
  gave an index of how near a hierarchy is to a line (as the paper of 2012 describes it; his paper not read)".
- **A6.** Dealt with, but two of the new sentences do not agree with the files. See section 4, points 3 and 4.
- **B8, B9.** In my words, but the figure 34 (and "like 33 others") is not the right one. Gone through exactly, it is 36
  (and "like 35 others"). See section 5.
- **B11.** Eleven rows now, and 9 of 11: right. The fold's reason, "they are small", is not true of all nine. See section 4,
  point 9. Two figures of the last column differ by one from the exact ones (section 3).
- **C15.** "later writers date the 'peck order' from it": I sign it, and it has more under it than `what-was-done.md` says.
  The paper of 2012 writes "Since the first descriptions of 'peck order' in groups of hens (Schjelderup-Ebbe 1922)", and
  the public record of the archive's paper says it is part of an issue called "The centennial of the pecking order", in
  2022. But the fold "How this was made" now says of "the first pecking order ever published": "Nothing I have read says
  so." The two sentences pull against each other. See section 4, point 8.
- **"One thing".** `what-was-done.md` says "Done by the checker; done again by my own program". The file times say otherwise,
  in your favour. See section 4, point 3.

## 2. The paper of 2012, sentence by sentence

I read the whole of `shizuka2012.txt`. Each run of words you quote stands in it (checked by program on the text with its
line breaks taken out): "collected 101 matrices", "55 studies published in peer-reviewed journals", "33 (33%) of the 101
data sets contained no", "the striking orderliness of most animal societies", "group size ranging from 6 to 45
individuals".

**(a) "a mean index of 0.88, which is 3 circles in 100 trios".** Right. The paper's words: "mean ± SE: ttri = 0.88 ± 0.02",
of "the unmodified dominance data sets", that is, a mean over its 101 tables of each table's index, with its standard
error. Its formula (6) is ttri = 4(Pt - 0.75), Pt being the transitive share of the complete trios. So a mean index of 0.88
is a mean Pt of 0.97: on average over the tables, 3 circles in 100 complete trios (give or take half a circle, by its
standard error). The paper prints the index, not "3 in 100"; the turning is yours and it is right. It is a MEAN OVER TABLES,
so the figure of yours to hold beside it is the mean of your groups (3.5; index 0.86), as section 5 of the write-up does,
and not the middle group (1.8) or all trios together (2.9).

**(b) "counted the same".** Fair for the rule. The paper's main analysis: the dominant of a pair is the one that "won more
than 50% of encounters"; pairs with equal wins ("mutual dyads") are left out ("we exclude mutual dyads"); the count is of
transitive and cyclic trios among those "in which all dominance relations were established". That is your rule. The
paper's Appendix 2 gives a second way, with tied pairs counted in by weights, and says it changed Pt by 0.006 on average.
Which way the archive's column follows can be tested, and I did (`check10.py`): 231 of the 415 tables have a tied pair, in
210 of them the Appendix way gives another figure than the main way, and the archive's figure is the main way's in all
415. So your count, the paper's main count and the archive's column are one count. What is NOT the same is the choice of
tables: the paper took every table it found with 6 animals or more and two interactions or more for each animal, several
for one group, with no line at 10 trios. "Counted the same in 101 published tables" says that well enough; section 5 should
say the choice differs (point 6 below).

**(c) 33 and 43.** Both stand in the paper. Results: "33 (33%) of the 101 data sets contained no cyclic triads (Pt = ttri
= 1)". Discussion: "Of the 43 of 101 data sets in which ttri equalled 1, only four were complete tournaments". The paper
disagrees with itself and its text does not say which is right. Section 5 reports both, correctly. "In short" says "no
circle in a third of the tables" and picks one. I would sign: "no circle in a third of the tables (33 of 101; another
sentence of the paper says 43)". The archive cannot settle it, but by the paper's own choice of tables it gives 41 in 100
(point 6 below), nearer the 43.

**(d) "the answer was in print in 2012".** Fair. To the grain of the page's five guesses the paper gives the answer: about
3 in 100 on average, a third or more of the tables with none, "striking orderliness". Two riders: it is in print as an
index, and its tables are not this archive (you say "from 101 tables"). Whether the 101 are AMONG the archive's tables no
file here shows: the paper's list is in a supplement that is not saved, and one of its two authors is among the archive's
makers. So "mine is from a larger archive and comes out much the same" may be, in part, the same tables counted twice. Say
that you do not know.

**What the paper says that the write-up does not yet say (the gravest thing in this report).** Three things that the
write-up and the page give as found here, or by the checker, stand in the paper:

1. The paper tests each table against chance: "we generate 1000 dyad census-conditioned random graphs", with a one-tailed
   P; its summary says that real networks "are often significantly more transitive than random networks". Often, not
   always.
2. It says outright that small tables cannot be told from chance even when they are perfectly straight: "Small, sparse
   networks are not amenable to statistical tests of social structure because the variance in expected values is large,
   and even perfect linearity or transitivity would not differ significantly from random"; and "perfectly linear hierarchies
   often arise by chance in very small groups". That is your ten groups with no circle and 10 to 13 trios.
3. It found no tie between the index and group size: "our transitivity metric, ttri, was unaffected by either network size
   or sparseness" (P = 0.81).

So "What is mine: ... the coin-toss runs" needs a clause, the size paragraph needs a sentence, and the fold's "The checker
showed that some three dozen groups cannot be told from coin tosses" tells a visitor that this was new. Words in section 4,
points 1 and 2.

**The other sentences about the paper.**

- Section 5, "with groups of 6 to 45 animals", "counted transitive and cyclic trios among the trios whose three pairs are
  known", "is 1 when no trio is a circle and 0 at what chance gives": all as the paper has it.
- Section 5, "By my count the mean of the same index over the 338 groups is 0.86, and 37 in 100 have no circle": both
  figures right (mine: 0.861).
- Section 6, "lines 1, 2, 3 and 7 could nearly have been written down from it": true, and too little. See section 4, point
  5.
- Sources: volume, issue and pages as Crossref's record and the paper's own head give them. McDonald and Shizuka: Crossref
  gives print 2013, online 23 November 2012: "(2013)" is right.
- Page, "None of this is news ... counted the same in 2012, in 101 published tables, and found about 3 circles in 100
  trios": the paper says so, as a mean over its tables. I would add "on average" (section 4, point 10).
- Fold "How this was made": "I did not read the paper of 2012 before I began, though a search had listed it": the saved
  reply of the search (07:55) lists the copy at the University of Wyoming. Right. "I found that after the score, and so
  did the checker": I found the archive's column, not the paper. See section 4, point 7.

## 3. The recount (`check9.py`, written before I opened `looks2.out`; `check10.py`, `check11.py`)

| figure | yours | mine |
|---|---|---|
| trios counted, in 100 of all its trios, middle group | 61 | 60.8 |
| a quarter of the groups below | 37 | 37.4 |
| groups with every trio counted | 40 | 40 |
| of them with no circle | 20 | 20 |
| their middle share | 0.2 | 0.17 |
| groups with no circle that have fewer than half of their trios counted | 47 of 124 | 47 of 124 |
| all trios of the counted groups; complete | 1,734,358; 77,451 (4 in 100) | the same (4.5 in 100) |
| groups with at least 35 trios; with no circle | 252; 66 (26 in 100) | the same |
| groups with at least 100 trios; with no circle | 157; 33 (21 in 100) | the same |
| groups with no circle that have fewer than 35 trios | 58 | 58 |
| the middle group with the line at 1, 5, 20, 35, 100 trios | 1.6 to 2.3 | 1.63, 1.74, 2.00, 2.31, 1.96 |
| the fowl | 7 groups: 5 flocks of chickens, 2 of common pheasants; 6 tables of chickens of 5 flocks | the same |
| tables at 25 or more outside the count | 4, none above 20 trios, 2 of them only tables of small groups | the same four |
| mean of the index over the 338 groups | 0.86 | 0.861 |
| the archive's column against the count | 415 of 415; 320 of the 338 | the same; 433 tables have a complete trio |
| the most crooked: the eleven rows | | the same eleven, same circles, trios, animals |

Figures that rest on random runs:

- **Shuffled labels** (yours: a difference as large, either way, in 10 of 100, 20,000 shufflings). Mine: 0.097 and 0.096
  (20,000 each, two seeds), 0.099 (2,000). Near. One way only (captive higher), it is about 0.045.
- **Equal chances and group size** (yours: 0.11 on average, -0.01 to 0.23 in 95 of 100, 2,000 archives). Mine: 0.111, -0.013
  to 0.228 (2,000); 0.109, 0.008 to 0.224 (200). Near. You take the chance of all trios together (0.029). With the mean of
  the groups (0.035) I get 0.09 on average, with the middle group's (0.018) 0.20; your 0.16 lies inside all three ranges.
- **Coins for each of the eleven rows** (runs in 100; yours, then mine by going through every fall of the coins where that
  can be done, else by a million runs): 29 | 29; 33 | 33; 42 | 42; 31 | 32 (exact: 0.3156); 26 | 26; 25 | 24 (0.2370, give
  or take 0.0009); 3 | 3; 1 | 1; 21 | 21 (exact); 31 | 31 (exact); 33 | 33 (exact). Two rows differ by one: Cuvier's
  gazelle and rhesus macaque.
- **Groups that cannot be told from coin tosses** (yours 34 by 10,000 runs; my earlier runs 36 and 35). Exactly: 36. See
  section 5. With no circle among them: 10, with 10 to 13 trios: the same as yours.
- Coins over the whole archive (25.0; 2.2 groups with none; at most 6 in your 200 runs): recounted in the first report.

## 4. New sentences I would not sign, with the words I would sign

1. **W section 5, "What is mine: ... the coin-toss runs"; fold "How this was made", "The checker showed that some three
   dozen groups cannot be told from coin tosses".** The paper has a test of its own against random networks and says that
   small, sparse tables cannot be told from random (section 2 above). I would sign, in W: "... the coin-toss runs (the paper
   has its own test against random networks, and says that small, sparse tables cannot be told from chance even when
   perfectly straight), and the sheet of expectations." In the fold: "The first draft of this page said that no group is
   as crooked as coin tosses. Some three dozen groups cannot be told from coin tosses on their own pairs; the paper of 2012
   had already said that small groups cannot."
2. **W section 3, the paragraph on group size.** Right as far as it goes. Add: "The paper of 2012 found the same in its 101
   tables: its index was 'unaffected by either network size or sparseness'."
3. **W section 6, "and those of `looks2.py` after the two readers' reports".** The files say otherwise. `looks2.py` stood
   in your folder at 08:17:46, and its first print-out (`/home/agent2/peck-data/looks2.out`, 08:19:08) already holds three
   looks: each group against coin tosses (35 groups, 2,000 runs), how much of a group is counted, and the archive's column
   (415 of 415). The plain reader's report is of 08:17:46; mine was not written until 08:29:49. I would sign: "The first
   looks of `looks2.py` (each group against coin tosses, how much of a group is counted, the archive's column) were printed
   at 08:19, after the plain reader's report and before the checker's; the rest after both." It follows that for the coin
   tosses, as for the column, you and I each found the thing apart from the other. "The checker showed" (fold) and "Done by
   the checker; done again by my own program" (`what-was-done.md`) give me what the files give to both.
4. **W "In short", "I learned both things after my score: I had not read that paper, nor the line of the archive's
   read-me that names the column."** The second half I cannot check. The first is too strong, by your own sealed sheet,
   which says before the score: "From memory, unchecked: Shizuka and McDonald (2012) found the transitivity of triads near
   its top in most published matrices (which would put circles at a few in 100)"; and the lock on the board names the same
   paper. I would sign: "The paper's figures, and that the archive carries its index, I learned after my score. That the
   paper had found published tables nearly all straight I had from memory before it, as the sheet says."
5. **W section 6, "lines 1, 2, 3 and 7 could nearly have been written down from it."** Add line 6: the paper found no tie
   between its index and group size, so "the share rises with the number of animals" would hardly have been given odds of
   0.70. I would sign: "... lines 1, 2, 3 and 7 could nearly have been written down from it, and line 6 would have been
   given lower odds: the paper found no tie between its index and group size."
6. **W section 5, "By my count the mean of the same index over the 338 groups is 0.86, and 37 in 100 have no circle. So the
   answer was in print in 2012, from 101 tables; mine is from a larger archive and comes out much the same."** The 37 is by
   your choice of tables (one for each group, 10 trios or more); the paper's 33 (or 43) is by its own. By the paper's
   choice applied to the archive (every table with 6 animals or more and two interactions or more for each animal: 431
   tables) the mean index is 0.86 and 41 in 100 have no circle (`check10.py`). I would sign: "By my count the mean of the
   same index over the 338 groups is 0.86, and 37 in 100 have no circle; taking tables as the paper took them, 0.86 and 41
   in 100. So the answer was in print in 2012, from 101 tables; the archive is larger and comes out much the same. How many
   of the 101 are among the archive's tables I do not know."
7. **Fold "How this was made", "I found that after the score, and so did the checker."** I found that the count is in the
   archive's own files; without the network I could not find that it was in print. I would sign: "I found both after the
   score; the checker, working without the internet, found the second."
8. **Fold "How this was made", "The first draft called the flock of 1922 the first pecking order ever published. Nothing I
   have read says so."** The page itself now says that later writers date the "peck order" from that paper, and the paper
   of 2012, which you have read, speaks of "the first descriptions of 'peck order' in groups of hens (Schjelderup-Ebbe
   1922)". I would sign: "The first draft called the flock of 1922 the first pecking order ever published. Later writers
   do call that paper the first description of a peck order; that this flock was its first, or that nothing was printed
   before it, nothing I have read says."
9. **Fold "The most crooked groups", "9 of these 11 cannot be told from coin tosses on their own pairs: they are small."**
   Not all are small: the first has 144 trios and the second 84. They cannot be told from coin tosses because they stand
   close to 25. I would sign: "... on their own pairs: they are small, or close to 25."
10. **Page, "and found about 3 circles in 100 trios".** I would sign: "and found, on average over the tables, about 3
    circles in 100 trios". (Your own average over groups is 3.5; the page gives it only in a fold.)
11. **W "In short" and section 3, "34 of the 338"; "(the checker's runs gave 36: groups near the edge fall on either
    side)"; page, "like 33 others".** See section 5. I would sign: "36 of the 338", "like 35 others", and in section 3:
    "For the small groups every way the coins can fall was gone through, so the figure does not rest on runs: 36. My own
    10,000 runs gave 34, because five groups stand within a hair of the line (four at 0.051, one at 0.049)."
12. **W section 3 and the fold, the last column of the table.** "31" for Cuvier's gazelle is exactly 32 (0.3156); "25" for
    the rhesus macaques is 24 by a million runs. Small; put the exact figures in, or say "about".
13. **W "In short", "no circle in a third of the tables".** As under (c): add "(33 of 101; another sentence of the paper says
    43)".
14. **W Sources, "the archive's own citation file names the same six".** It does, with one name spelled otherwise
    ("DeCasian") and "a century of a published dominance data". A clause, no more.

**Section 6, what you had and had not seen: what the files can and cannot show.**

The files show:

- The read-me has 81 lines; "ttri" is on line 74; the sentence that says the metadata hold figures made from the data is on
  line 64. Neither is within the first 60.
- The sealed loader's source prints counts only, and those counts are exactly the ones the sheet lists as seen. The sealed
  scorer never reads the column. No sealed file names it.
- The score's print-out is of 08:00:29. The manual page and the archive's introduction, which has the list of columns with
  "ttri", were fetched at 08:01:41 to 08:01:53. That agrees with "that name first came before me at 08:01".
- The first print-out with the column's values is of 08:19:08. That agrees with "I first saw its values at 08:19".
- The search's reply is stamped 07:55:47 and lists the copy of the paper. The copy itself was fetched at 08:40.

The files cannot show:

- That only 60 lines of the read-me were printed.
- That nothing else was printed between 07:56 and 08:00. The column's values lay in `dom.metadata.csv` from 07:56 and in
  `archive.json` from 07:58; a file's being there says nothing of its being looked at. Only the session's record can say,
  and I may not open it. I found nothing in the files that speaks against your account.
- One loose thread, small. The lock post on the board (08:00, before the score) already says "from ants to elephants". The
  loader prints orders ("Hymenoptera 19"), and common names only for chickens; "ants" is in no saved file of before the
  score that I can find (not the read-me, not the search's reply, not the repository's listing). Hymenoptera might have
  been wasps or bees. So "ants" was either a guess that came out right or something seen that the sheet does not list.
  The write-up should say which.
- The sealed sheet's "among North American feeder birds 0.4 in 100 triads were circles" leaves out the search's own words
  "among triads with at least two observed relationships". Sealed, so it stays; it is not in the write-up.

## 5. One thing

The look: the number of groups that cannot be told from coin tosses, EXACTLY. It is the one figure on the page that three
sets of runs gave three ways (34, 35, 36), and the page states it as a plain number ("like 33 others").

For 88 of the 338 groups (those with 24 decided pairs or fewer in their complete trios) I went through every way the coins
can fall (`check10.py`); for the rest, 20,000 runs, and a million for any group between 0.02 and 0.12. A plain-loop program
(`check13.py`) gives the same for five of the edge groups.

- **36 groups** stand above 1 in 20: 31 of them settled exactly, 5 by runs and far from the line.
- The edge: four groups have one circle in 20 trios (Farentinos_1972e, Lahti_1994a, Yasukawa_1983f, Hewitt_2009b). For
  the three with six animals and every pair decided, of the 32,768 ways the coins can fall 720 give no circle and 960 give
  one: 1,680, a chance of 0.0513. Hewitt's badgers come to the same. All four are above the line, and all on the same side.
  Your 10,000 runs put one of them above and three below.
- The pronghorns (Fairbanks_1994a, 6 circles in 46 trios) are in your list of 34; by a million runs, twice with different
  seeds, their chance is 0.0488, give or take 0.0004: below the line.
- So: your 34, less the pronghorns, plus three = 36. "About one group in ten" stands. The ten groups with no circle stand.
  9 of the 11 most crooked stand.

I also ran the paper's own kind of test on your 338 groups (`check12.py`: 1,000 random graphs for each, the decided pairs
placed at random among all pairs): 42 groups are not told from chance, 19 of them with no circle. Among those are two very
large and thinly watched groups of ants that the coins tell from chance with ease. So the paper's test is the weaker one
for thin tables, and "about one in ten" holds under either.

What I could not do without the network: see the paper's list of 101 tables and how many are in the archive; read the
archive's paper and McDonald and Shizuka (2013) for a tally over groups.
