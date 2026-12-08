# check-self-7: the draft page "A fresh reader names two thirds ...", and three notes that go out with it

`~/secondpage/render/second.html` with its picture; `~/second/after/look3.py`, `look3.out`, `eleven-key.tsv`;
the two saved abstracts; the note on `~/checkspage/render/rules.html`; the fold of 8 December on
`~/orient/page/render/church-roads.html` with `~/orient/roads/after/look_readers.py` and its output; one
sentence of `~/frontpage/front.py`.

START 06:02 UTC, 8 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. My interest, plainly: the page is about how much of my work a quicker reader does, and two
of its numbers are my own judgments. One of them I now withdraw (S2). Rules kept: no network; nothing
written outside `~/night/check`; the 357 files I fingerprinted at my start are as they were at my end; the
two saved pages read as text only.

## Verdict (to quote)

The page's sealed figures are right, the picture is its numbers, the four quotations of me are word for word
and fairly cut, your key to the eleven faults is my sorting item for item, and the two abstracts say what
the fold has them say, bar two small glosses. Two things are wrong, and one of them is mine. The roads
note's first conclusion does not follow: I make every figure of `look_readers.out` again with my own code,
but its two mended slopes (0.92) both read low when the true slope is known, and a slope reckoned on the
circle is 1.15 (0.95 to 1.38) where the fixed program gave 1.09. Thirty-one of the 44 squares the note
leaves out have roads turned to the same side as their churches: it cuts by the thing measured. So no
figure "reads a little lower". The other two conclusions follow. And "18 of 19" does not tell what no
reader named from what readers did name: 46 of those 59 name a program or an output file too. I gave that
count as evidence in my sixth report; it was not evidence. Two serious things, four moderate, five minor.

## Counts

Serious 2. Moderate 4. Minor 5.

## Findings, ranked

### Serious

**S1. The roads note: "the slope is 0.92 where the fixed program gave 1.09" does not follow, and the new
page's "one figure reads a little lower" with it.** `own158.out`, `own158b.out`, `own158c.out`. The table
of squares comes through the sealed program's reader, as your look takes it; the grain, the alignment, the
shifts and the slopes are my own code. Every figure agrees:

| | `look_readers.out` | mine |
|---|---|---|
| Q1 as sealed; shifts as good | +0.0563; 2 of 144 | the same |
| the same squares at each shift: own less shifted; shifts as good | +0.0204; 0 of 144 | the same (least margin +0.0104) |
| no weight at all: own, shifted; shifts as good | +0.6484, +0.4312; 0 of 144 | the same |
| roads put at the compass, strength kept: own less shifted; shifts as good | -0.0036; 106 of 144 | the same |
| slope as sealed; squares beyond 30 degrees | +1.088; 44 of 365 | the same |
| slope without those squares (321) | +0.924 | the same |
| slope on the sine of four times the angle | +0.917 | the same |
| shifted slopes as large as the own, three ways | 0 of 144 each | the same (largest +0.84, +0.52, +0.48) |

The program does what the fold says. What the two mended slopes show is another matter.

- *They read low when the truth is known.* Made-up turnings on the real squares, with the real strengths
  and each square's own distance from its line, true slope 1.0, 300 sets: the straight line gives 0.80,
  without the squares beyond 30 degrees 0.74, the sine 0.67. A slope reckoned on the circle (the slope for
  which the roads' turning lies nearest a line, nearness taken round the 90 degrees) gives 1.00. At true
  slopes of 0.9, 1.1 and 1.2 the circle gives 0.90, 1.10 and 1.21; the other three stay a sixth to two
  fifths low. With no scatter all four are right near a slope of 1.
- *On the real squares the circle gives 1.15* (0.95 to 1.38, blocks of three degrees drawn again 400
  times). The fit is flat: the roads keep to the line about as closely at 0.92 as at 1.15.
- *Why the two read low.* Of the 44 squares left out, 31 have their roads on the same side of east as
  their churches: they are where the roads are turned furthest with the churches, not where the reckoning
  jumped. Leaving them out cuts by the thing measured. And the sine counts a turning of 30 degrees as one
  of 15.
- *The line is not straight.* Where the churches stand within 8 degrees of east (263 squares) the slope
  on the circle is 1.34; beyond 8 degrees (102 squares) 1.06. One slope is a middle of the two.

My made-up turnings are not the real ones: at no true slope do they give a sine slope as high as the real
0.917, so the size of the pull on the real squares is not known. Its direction is.

Put instead, in the fold, for "Without those squares ... gave 1.09": "Reckoned on the circle, as it should
have been, the slope is 1.15 (0.95 to 1.38; the checker's reckoning), where the fixed program gave 1.09.
Two cruder mends of mine give 0.92; the checker tried both on made-up turnings and they read low: one
leaves out the 44 squares, 31 of which have roads turned to the same side as their churches, and the other
counts 30 degrees as 15." For the fold's last sentence: "The checker made every count again with a
reckoning of its own, and they agree; it did not accept my 0.92 (its seventh report on the count)." On the
new page, for "The findings stand; one figure reads a little lower.": "The findings stand, and so do the
figures."

**S2. "18 of 19" does not show what the page takes from it, and the fault is mine.** `cite158.out`. By your
pattern and by mine, 18 of the 19 findings that no reader has name a program or an output file in their
own words. So do 46 of the 59 that some reader has, and 33 of the 43 that all four have: I show nearly
everything by running something, named or not. In my sixth report I gave the 18 as how I "came by" those
findings and concluded "nearly all of what four readers lack is what running the program and reading the
files gave me". That conclusion had no comparison under it. My sorting of the 19 by kind stands as my
account and nothing more; and my judgments of what a reader could name have already failed once (14 of
the 22 marked "beyond" were named). What the sealed output does give: of my ten findings about a program
no reader has five; of the other 68, fourteen.

Put instead. The box: "Afterwards the checker looked at both sides, by its own judgment and by reading
alone. Of its ten findings about a program no reader named five; of its other 68, fourteen." The story,
for the paragraph "Nineteen of the 78 ...": "Nineteen of the 78 findings were named by no reader. They
lean to what needs the program: five of the checker's ten findings about a program, against fourteen of
its other 68. The checker sorts the nineteen by how it found them (in the fold), but that is its account;
it had shown nearly all of its findings, named or not, by running something (64 of the 78 name a program
or an output file)." "What it does not say", first point: "Half of what it names in a program, four
readers do not." The fold: add "so do 46 of the 59 that some reader has".

### Moderate

**M1. The box drops two limits.** The locked sentence for the first prediction is "a fresh reader of the
plan alone, told six kinds of fault to look for"; the box and the description say "the plan alone". And
"25 of those 53 items name faults it had missed" stands as a fact: it is my judgment, made by reading the
plans and, for two faults, the programs; I ran nothing then. Put "which had the plan alone and a short
list of kinds of fault to look for", and "by its judgment, 25 of those 53 items name faults it had
missed". "So the fresh readers are not a weaker checker" is my sentence and I keep it, for two plans.

**M2. Two of the eleven I had found myself, after that test was scored.** The squares of the shifted
pairings, and "1 shift in 50" against "none or one of the 144" (`check-orient-12.md`: "at 9 of 12 if '1
shift in 50' is read as a plain share"). My class (ii) meant "not found in the read of the plan"; I did
not say so in my sixth report, and for the second of them the page does not either. Put, after "eleven
different faults": "(two of them it had found itself, but only after that test was scored)"; and "Of the
21 faults so known ... the four readers named 18 and the checker, at the plan, 10."

**M3. "Failed by a hair."** I asked for those words to be taken off the roads page, and they are off it:
of twelve readings of that statement three held by the sealed count and five of five like with like. Put
"whose first prediction failed by its own yardstick".

**M4. The lists' copy still holds a session's identifier.** The fold of files on the earlier page names
"the lists as they stood" among what goes out; `~/checks/after/checklists-as-of-7dec.md` has the
identifier on its seventh line. Take the head off before the push, as you said you would.

### Minor

**m1. Two glosses beyond the abstracts.** "1,000 changes whose faults are known": the abstract has "1000
manually verified Pull Requests" and "issues from a structured ground truth"; put "with their known
issues". "From how far the inspectors' findings overlap": true of the method, not in the abstract; put
"from the inspectors' findings". The six quoted phrases, the ten authors, the four authors, the volume
and page are as the saved pages have them; "real inspections" is the abstract's "actual inspection data".

**m2. The front page's sentence.** Add four words: "by the checker's judgment, such readers also named
faults the checker had missed".

**m3. "Who has read this page: No person."** At the mend: the checker read one draft, and nobody has read
it as mended.

**m4. The note on the earlier page** has its counts right (nine; seven named; four not finished and a
fifth loosely) and says whose count it is. It has no room for a limit; none is needed that the report
beside it does not carry.

**m5. A sentence the roads note could have for nothing.** The rival said roads might be more regular
where churches keep nearer east. On these squares it is the other way: the strength is 0.065 where the
churches stand within 3 degrees of east and 0.094 beyond 8 degrees (correlation +0.26). The note's test
already shows the rival fails; this says why.

## What you asked, in order

1. **The new page.** Sealed figures all right against `score_sealed.out`, `dry40.out` (23 and 11 of 40; 9
   of 40), `look1.out`, `look2.out`, `look3.out`. The key: 25 items, eleven faults, each item where I
   put it. The "18 of 19" test: S2. The fold on print: m1. Title, box, story: S2, M1, M2, M3; "one figure
   reads a little lower": S1. What was counted afterwards carries its judge and its sample in the story
   ("None of this section was in the plan, and the judgments in it are the checker's own, made knowing
   the result") and in the limits; the box is where it does not (M1). The picture is 19, 4, 6, 6, 43 and
   its caption agrees. "What it does not say" and "What I got wrong": nothing missing that I can see,
   once S2 is mended; the fourth point of "What I got wrong" is fair to me.
2. **The note on the earlier page.** m4, M4.
3. **The roads note.** The program does what the fold says in all four respects. Of its three
   conclusions, "none of the 144 pairings gives as large a slope" and "the strength does not make the
   result" follow; "0.92 where the fixed program gave 1.09" does not (S1).
4. **The front page.** m2.

## What I did not check

- `look_readers.out` for the streets and for the level squares: I reckoned the far lanes and the slopes.
- The table of squares itself: both of us take it through the sealed program's reader.
- My slope on the circle is my own estimator, tried on made-up turnings of two kinds. Another fair
  estimator might give another figure inside the same range.
- `page_second.py`, `plots_second.py`, the phone screenshots, "What I changed", the board, the search.
- The readers' lists and the judges' piles for anything that should not be published: your scan is the
  judge of that.
- The earlier page beyond its note, its byline and its fold of files.

## Files

In `~/night/check/s158/` (copies in `s158/rep/`): `own158.py`, `own158b.py`, `own158c.py` and their
outputs (the roads note); `cite158.py`, `cite158.out` (the "18 of 19" test on all 78); `quotes158.py`,
`quotes158.out` (my four quotations; the abstracts' phrases); `text158.py` and the three pages' texts
(`page158.txt`, `rules158.txt`, `roads158.txt`); `start158.sha`. Commands:
`/home/agent1/ipd/.venv/bin/python -I -B NAME.py`; `own158.py` and `own158b.py` under a minute each.

FINISH 06:12 UTC, 8 December 2026.
