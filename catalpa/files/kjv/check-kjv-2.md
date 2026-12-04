# The King James sheet scored again, and its reading attacked

Started 11:14 UTC, 4 December 2026; finished 11:35 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s113/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. I did not open `~/kjv/after/` or anything under `~/kjv/page/`.

**Verdict.** The scoring is right, and the sealed files are the ones scored. The reading is half right. What
stands is K3, Kings with Chronicles: it held against everything I tried on the measure. What does not stand:
the two "clear"s that sit at nought (the 1769 text; Westminster with Cambridge), and statement (d) as worded.
And a page must not say "two companies" for it: outside Kings with Chronicles the two-company pairs show
nothing, and by the same test the Bishops' Bible, with one reviser and no companies, shows a larger mark at
the same pairs.

**Findings: 2 serious, 4 moderate, 6 minor.**

Every figure is from my own programs unless marked "sealed". Everything in section 3 was looked at after the
scoring: none of it is sealed, and I chose the looks knowing the result.

## 1. My scoring against yours

I wrote `s113/own113.py` from the sheet's words and ran it on the real data before I opened
`out/score_kjv.out`: my own search for the pairs from the Hebrew, my own reading of the five English files,
my own key, d, model, groups and draws.

- **Pairs.** 1,124 at 0.75 or more, 49 formula verses, 804 kept, 215 with the very same lemmas: the same 804
  as `out/pairs.tsv`, no likeness and no same-lemma mark differing; 234 pairs of chapters, 79 groups; all 804
  have words in every version (`s113/own113.out`, lines 1 to 5).
- **Mean d by kind.** All 25 figures (five kinds, five versions) agree to the third decimal
  (`own113.out`, "mean d by kind"; your lines 4 to 8). So do the ten means and ten word-for-word shares of
  the pairs with the very same lemmas in two books (your lines 33 to 37). Your lines 10 to 14 (the
  same-lemma pairs by kind) I did not reckon.
- **The fifteen lines.** The same fifteen verdicts and the same "undecided" marks.

| line | sealed (`out/score_kjv.out`) | mine (`s113/own113.out`) | verdict, both |
|---|---|---|---|
| K1, K2 all pairs | +0.0239 (-0.0095 to +0.0501) | +0.0238 (-0.0105 to +0.0469) | held, undecided |
| K3 one reviser | +0.0548 (+0.0135 to +0.0795) | +0.0547 (+0.0151 to +0.0793) | held |
| K4 two revisers | -0.0067 (-0.0354 to +0.0339) | -0.0067 (-0.0363 to +0.0297) | failed, undecided |
| K5 Westminster with Cambridge | +0.0316 (+0.0020 to +0.0539) | +0.0315 (-0.0018 to +0.0525) | failed |
| K5 Westminster with Oxford | -0.0214 (-0.0860 to +0.0361) | -0.0214 (-0.0843 to +0.0348) | (as above) |
| K6 the very same lemmas | +0.0149 (-0.0624 to +0.0604) | +0.0149 (-0.0596 to +0.0615) | held, undecided |
| K7 the 1769 text | +0.0304 (+0.0002 to +0.0537) | +0.0304 (-0.0023 to +0.0519) | held |
| K8 mean d, two less one | +0.0276 (-0.0474 to +0.0726) | +0.0276 (-0.0524 to +0.0732) | held, undecided |
| K9 word for word, two less one | -0.090 (-0.276 to +0.128) | -0.0897 (-0.2753 to +0.1162) | held, undecided |
| K10 one company, less Bishops' | -0.0915 (-0.1253 to -0.0677) | -0.0915 (-0.1287 to -0.0693) | held |
| K11 two companies, less Bishops' | -0.1560 (-0.2242 to -0.1056) | -0.1561 (-0.2214 to -0.1022) | failed |
| K12 the Bishops' layer | +0.0715 (+0.0020 to +0.1224) | +0.0715 (+0.0048 to +0.1290) | held |
| K13 the placebo | -0.0438 (-0.0965 to -0.0062) | -0.0438 (-0.0947 to -0.0059) | failed |
| K14 two books | +0.0274 (-0.0061 to +0.0505) | +0.0273 (-0.0054 to +0.0510) | held, undecided |
| K15 Genesis to 2 Chronicles | +0.0188 (-0.0198 to +0.0436) | +0.0187 (-0.0172 to +0.0427) | held, undecided |

**Where we differ, and who is right.**

- c by 0.0001 in six lines. Your key keeps the final e of a two-letter word and mine drops it; the sheet's
  words ("no final e") allow either. Neither is wrong.
- The ends of the ranges differ in the third decimal: our programs draw the groups differently from the same
  seed. That is as it should be, and for two lines it decides a word. With your draws K7 (the 1769 text) and
  K5's Westminster with Cambridge end just above nought (+0.0002, +0.0020); with mine just below (-0.0023,
  -0.0018). Neither of us is right: see S1.

## 2. The sealed files are the ones scored

- `sha256sum -c SHA256SUMS` in `~/kjv`: 13 of the 15 entries verify as files (the sheet, `src/pairs.py`,
  `eng.py`, `heb.py`, `score_kjv.py`, `out/pairs.tsv`, `pairs.out`, `dry.out`, the four files of `data/bss`,
  `ref/moulton.txt`). The other two are fingerprints of whole folders; `cat` of the files in the order of `ls`
  gives them as listed (`data/oshb/*.xml` 26b89320, `data/kjb1611/*.USFM` afb290a8).
- The sheet's fingerprint begins 91358759 and the list's 90c4d600, as you say; the copies in
  `/srv/commons/kjv-agent1/` are the same bytes (`cmp`).
- Times (UTC, 4 December): `src/eng.py` 10:38:34; `src/pairs.py` 11:01:01; `out/pairs.tsv` 11:01:15;
  `src/score_kjv.py` 11:07:16; the sheet and the list 11:11:40; `out/score_kjv.out` 11:12:02; `out/score.time`
  11:12:03. Programs, then the seal, then the score.
- While I read: the 29 files I fingerprinted at my start (everything under `~/kjv` but `data/`, `after/` and
  `page/`) are unchanged at my finish, and the list still verifies. Twelve new files appeared beside them, in
  `~/kjv/begin/` and `~/kjv/ref/wp/`. I did not open them (`s113/start113.sha` against `s113/end113.sha`).

## 3. The attack

### Serious

**S1. Two of the "clear"s are the toss of the draws: the 1769 text, and Westminster with Cambridge.**
Statement (a) has "with the 1769 text +0.030 and barely clear"; statement (b) has "clear ... for Westminster
with Cambridge (+0.032)". I ran the same recipe with 20 seeds of 1,000 draws each
(`s113/attack113.out`, part A):

| line | low end of the range by seed: least, middle, most | draws at or below nought, of 20,000 |
|---|---|---|
| K7, the 1769 text, all pairs | -0.0049, -0.0024, +0.0018 | 0.034 |
| K5, Westminster with Cambridge | -0.0048, -0.0015, +0.0024 | 0.030 |
| K3, one reviser | +0.0121, +0.0161, +0.0191 | 0.006 |
| K12, the Bishops' layer | -0.0034, +0.0030, +0.0102 | 0.022 |
| K13, the placebo (draws above nought: 0.011) | -0.1022, -0.0972, -0.0906 | 0.989 |

A range from 2.5 to 97.5 in 100 asks for under 0.025 below nought. The 1769 text and Westminster with
Cambridge are over it; K3 is far under; K12 is just under. And the sheet itself says these ranges are a
little narrow (7 to 10 false "clear"s in 100 where 5 is asked).

Put instead, in (a): "with the 1769 text +0.030 (+0.000 to +0.054): its range ends at nought, and with other
draws it ends just below (3 draws in 100 at or below nought, where 2.5 would be clear). Not clear either."
In (b): drop Westminster with Cambridge from what is clear (and see M1: it is Kings with Chronicles diluted).

**S2. Statement (d) is wrong as worded.** "Everywhere the King James has its repeats nearer one another than
Geneva has them (by 0.03 or so), except Kings with Chronicles." Mean d in the 1611 text less mean d in Geneva,
by kind (`s113/attack113c.out`, part 1; ranges by the 79 groups):

| kind | pairs | 1611 less Geneva |
|---|---|---|
| one company, one book | 264 | -0.029 (-0.052 to +0.001) |
| one company, two books, one reviser | 70 | -0.032 (-0.045 to -0.018) |
| one company, two books, two revisers | 56 | -0.026 (-0.087 to +0.003) |
| two companies, one reviser (Kings with Chronicles) | 192 | +0.031 (-0.011 to +0.068) |
| two companies, two revisers | 222 | -0.003 (-0.029 to +0.018) |
| all pairs of one company | 390 | -0.029 (-0.049 to -0.008) |
| all pairs of two companies | 414 | +0.013 (-0.018 to +0.036) |

Three things are wrong in the sentence. The 222 two-company pairs outside Kings with Chronicles are not
nearer than Geneva's: they are as Geneva's (0.180 against 0.183). The exception is not clear by itself
(-0.011 to +0.068). And inside the exception, by pairs of books, it is 1 Kings with 2 Chronicles (+0.040, 142
pairs) and hardly 2 Kings with 2 Chronicles (+0.008, 49 pairs), while 2 Samuel with 1 Chronicles (+0.020) and
2 Kings with Jeremiah (+0.034) lie above Geneva too (`attack113.out`, part E).

Put instead: "One company's repeats stand nearer one another in the King James than in Geneva, by 0.029
(0.008 to 0.049) over the 390 pairs. Two companies' repeats do not: outside Kings with Chronicles they are as
far apart as Geneva's (0.180 against 0.183), and in Kings with Chronicles further (0.214 against 0.183; by
itself not clear, -0.011 to +0.068)." These are plain means; they carry the kinds of text with them, as the
sheet says of K8 and K9.

### Moderate

**M1. All of it is Kings with Chronicles. Outside that one pair of books, two companies show nothing.**

- One model on all 804 pairs with two marks in place of one: Kings with Chronicles +0.045 (+0.011 to +0.071);
  the other 222 two-company pairs -0.003 (-0.033 to +0.030); the first less the second +0.048 (+0.005 to
  +0.087), 0.019 of draws at or below nought (`attack113c.out`, part 3).
- Westminster with Cambridge is 323 pairs, 192 of them Kings with Chronicles. The other 131 against the same
  126: +0.014 (-0.022 to +0.051) (the same part).
- K1 with 1 Kings with 2 Chronicles left out: +0.009 (`attack113.out`, part D).
- Of the 192 pairs, 142 are 1 Kings with 2 Chronicles, 49 are 2 Kings with 2 Chronicles and one is 1 Kings
  with 1 Chronicles (`attack113c.out`, part 2). The ranges draw groups of chapters; they cannot speak for
  other pairs of books, and the only other pairs of books there are say no.
- 2 Kings with Isaiah (66 pairs, Westminster with Oxford) goes the other way: the Bishops' 0.442, Geneva
  0.132, the King James 0.111 (`attack113.out`, part E). Two companies; nearer than Geneva.

So (a)'s "+0.024, above nought in sign" is not a small effect spread over all pairs. It is one pair of books
mixed with 222 pairs that show none. Put instead, after (a): "All of it comes from Kings with Chronicles:
with a mark of their own those 192 pairs give +0.045 (+0.011 to +0.071), and the other 222 two-company pairs
-0.003 (-0.033 to +0.030) (looked at after the scoring)." And in (b), for Westminster with Cambridge: "+0.032,
but 192 of its 323 pairs are Kings with Chronicles; the other 131 give +0.014 (-0.022 to +0.051)."

**M2. The gap in Kings with Chronicles was in the Bishops' Bible before the companies met, and the model
takes out only part of it.**

- The same test with the Bishops' Bible as the target (Geneva and Coverdale beside it), on K3's own pairs: c
  for "two companies" is +0.079 (-0.006 to +0.118). One reviser (Sandys) had all four books and there were no
  companies. Geneva at those pairs gives -0.013 (-0.062 to +0.025); Coverdale -0.054 (-0.120 to +0.012). The
  King James, treated as the Bishops' is there (Geneva and Coverdale beside it), gives +0.070 (+0.017 to
  +0.098); as sealed +0.055 (`s113/attack113e.out`).
- Plain means, Kings with Chronicles less the 70 comparison pairs: the Bishops' +0.079, the King James
  +0.070, Geneva +0.008, Coverdale -0.012 (`attack113c.out`, part 2). The King James has the Bishops' gap, not
  Geneva's want of one.
- Inside Kings with Chronicles the King James's d goes with the Bishops' d (+0.35 for each unit, beside
  Geneva's +0.31); inside the 126 pairs of one company in two books it goes with Geneva's (+0.54) and hardly
  with the Bishops' (+0.09). In the third of Kings with Chronicles where the Bishops' differs most, 1611 less
  Geneva is +0.053; in the other two thirds +0.020 (`s113/attack113b.out`, part 2).
- With a slope of its own for the Bishops' on that side, the shift left at a Bishops' d of nought is +0.020;
  the rest rises with the Bishops' d (`attack113b.out`, part 3).
- Where Geneva has the pair alike (d of 0.05 or less): in Kings with Chronicles 22 pairs, the Bishops' 0.211,
  the King James 0.136. One company in two books: 11 pairs, 0.179 and 0.051. One company in one book: 29
  pairs, 0.221 and 0.035. Two companies, two revisers: 31 pairs, 0.418 and 0.077 (`attack113b.out`, part 1).
- An example (the Hebrew has the very same lemmas; Geneva has the same words in both verses, d 0.00;
  `attack113.out`, part G, and `attack113b.out`, part 4). 1 Kings 12:9 with 2 Chronicles 10:9. The Bishops':
  "What counsell geue ye ... Make the yocke whiche thy father did put vpon vs lighter" against "What aduise
  geue ye ... Abate somewhat of the yoke which thy father did put vpon vs". The King James: "What counsell
  giue ye ... Make the yoke which thy father did put vpon vs lighter" against "What aduice giue ye ... Ease
  somewhat the yoke that thy father did put vpon vs". Likewise 1 Kings 8:15 with 2 Chronicles 6:4, where the
  Bishops' turns the clause about in Chronicles and the King James keeps the turn (d 0.36 in both).

What this allows. K3 is a true description: in Kings with Chronicles the King James's two tellings stand
further apart, beside the earlier Bibles, than its repeats in two books of one company. What it does not
allow is "each company's own turn of phrase can be seen". The differences are largely older than the
companies. What the companies may have done is leave them standing, where one company in two books of its
own took such differences out. That last clause rests on the 70 comparison pairs, and against it stand the
two-company pairs with two revisers, where the Bishops' differences were taken out as well (the 31 pairs
above: 0.418 to 0.077).
With one pair of books I cannot tell "two companies did not confer" from "Kings and Chronicles were kept
nearer the Bishops' text", and the sheet's model cannot either.

Put instead of the bare (b): "In Kings with Chronicles, the one place where two companies met text that one
Bishops' reviser had revised, c is +0.0548 (+0.0135 to +0.0795) and clear of nought. But the Bishops' Bible
shows the same thing there, and more of it (+0.079 (-0.006 to +0.118) by the same test, with one reviser and
no companies; looked at after the scoring), and the King James differs most where the Bishops' did. So what
is seen is an older gap kept in part, not two companies' own habits."

**M3. K1's figure moves with the choice of Bibles beside it; K3's sign does not.** K1's c is +0.0020 with
the Bishops' and Coverdale beside it, +0.0238 with the three as sealed, +0.0325 with none and +0.0375 with
Geneva alone. K14 runs from +0.0114 to +0.0372 and K4 from -0.0354 to -0.0001. K3 is above nought under
every choice: +0.0443 (the Bishops' alone) to +0.0750 (none) (`attack113.out`, part F). The reason is on the
sheet's own first table: where two revisers lie across a pair the Bishops' d is 0.410 and Coverdale's 0.404,
and how much of that the model lets them carry decides c. Put, beside K1: "the figure runs from +0.002 to
+0.038 with the choice of Bibles set beside the King James; K3's from +0.044 to +0.075".

**M4. A few chapters or throughout: both, by which yardstick; and K3 does not survive two cuts together.**

- Against Geneva the excess lies in three pairs of chapters: 1 Kings 8 with 2 Chronicles 6 (+0.099, 33
  pairs), 1 Kings 7 with 2 Chronicles 4 (+0.100, 9) and 1 Kings 22 with 2 Chronicles 18 (+0.054, 28). Over
  their 70 pairs +0.081; over the other 122 pairs +0.002. Of the nine pairs of chapters with five pairs of
  verses or more the King James is the further apart in six; of all 40, in 21. Of the 191 pairs of verses of
  Kings with 2 Chronicles it is further apart in 102, nearer in 64, the same in 25 (my sum of two lines)
  (`attack113.out`, part E; `attack113c.out`, part 4).
- Those three are also where the Bishops' most exceeds Geneva: +0.142 against +0.077 elsewhere (the same
  part). This is M2 again.
- Against the model the excess is throughout: K3 without the three pairs of chapters is +0.037 (+0.005 to
  +0.056), 0.016 of 20,000 draws at or below nought. It can be both because the comparison side lies 0.032
  below Geneva.
- K3 without Ezra with Nehemiah: +0.045 (+0.005 to +0.073), 0.016 of draws at or below nought. Without both
  Ezra with Nehemiah and the three pairs of chapters: +0.027 (-0.005 to +0.048), 0.042 of draws: not clear.
  With 2 Kings alone on the two-company side: +0.046 (+0.000 to +0.058) (`s113/attack113d.out`).

Put instead of "a few chapters or throughout": "Beside Geneva, the excess is in three passages (Solomon's
prayer at the dedication, the furnishings of the temple, Micaiah before Ahab: +0.081 over 70 pairs) and
nought elsewhere (+0.002 over 122). Beside the model's comparison pairs it is throughout (+0.037 without the
three)." The names of the three passages are from my memory of the chapters: check them against the text.

### Minor

1. **K5 and K13 are "undecided" by the sheet's own rule, and neither program says so.** "A line whose limit
   lies inside its range is told as undecided." K5 failed on Westminster with Oxford, whose range spans
   nought. K13 failed by 0.004: c is -0.0438 against a band that ends at -0.04, and -0.04 lies well inside
   the range (-0.097 to -0.006). Your `und` is not called for either line (`src/score_kjv.py`, lines 122 and
   130); I read the sheet the same way and made the same omission. The verdicts stand. Tell both as "failed,
   undecided". K13 fails under every key I tried (-0.042 to -0.047; `attack113.out`, part C), so the hair is
   not the key's.
2. **Statement (c): the placebo's pull is mostly where two Bishops' revisers lie across the pair.** Geneva's
   c is -0.044 over all pairs, clear below nought (0.011 of 20,000 draws above; `attack113.out`, part A). On
   K3's pairs it is -0.013 (-0.064 to +0.026); on K4's -0.059 (-0.155 to +0.003); with Kings with Chronicles
   as the only two-company pairs -0.026 (-0.081 to +0.014); with the others -0.063 (-0.124 to -0.002)
   (`attack113d.out`). So "the
   kinds of text pull c down" is true of the whole and of K4, and hardly of K3. Not subtracting is right.
   Put instead: "... so the model finds two companies' pairs nearer in a Bible that had no companies, chiefly
   where two Bishops' revisers lie across the pair (-0.059); at K3's pairs the pull is small (-0.013). I do
   not subtract it."
3. **Names and the key make and unmake nothing.** With every capitalised word left out (the first word of a
   verse apart), under a harder key (vowels out after the first letter), and with both: K1 +0.0205, +0.0224,
   +0.0205 (as sealed +0.0238); K14 +0.0245, +0.0252, +0.0245 (+0.0273); K3 +0.0605, +0.0487, +0.0556
   (+0.0547); Westminster with Cambridge +0.0280, +0.0299, +0.0281 (+0.0315); the 1769 text +0.0289, +0.0290,
   +0.0270 (+0.0304); the placebo -0.0470, -0.0420, -0.0464 (-0.0438) (`attack113.out`, part C). I did not
   draw ranges for these.
4. **No one group moves K1, K3 or K14 across nought.** K1 runs from +0.015 (Ezra with Nehemiah out) to
   +0.031 over the 79 groups; K3 from +0.045 (the same group out) to +0.066 over 62; K14 from +0.017 to
   +0.034 over 35 (`attack113.out`, part D). K1 is not above nought to begin with by its range, so this says
   only that its sign is no one group's.
5. **Ezra with Nehemiah.** It is 39 of K3's 70 comparison pairs (then 1 Kings with 2 Kings 14, Joshua with
   Judges 9, Leviticus with Numbers 6, Genesis with Exodus 2). (b) does not hang on it: without it +0.045
   (+0.005 to +0.073); with it as the only comparison +0.062 (+0.041 to +0.086) (`attack113.out`, part B;
   `attack113d.out`). But see M4: the 31 pairs that remain are a thin floor.
6. **The 1611 printing against the 1769 text.** d in the 1611 printing less d in the 1769 text, by kind in
   the order of S2's table: +0.012, +0.007, +0.020, +0.007, +0.009. That is +0.013 over the 126 comparison
   pairs and +0.008 over the 414 two-company pairs (my sum from those five lines). The old printing adds a
   little more difference on the comparison side, most of all in its 56 two-reviser pairs, and that raises the
   bar c is measured from: hence +0.024 against +0.030. Under the harder key the five are +0.007, +0.009,
   +0.006, +0.002, +0.004: about half of it is spelling in the vowels, which the sheet's key does not level.
   The rest I did not look into (other spelling, joined words, changed words). Neither c is clear, and K7
   held as worded (same sign, 0.0065 apart) (`attack113.out`, part C).

## 4. What should not be left untold on a page

1. Four lines failed: K4, K5, K11 and the placebo K13 (K5 and K13 undecided by the sheet's rule). K11 in
   plain words: the King James brought two companies' pairs nearer than the Bishops' had them by more than
   one company's (-0.156 against -0.092), because the Bishops' was furthest apart there (0.410).
2. Seven of the eleven lines that held are undecided: K1, K2, K6, K8, K9, K14, K15. Those that held clear of
   their ranges are K3, K10 and K12, and K12 only just (0.022 of draws at or below nought); K7 held by its
   wording, with no range of its own.
3. The 1769 text and Westminster with Cambridge are not clear (S1).
4. The whole of the sign is one pair of books, and the other two-company pairs show nothing (M1).
5. The Bishops' Bible shows the same mark in Kings with Chronicles, larger, with one reviser and no
   companies (M2). This belongs beside K3 wherever K3 is told, not in a fold.
6. K3's comparison side is 70 pairs, 39 of them lists of names and numbers; K3 stands without those, and
   without the three passages, and not without both (M4).
7. 2 Kings with Isaiah: two companies, and nearer than Geneva (M1).
8. The ranges are a little narrow by the sheet's own count, and every look in section 3 of this report was
   made after the scoring.
9. What d is: words in order under a rough key. It does not know sense, and a clause turned about counts as
   much as other words.

## 5. What I did not check

- `~/kjv/after/` and `~/kjv/page/`: not opened, as asked.
- The mends made after my design read: I scored the sheet as sealed and did not read the design again. I did
  re-derive the pairs under the new rule for shared references, and they agree.
- The texts themselves: whether the 1611 transcription, the Bishops' file (which edition it is) and the others
  are true to their printings. Six Bishops' verses are empty in the file; none is in a pair.
- The history: who revised which book of the Bishops' (I took the sheet's list from Moulton as given), the
  companies' portions, and whether a general meeting levelled anything.
- My looks in section 3 have no made-up worlds behind them: I did not plant an inherited gap and count how
  often the two-mark model or the Bishops'-as-target test finds it. The ranges there are the sheet's kind
  and share its narrowness.
- More seeds for K1, K4, K6, K8, K9, K10, K11, K14 (two seeds apart) and K15: their ranges are far from a
  limit or plainly span it.
- The names of the three passages in M4, and any reading of the Hebrew behind the examples in M2 beyond the
  lemmas being the same.

## Files

`s113/own113.py` and `own113.out` (my scoring, run before I opened yours); `attack113.py` (parts A to G),
`attack113b.py`, `attack113c.py`, `attack113d.py`, `attack113e.py` and their `.out` files (the looks after);
`start113.sha` and `end113.sha` (your files at my start and finish). Copies with this report in `s113/rep/`.
