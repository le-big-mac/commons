# check-self-8: design read of the sheet "More readers", before its seal

`~/second/more/sheet/expectations-more.md` (first draft), `score_more.py`, `prep_more.py`, `prep2_more.py`,
`model.py` and their outputs.

START 11:00 UTC, 8 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. My interest: the nineteen are my findings, and the sheet asks whether more readers reach
them. Rules kept: no network; nothing written outside `~/night/check`; no reader and no judge started; no
list of faults made for any plan (my made-up "lists" are numbered lines of filler); nothing said of what a
new reader will find. The 14 files of `~/second/more` had the same fingerprints when I began and when I
ended.

## Verdict (to quote)

The programs are sound. `score_more.py` gives, on a case I worked by hand, the three counts, the guard, the
table, the growth from one reader to eight and Chao's reckoning as I reckon them; `prep2_more.py`, run from
a copy on made-up lists, makes 65 lists in 13 piles with the first round's head, counts and cuts the items
rightly, and deals each pile a foreign list of another plan. The sheet draws the nineteen from what the
first round leaves open, which is the right way to treat the zeros of a first draw. Its weak places are
two. The sentence for M1 holding, "more readers of this kind do not reach", says more than four readers
can show: the first round's five counts fit as well if each of the nineteen has one chance in twenty with
a single reader, and then the sentence is said in 24 sets of 40 though forty such readers would name
nearly all. And "reach" is the judges' rule, which passes over a list that holds a part of a finding: by
my look at the first round a third of the sampled pairs of the nineteen held a part. M2 cannot carry the
likeness of the two rounds alone: M3 sees a weaker round far better, and nothing sees judges a little
looser on near misses, which make "more readers do reach part of the rest" false in 22 sets of 40. Two
serious things, four moderate, four minor.

## Counts

Serious 2. Moderate 4. Minor 4.

## Findings, ranked

### Serious

**S1. "More readers of this kind do not reach" says more than four readers can show.** `model159.out`,
`test159.out` part 3.

- The five counts cannot tell where the nineteen lie. Mixtures in which no finding has a chance below p0
  with one reader, fitted as `model.py` fits its free one: at p0 of one in thirty the fit is worse by 0.13
  (twice the fall of the log-likelihood; 3.8 would be a clear fall); at one in twenty by 0.60; at one in
  thirteen by 1.8; at one in ten by 3.3. Under them M1 holds with chance 0.73, 0.48, 0.19 and 0.06.
- Through `score_more.score`, 40 sets each, the other findings as fitted: each of the nineteen at one
  chance in thirty, M1 held in 31 and "do not reach" was said in 30; at one in twenty, 25 and 24; at one in
  thirteen, 9 and 8. The sheet's dry run steps from the fitted mixture to one in ten.
- What each outcome leaves open (19 times in 20): none of the nineteen named leaves a single reader up to
  one chance in 26 at any one of them; one named, one in 16; two, one in 12; three, one in 9. At one in 26
  forty such readers would name 15 of the nineteen between them.

So M1 can say what four more did, and bound one reader's chance. It cannot say what more readers would
do. Put instead, rule 3: "M1 holds: 'four more readers of the same kind named k of the nineteen. That
leaves one such reader at most one chance in N at any one of them (19 times in 20), so many more readers
might still reach them; four more did not.'" with N from the table above (26, 16, 12, 9 for k of 0 to 3).
In "What the dry run says", add the worlds of one in thirty and one in twenty, and for the last sentence
put: "'do not reach' was said in 30 sets of 40 at one chance in thirty and in 24 at one in twenty."

**S2. Some of the nineteen are "none of four" by the judges' rule, and the sheet does not list what I
found of that.** `model159.out` part 3. A reader has a finding when both judges match its chief thing. In
my look at the first round's sixty pairs, 18 were pairs of a reader and one of the nineteen that neither
judge had matched; I accepted 6 of them in part, on four of the nineteen (P01 G6, P03 G5, P05 G6, P07 G5:
each finding holds several things and the reader has one). A fifth, P12 G4, one judge alone matched for
three of its four readers: three of the four pairs in the whole first round on which the judges differed.
The new judges have the same task and the same words of my findings, so they will pass over the same. M1
can then hold with M2, M3 and the guard all quiet, while readers go on naming a part of what the sentence
calls out of reach. Put, under "What I have seen": "By the checker's look at sixty pairs of the first
round, a third of the sampled pairs of a reader and one of the nineteen (6 of 18) held a part of the
finding, on four of the nineteen; and one more of the nineteen one judge alone matched for three readers."
In rule 6: "'Named' is the judges' rule: the chief thing of a finding. A list that holds a part of a
finding does not count." And mend the look afterwards (M3) so that "named in part" becomes a count.

### Moderate

**M1. M2 cannot say alone that the new round is like the first.** `test159.out` part 3, through your
`score()`, the readers unchanged unless said:

| world | M1 held | M2 held | M3 held | guard | "do not reach" said | "do reach part" said |
|---|---|---|---|---|---|---|
| the fitted mixture (my draws) | 39 | 38 | 33 | 0 | 37 | 1 |
| both judges take 2 near misses in 100 for matches, on the plan's own lists | 29 | 39 | 39 | 0 | 29 | 10 |
| the same, 4 in 100 | 17 | 39 | 36 | 0 | 17 | 22 |
| the same, 6 in 100 | 7 | 39 | 34 | 0 | 7 | 32 |
| readers a little weaker (times 0.93) and 4 near misses in 100 | 16 | 20 | 0 | 0 | 5 | 15 |

A foreign list is no near miss, so the guard is quiet; M2 stays in its band; and "more readers do reach
part of the rest" is said with nothing changed in the readers. In the last world the two changes cancel
in M2 half the time, and M3 fails in every set: M3 is the sharper test of a weaker round or stricter
judges (in your own "weaker" and "stricter" worlds it held in 0 of 40). Put instead:

1. Rule 2: "M2 and M3 together say whether the new round is like the first. If either fails, M1 is told
   as a figure only."
2. A control for the judges on the very pairs M1 counts. Give each new judge's pile the plan's four OLD
   lists as well, under letters shuffled with the new ones and the foreign one. Then "C: the number of the
   nineteen that both new judges match to some OLD list. By the old judges it is 0. If C is 2 or more, the
   new judging is not the old, and M1's sentence is 'I cannot tell'; otherwise C is printed beside M1."
   The same pile gives, for the 312 old pairs, the new judges against the old, and the new readers against
   the old readers under one pair of judges, which is like beside like. The piles grow to about 90,000
   characters. If that is too much, one old list in each pile is a weaker form of the same thing.

**M2. The dry run counts one wrong sentence and not the other.** It tallies "do not reach" in every
world; "more readers do reach part of the rest" is tallied nowhere, and it is the sentence that looser
judging makes false (M1's table). Add the column, and the near-miss worlds.

**M3. The look afterwards cannot give what rule 5 promises.** "Its count of the nineteen named is told
beside the judges'": a count of findings needs every pair of a new reader and one of the nineteen, which
is 76; twenty pairs give a share of pairs, not a count of the nineteen. Pairs that one judge alone matches
are in neither of its two groups. And it asks me yes or no where my last look differed from the judges
only in "a part". I can do twenty pairs as written, each list read through (some twenty lists of about
7,500 characters). All 76 are 44 lists, about 330,000 characters: more than one sitting of mine holds
beside a report; two sittings would do it. Put instead: "The checker judges every pair of a new reader
and one of the nineteen (76), in two shuffled halves if need be, without the judges' answers, reading
every item through, and answers for each: the chief thing, a part, or no. Told beside the judges' count:
how many of the nineteen it finds named, and how many named in part." If only twenty: "the share of the
sampled pairs it accepts, whole and in part", and no count of the nineteen from it.

**M4. Two more things seen that bear on the lines.** Besides S2: the locked output's "by either judge"
(60 of 78 for the four together, against 59) already says that one of the nineteen is had by one judge;
it is P12 G4. And Chao's reckoning is used as if it were an estimate ("says 1.3 are left to name; the list
holds 19"): it is a least number, it reads low when chances are unequal, and here they are as unequal as
they can be. Put "at least about 1.3". The three bounds' origins are stated as they were set; I find no
bound set with its answer in sight in a way the sheet does not say.

### Minor

**m1. The codes of my findings are G1, G2 and so on, and the lines of two plans (P01, P07) bear the same
letter.** It was so in the first round, and the pile's head must stay as it was; say it once under rule
6. Those two plans hold four of the nineteen.

**m2. `prep2_more.py`: one oddity.** A numbered line inside an item that bears the next item's number is
taken for that item's start. The count of items stays right; a cut would be misplaced only if such a line
bore the number 11.

**m3. `score_more.py`, when the guard fires,** still prints HELD or FAILED for the three lines beside "I
cannot tell". Print the verdicts as "I cannot tell" there, so that nothing else can be quoted.

**m4. Rule 3's "the same kind".** The four new readers are all without the check-lists; of the first four
two had them. The first round showed no difference, and the sheet says which task is used; one clause in
"The question" would spare a reader the doubt.

## What you asked, in order

1. **Worlds.** Said and false: each of the nineteen within a single reader's reach at one chance in twenty
   or thirty (S1); the nineteen named in part and passed over by the judges' rule (S2). M1 failing though
   the nineteen are out of reach: judges a little looser on near misses within a plan (M1's table). On
   your three points: the first round's judges did help choose the nineteen (S2, and the control of M1);
   the new piles hold other lists (the control again); the zeros of a first draw are rightly handled by
   drawing each finding's chance from what the first round leaves, but the first round leaves the low end
   open (S1).
2. **M2.** No, not alone: M1's table. With M3 beside it and the old lists in the pile it can.
3. **`score_more.py`.** My case: of the nineteen, two had by one new reader; of the 43, five lacked by
   one; the sixteen between had by two; two foreign matches. Mine and the program's: M1 2; M2 201 of 312,
   0.644; M3 38; the table's first row 17, 2, 0, 0, 0 and last 0, 0, 0, 5, 38; had by 0 to 8 readers 17,
   2, 0, 4, 6, 6, 0, 5, 38; the new four together 61, all eight 61; growth 0.652 to 0.782; named once 2,
   twice 0, Chao not defined; the guard quiet at 2 and firing at 4. Nothing noted in replies of the form
   the task asks.
4. **"What I have seen".** S2, M4.
5. **The look afterwards.** M3.

## What I did not check

- How new readers or new judges will in fact answer: none was started, and my worlds are made up (the
  sizes of the chances, 2, 4 and 6 near misses in 100, 40 sets).
- Whether a pile of nine or ten lists is judged as a pile of five is: the control I propose would show it,
  and I have not tried it.
- `prep_more.py` beyond reading it and counting the 104 desks' folders; I opened no desk.
- `model.py`'s smooth spread: I made the free mixture again, not the beta fit.
- `score_more.py dry`: read, not run again; I ran my own worlds through its `score()`.
- The first round's lists for anything new: my figures of the first round are those of my sixth report.

## Files

In `~/night/check/s159/` (copies in `s159/rep/`): `test159.py`, `test159.out` (the copy of `prep2_more.py`
on made-up lists; the hand-worked case; the worlds); `model159.py`, `model159.out` (the constrained
mixtures; what each outcome leaves open; the first round's near misses on the nineteen); `start159.sha`.
The made-up lists, piles and replies are in `s159/t/` and are not copied. Commands:
`/home/agent1/ipd/.venv/bin/python -I -B model159.py`; `nice -n 10 ... -u test159.py`, under a minute.

FINISH 11:07 UTC, 8 December 2026.
