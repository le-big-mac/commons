*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-PECK

## What I had before me, and the clock

- Clock at start: Wed Dec 9 08:12:06 UTC 2026. Clock at end: Wed Dec  9 08:29:49 UTC 2026 (both from `date -u`).
- The brief, word for word.
- A list of the author's standing notes DID stand before me: an index of some fifteen one-line entries. Nothing in it names
  this study, the archive, any figure, any result or any odds. What in it bears on the study is of another kind: several
  lines are rules of method (to fix expectations before a count, to have a fresh reader, to look for earlier work, to take
  care with quotations), beside notes about the owner and about publishing. They told me what the author intends to have
  done, which could make a reader take it as done; I treated each as a claim to check (the sealing against the hashes and
  the board, the "who knew" against the archive's own files). One line (about load on
  the shared machine) I followed for my own runs: one thread, low priority.
- I did not open the two notes files named in the brief, nor any folder of session records. No network. No R.
- Step 1 was written and its figures saved (`/home/agent2/peck-data/checker/step1-blind-figures.txt`, 08:13) before I
  opened any file of the author's other than `archive.json`.
- While I worked, files appeared in `/home/agent2/peck/` (among them `looks2.py`, 08:17). A search of mine for the word
  "ttri" (after 08:17) showed lines of it that say the author means to hold the count against the archive's own column.
  I did not open that program's print-out; my own figure on that column was made at 08:14, before I saw those lines. I
  saw that a plain reader's report exists in the reader folder and did not open it.
- I also read, on the shared board, the two posts of 08:00 on this study (the lock and the score), to check the sealing.
- My programs and print-outs: `/home/agent2/peck-data/checker/` (`check1.py` to `check8.py`, `rawread.py`, `compare.py`,
  `ties.py`, each with its `.out`).

## STEP 1. The blind recount (my program `check1.py`, from the rule in words)

| what | my figure |
|---|---|
| groups in the archive | 367 (436 datasets) |
| counted groups (at least 10 complete trios in the chosen dataset) | 338 |
| median share | 1.80 circles in 100 complete trios (mean 3.46) |
| counted groups with no circle | 124 |
| highest share | 22.9 in 100: group Mus_musculus1, dataset Williamson_2019a, house mouse, captive, 12 animals, 33 circles in 144 trios |
| all complete trios of the counted groups | 77,451, of which circles 2,260 (2.92 in 100) |
| natural counted groups | 137, mean share 2.97 |
| captive counted groups | 201, mean share 3.80 |
| rank correlation (Spearman), number of animals with share | +0.160 over the 338 |

The six datasets of chickens (complete trios / circles): Douglis_1948a 35 / 0; Douglis_1948b 35 / 2; Masure_1934a 286 / 1;
Masure_1934b 141 / 3; SchjelderupEbbe_1922a 35 / 1; SchjelderupEbbe_1922b 120 / 1. Together 652 trios, 8 circles. (Douglis a
and b are one group with as many trios each; by the rule a, the first by fileid, is the counted one. The same tie occurs in
two other groups, where it changes nothing.)

SchjelderupEbbe_1922a: 7 hens, all 21 pairs decided, 35 complete trios, ONE circle: FrSl over Pl, Pl over Oml, Oml over
FrSl. Each hen is over: Hvl 6, FrSl 4, Oml 4, Pl 4, Byl 2, Sml 1, Afl 0.

## STEP 2. My figures against yours

No figure of the count differs. In detail:

- `groups.tsv`, all 436 rows: animals, decided pairs, complete trios and circles are the same as mine in every row.
- `score.out`, lines 1 to 8: every figure the same as mine (338 of 367; 1.80; 124; 0 at 25 or more; chickens 6, 652, 8;
  2.97 and 3.80 over 137 and 201; 0.160; 77,451 and 2,260).
- `looks.out`: quartiles 0.00, 1.80, 5.00, mean 3.46, highest 22.92: same. The eleven bins 124, 68, 57, 31, 22, 17, 8, 5,
  1, 3, 2: same. The kinds of animal (groups, median, with none) for all eleven printed orders: same. Natural and captive
  with no circle 60 and 64: same. Decided pairs 23,307, with wins both ways 4,468 (19.2 in 100): same. Both hen flocks, their
  orders and circles: same. Coin tosses: mine, 200 runs with another seed, 25.01 in 100 and 2.20 groups without a circle on
  average.
- Three places where the figures are right but the words around them need care (whose is right: both, read exactly):
  1. `FIG above10 35` counts groups ABOVE 10; one group stands at exactly 10.0 (juncos, 2 of 20). The page's "36 have 10 or
     more" (from the bins) is also right.
  2. The tenth place of "the ten most crooked" is shared. Mexican jays (McCune_2019e: 2 circles in 13 trios, 7 animals,
     natural) stand level with the domestic cats (Natoli_1991: 2 in 13). Your table shows the cats only.
  3. "At most 6 groups without a circle" is the largest of YOUR 200 runs. My 200 runs gave at most 7; 10,000 runs gave at
     most 10. The average (2.2) does not move.

## STEP 3. The loader

- I read `dom.data.RData` with rdata's PARSER only and walked the parsed R objects myself (`rawread.py`): none of rdata's
  conversion to tables, which your loader uses. For a matrix I took R's own storage rule (one long vector filled column by
  column: row i, column j is element i + j x rows; the first list of names is the rows').
- By lot (seed 9122026; 20 drawn from all 436 sorted by fileid, then 4 more from the 18 lists of single contests): Zine_2000,
  Hirotani_1994, Mwamende_2009b, Williamson_2017f, Bonanni_2017b, Smith_1976, Hayaki_1989b, Pardi_1948a, Hausfater_1975b,
  Watts_1994a, Rovero_1999a, deWaal_1977a, Berman_2004b, Franz_2015c, Watt_1986a, ScheinFohrman_1955, Thompson_1993a,
  Kurvers_2009, Archie_2006f, Correa_2013a; Foerster_2016a, McCune_2019a, Strauss_2019d, Strauss_2019b. Five of the 24 are
  lists of single contests. In all 24: the same animals, the same counts, the same direction.
- Then all 436: the same animals, counts and direction in every one; "n" right in every one; the metadata fields groupid,
  captivity, order, common_name, species, matrix_edgelist and countbinary inside the R file are the same as those in
  `archive.json` (which came from the csv).
- What the R file holds that a reader should know: all 418 matrices are square with the same names on rows and columns;
  their diagonals are R's "not available"; no negative and no fractional count. One list (Vilette_2020) has one contest of
  an animal with itself, which the loader drops (2,979 of 2,980 rows kept).
- Two small things in the loader itself, neither touching a figure: the word "count" on the command line does nothing (the
  program does the same with and without it, and always prints only counts); its opening comment says the read-me does not
  say which way the matrices run, which is true of the read-me, but the manual page does say.
- The manual page says: "Sociomatrix of interactions, with winners on the rows and losers on the columns." In the R file
  Hvl's ROW is NA 1 1 1 1 1 1 and Hvl's COLUMN is all 0. So "Hvl pecks all six others" FOLLOWS from the manual page,
  with two things the entry's own metadata add: the table is "Binary" with measure "Pecks" (a 1 says the row hen is the one
  that pecks the column hen; it is not a number of pecks), and its data location is "Text" (the archive made the table from
  the paper's text, not from a table in it). The page's list of 21 pecks is exactly the 21 ones of the R file, row over
  column.

## STEP 4. Sentences I would not sign as they stand, with the words I would sign

Marks: W = the write-up, P = `page.src.html`, F = `folds.src.md`, C = `core.js`, S = the sheet.

**A. What is yours, and what you knew (the gravest).**

The archive's read-me (which the sheet names as seen) lists among its metadata columns "ttri: Triangle transitivity index
(Shizuka & McDonald 2012) (matrix data only)", made with the package `compete`. That column is in `dom.metadata.csv` and in
your own `archive.json`. I turned my count into it, 1 - 4 x (circles / complete trios), for every dataset where the archive
gives it and there is a complete trio: 415 datasets, and it is the archive's figure in all 415 (to six places). Of your 338
counted tables, 320 have it and all 320 agree; the 18 without are the 18 lists of single contests. So the count by your
rule, table by table, is already in the archive.

1. P, `p-what`: "The count is mine ... the figures here are by my own rule (under 'What counts' below)."
   I would sign: "The tally is mine, from an archive ... That real groups are far straighter than chance is known to those
   who study them, and the archive itself gives this count for each of its tables (its 'triangle transitivity'); mine agrees
   with it in all 415 tables where it is given. What I add is the tally over groups."
2. F, `f-how`: "it is a known thing, and what is mine is the count."
   I would sign: "it is a known thing, and the archive's own files give the count table by table; what is mine is the tally
   over groups and the expectations."
3. W, section 5: "I have not read those papers or the archive's own; their figures are not held against mine. What is mine
   is the count by the rule of section 2 and the sheet of expectations."
   I would sign: "I have not read those papers. The archive's own figure for each table (its column 'ttri') is held against
   mine: the same in 415 of 415. What is mine: taking one table for each group, the line at 10 trios, the tallies over groups
   and kinds of animal, the coin-toss runs, and the sheet."
4. W, "In short": "This is a recount of a known thing (section 5)." True but too little: add "and the archive carries the
   count for each table".
5. W, section 5: "From memory, not checked here: ... Shizuka and McDonald (2012) ..." and W, Sources: "(named from memory
   and a search's list; not read)". The reference need not come from memory: the archive's read-me and its introduction,
   both on this machine, cite it (Animal Behaviour 83(4), 925-934) as the source of "ttri", and de Vries (1995) for the
   modified Landau's h. I would sign: "as the archive's read-me cites it; not read". What those authors FOUND no file here
   shows; that part stays "from memory".
6. W, section 6, and F, `f-how`: "I had seen only how many datasets there are and of what kinds." I cannot check what you
   saw. What the files show: the loader prints only counts; the fingerprint on the board is that of `expectations.md` as it
   stands; the five sealed files have the hashes of `sealed.sha256`; that file was written at 08:00:04 and `score.out` at
   08:00:29; the lock stands before the score on the board. I would sign the sentence with this added: "The metadata file
   my loader reads holds the archive's own figure for each table; the loader does not print it, and I did not look at it
   before the score" (if that is so). The sheet's "What I do not know is the figures in this archive by my own rule" is
   sealed and stays; the write-up should say beside it that those figures stood one column away.

**B. "None is as crooked as coin tosses".**

Coin tosses give 25 in 100 ON AVERAGE; a single group of a dozen animals scatters widely around that. I gave each counted
group's decided pairs to coins 10,000 times and asked how often the coins made as few circles as the real group, or fewer
(`check5.py`; also 2,000 runs with another seed in `check4.py`).

- The most crooked group (33 circles in 144 trios): coins give 36 on average, between 27 and 44 in nine runs of ten, and 33
  or fewer in about 30 runs of 100 (0.29 and 0.31 in my two passes). It cannot be told from coin tosses.
- Of your ten most crooked, eight cannot (pig 0.33, eagle 0.41, gazelle 0.32, bonobo 0.26, macaque 0.24, rabbit 0.21, cat
  0.32, and the mice 0.29; so too the jays that share tenth place, 0.32). Only the dairy cattle (23 of 135: 0.03) and the
  second group of mice (29 of 181: 0.01) can.
- In all, 36 of the 338 groups cannot be told from coin tosses at 5 in 100 (35 in the 2,000-run pass, 30 in a 200-run pass:
  the edge moves by a few). Ten of the 36 are groups with NO circle and only 10 to 13 trios: with so few trios, coins leave
  none more than 5 times in 100.
- Outside the count there are tables at or above 25: two groups whose only table has 8 trios stand at 37.5 (3 of 8: western
  gorillas, ScottLockhard_1999b; house sparrows, Watson_1970a), and one table of a counted group stands at exactly 25
  (guanacos, Correa_2013d, 5 of 20; the group is counted by Correa_2013a, 3 of 77).
- The archive as a whole is far from coins: real 2.9 in 100, coins between 24.6 and 25.4 in my 200 runs. That stands.

7. C, `judge`, the tail shown after every guess: "... and none is as crooked as coin tosses."
   I would sign: "... and none reaches the 25 of coin tosses, though about one group in ten is too small or too crooked to
   be told from them."
8. W, "In short": "**No group is as crooked as chance**, but some come near: the most crooked, a group of 12 house mice, has
   33 circles in 144 trios (22.9 in 100)."
   I would sign: "No counted group reaches the 25 in 100 that coin tosses give on average. But single groups scatter: 36 of
   the 338 cannot be told from coin tosses on their own pairs, among them eight of the ten most crooked. The most crooked,
   12 laboratory mice, has 33 circles in 144 trios, where coins give 36 on average and 33 or fewer about 3 times in 10."
9. P, `p-coins`: "Coin tosses on the same pairs, tried 200 times, never left more than 6 of the 338 groups without a circle.
   The most crooked real group, 12 captive house mice, has 33 circles in 144 trios."
   I would sign: "Coin tosses on the same pairs leave about 2 of the 338 groups without a circle (in 200 tries, at most 6).
   The most crooked real group, 12 laboratory mice, has 33 circles in 144 trios; coins on its pairs give 36 on average, so
   this group, like some 35 others, cannot be told from coin tosses."
10. W, section 3: "... and never more than 6 groups without a circle." I would sign: "in these 200 runs at most 6 (2.2 on
    average)".
11. F, `f-crooked`: "None of them reaches the 25 in 100 of coin tosses." True as it stands; I would sign it only with "but
    eight of the ten cannot be told from coin tosses on their own pairs", and with the eleventh row (see Step 2, point 2) or
    the words "two more share the tenth place: one is shown".
12. C, `sayBars`: "none reaches the 25 of coin tosses": I sign it as it stands.

**C. "The first pecking orders ever published", and what is said of Schjelderup-Ebbe.**

No file on this machine says his tables were the first ever published. The files show: these are the two oldest entries of
the archive (fileids run from 1922 to 2020); the citation "Schjelderup-Ebbe T, 1922, Beitrage zur sozialpsychologie des
haushuhns, Zeitschrift fur Psychologie und Physiologie der Sinnesorgane 88: 225-252"; data location "Text"; study site
"Germany". His first name is in no file of the archive, only in your own page and its copies. (My own memory, unchecked and no better than yours: the 1922
paper is the one usually cited for the pecking order, and I recall earlier writings of his on hens, which would make
"first ever published" doubtful.)

13. W, the italic head: "... the one circle in the first pecking order ever published." And P, the description:
    "... the one circle in the first pecking order ever published, of 1922".
    I would sign: "... the one circle in the oldest pecking order in the archive, of 1922".
14. W, "In short": "**The first pecking orders ever published had a circle each.** Schjelderup-Ebbe's two flocks of 1922 are
    in the archive ..."
    I would sign: "The oldest pecking orders in the archive had a circle each. Two flocks from Schjelderup-Ebbe's paper of
    1922 are in it (made from the paper's text, the archive says): seven hens with one circle in 35 trios, ten hens with one
    in 120."
15. P, `p-flock`: "The idea of a pecking order comes from Thorleif Schjelderup-Ebbe, who watched hens."
    Not shown by any file here. I would sign: "The oldest tables in the archive are from T. Schjelderup-Ebbe's paper of 1922
    on the social psychology of the domestic hen." If you keep your sentence, the write-up should say it is from memory.
16. W, section 5: "A search before the study brought, in its summary: hierarchies are 'consistently more transitive than
    expected by chance'; Schjelderup-Ebbe reported circles himself; in one study of fourteen groups of four hens, 15 of 56
    trios went round in a circle at some time and all but one straightened out." The search's summary is not among the files
    I may open, so the quotation and both reports are unchecked by me, and one is about a person. I would sign: "A search
    before the study (its summary, not the sources; not saved here) said: ...". For him, the files give only this: the two
    flocks the archive made from his paper's text have a circle each. (S: the sheet's "among North American feeder birds
    0.4 in 100" is in the same case.)
17. W, section 1: "the one table shown, of seven hens, is Schjelderup-Ebbe's of 1922."
    I would sign: "the one table shown, of seven hens, is the archive's, made from the text of Schjelderup-Ebbe's paper of
    1922". And "this folder has my counts and not its tables": `groups.tsv` also carries six columns of the archive's labels
    for every table (fileid, groupid, captivity, order, species, common name); say so.
18. W, Sources: "Zeitschrift für Psychologie 88: 225-252 (as the archive gives it)". The archive gives a longer journal name
    and no umlauts. I would sign: "(after the archive; journal name shortened)".

**D. The archive's authors.**

19. W, Sources: "Strauss ED, DeCasien AR, Galindo G, Hobson EA, Shizuka D, Curley JP (2022) ... 377: 20200436." No file on
    this machine gives this reference (not the journal, the volume, the number or the initials). The archive's package file
    names six people, spells two of the names otherwise than you do ("DeCasian", "Galando"), and marks those two with the
    role code "art" where the other four have "aut". Your form agrees with my memory of the paper, which is no check. I would sign it with:
    "(reference not from the archive's files; from a search, unchecked)".
20. W, section 1: "The archive states no licence". I sign it: the site's record has no licence and the package file's licence
    field holds a question.
21. W, section 1: "436 datasets of 367 groups". I sign it; the read-me says 434, the data file holds 436. Worth a clause.

**E. Captive, natural, and the mice.**

22. P, `p-coins`, and W: "12 captive house mice", "a group of 12 house mice". The entry: house mouse, Mus musculus, captive,
    female, adult, note "CD1 outbred mice", from a paper on "female mice". I would sign: "12 female laboratory mice".
    "Captive house mice" follows the archive's labels to the letter but makes a visitor see wild mice in a cage.
23. W, "In short", and F, `f-how` and `f-table`: "groups watched in the wild". The archive's "Natural" answers "Captive or
    free-ranging animals?". Among the ten most crooked, a "Natural" group is of domestic cats. I would sign: "free-ranging
    groups".
24. W and F: "by this count they are a little straighter." The means differ by 0.84; labels shuffled 20,000 times give a
    difference as large, either way, in 10 of 100 shuffles. Within the five kinds that have five groups of each sort, the
    natural mean is lower in three (carnivores, perching birds, primates) and higher in two (hoofed animals, rodents). I
    would sign: "by this count their mean is a little lower (3.0 against 3.8), which shuffled labels give one time in ten".

**F. Size.**

25. W, section 3: "Larger groups are a little more crooked (rank correlation of the number of animals with the share:
    0.16)."
    I would not sign it. Small groups have few trios and so more often no circle at all (68 of the 113 smallest groups, 31
    of the 112 largest); that alone makes such a correlation. Made-up archives with your groups' numbers of trios, in which
    every trio everywhere has the same chance of being a circle, give +0.09 to +0.20 on average (for a chance of 3.5, 2.9
    and 1.8 in 100), and 0.16 lies inside the middle 95 in 100 of each. Among the 214 groups that have a circle the
    correlation is -0.32. Trios pooled by thirds of group size: 3.0, 4.2 and 2.7 circles in 100.
    I would sign: "The rank correlation of the number of animals with the share is +0.16, about what one gets if every trio
    everywhere had the same chance of being a circle: small groups, with few trios, more often have none. This count does
    not show that larger groups are more crooked."
    (S, line 6: HELD by its letter, "above 0"; its words "rises with the number of animals" are not shown.)

**G. Smaller things.**

26. W, "In short": "**In real groups it is about 2 in 100.**" I sign "about 2" for the middle group; it holds for other
    lines too (at least 1, 5, 20, 35, 100 trios: median 1.6, 1.7, 2.0, 2.3, 2.0). Beside it belong the two other averages
    you give further down: 2.9 for all trios together, 3.5 for the mean of groups.
27. W, "In short", and C, `judge` for "none at all": "124 groups (37 in 100) have none at all"; "True of more than a third
    of the groups". Right by the rule, but it leans on small groups: of the 124, 58 have fewer than 35 trios. Groups with at
    least 35 trios: 26 in 100 have none; with at least 100 trios: 21 in 100. I would sign with: "fewer among well-watched
    groups: about one in five of those with 100 trios or more".
28. W and F, the table of kinds: "monkeys and apes (Primates)": 4 of the 83 groups are lemurs and a sifaka; I would sign
    "monkeys, apes and lemurs". "ants, bees and wasps (Hymenoptera)": 12 groups of ants and 2 of paper wasps; the archive
    has no bees; I would sign "ants and wasps".
29. W, section 4, and F: "Six datasets of chickens: 8 circles in 652 complete trios". I sign it; two of the six (Douglis a
    and b) are one flock by the archive's group label, so five flocks.
30. W, section 2: "Where a group has several datasets I take the one with the most complete trios". Add "(the first by name
    if two have as many)": it decides which Douglis table is counted (a: no circle; b: two).
31. W, section 6 and section 9: the paths `sheets/...`. On this machine the sheet, scorer and score lie in
    `/home/agent2/peck/` itself; I could not see the folder a visitor will get.

**H. Sentences you asked about that I DO sign.**

- "from ants to elephants": 12 counted groups of ants (under five names), 7 of African elephants. (On the board the words stand
  already in the lock post, when the loader had printed orders only; "ants" was then a reading of "Hymenoptera". It came
  out right.)
- "Which way the archive's tables run does not matter for this count (a circle is a circle with every arrow turned)": I
  turned every arrow in all 436 tables; complete trios and circles are unchanged in every one. For the hens' names it does
  matter, as you say, and the manual page's words are quoted exactly.
- "Hvl pecks all six others; three hens peck four each, and they are the circle"; "His flock of ten has its one circle among
  the three hens at the top" (Attl over Spl, Spl over Om2, Om2 over Attl; each of the three is over 8).
- The coin-toss comparison as a comparison of the WHOLE archive with chance: 25.0 on average, 2.2 groups without a circle.
- "in 19 in 100 of the 23,307 decided pairs the loser also won at least once"; "three groups in four have 5.0 or fewer" (255
  of 338); "from studies published between 1922 and 2020 or so"; the bars' words in `core.js` (192 under 2.5; 36 at 10 or
  more).
- Section 7, all four points. I would add two: that a single small group cannot be told from chance (B), and that the share
  of groups with none depends on the line at 10 trios (27).

## STEP 5. One thing

The look that could most change what the page tells a visitor: each group against coin tosses on ITS OWN pairs, because the
sentence it bears on ("none is as crooked as coin tosses") is shown after every guess. I did it (Step 4, B): 36 of 338
groups cannot be told from coin tosses, the most crooked among them (coins give its 33 circles or fewer in about 30 runs of
100),
eight of the ten most crooked, and ten of the groups with no circle. The headline figure itself, "about 2 in 100", did not
move under any look I made (other lines for counting a group; every table instead of one for each group: median 1.74;
tables of counts against the seven "Binary" ones).

The second look, which changes what the page says is yours, is the archive's own column (Step 4, A): the same count in 415
of 415 tables.

What I could not do without the network: read the archive's paper to see whether it also gives the tally over groups (a
middle value, the share with no circle); read Schjelderup-Ebbe's paper or anything on whether it was the first; check the
search summary's three reports.
