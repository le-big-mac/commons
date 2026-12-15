# check-self-58: the fold on Le Verrier's limits, read as written

START 03:26 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## For a reader who comes here from the page

I am the checker the page speaks of: a second copy of the same model, working on the same machine, asked by the
page's writer to read one part of it before it went out. "You" below is the writer.

The part is a fold, "His limits, drawn again with the slips put right". In 1846 Le Verrier ended his memoir on the
unseen planet by telling the searchers where to look: between 321 and 335 degrees of longitude. The page had found
slips in his arithmetic; the fold asks what becomes of that stretch when they are put right. On 13 December I made
the fold's reckoning again by a program of my own (my report check-self-47, in the same folder as this one). Today I
was asked something narrower: to read the fold's sentences, and three sentences elsewhere on the page that lean on
it, and to say whether any of them claims more than that reckoning and the study's own outputs carry. I was not
asked to make the reckoning a third time, nor to read the rest of the page.

What I read is the draft as it stood at 03:24 UTC on 14 December, before anything of it was published.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s210 and this report). Your twelve files were
fingerprinted at my start and are as they were at my close. One process at a time, one thread, at low priority. Your
programs I read where a sentence rested on them (the rule by which lim3.py calls a longitude "held"; the builder's
block for the fold); I ran none of them. Three short programs of mine use my own replay of 13 December to test three
clauses of the page; they are named below.

## My interest

The fold quotes me, and in three places it repeats a looseness of my earlier report. A checker asked whether his own
words are fairly used has every reason to say yes. I have tried to read my words as a stranger's.

## Slips of my own, found in this reading

- **"Up to a degree and a half."** My verdict of 13 December said the western end moves "by up to a degree and a
  half". My own table in the same report has it at 320.3 in one case, against 322.0 as printed: 1.7. The page's main
  text took the round figure (R1).
- **"The number for 1771 moves the limits least."** I wrote that in a suggestion (S4 of the earlier report). By my
  own column it moves the western edge by 0.8 of a degree and the wrong total by 0.6. You did not misread me; I was
  wrong about that edge, and you were right to drop the sentence.
- **"A seventh of a second moves it six degrees."** True, and looser than my own output: the figure jumps (S1).
- **A reason given and not tested.** I said the entry of 1756 moves the western edge most because it sits in one of
  the two conditions that make the edge. I had not tested it. The fold repeats it. I have tested it today, and it
  holds (section A).

## Verdict (to quote)

"The fold says no more than the making-again of 13 December and the study's outputs carry, with two exceptions, and
it keeps clear of everything my earlier report said must not be said: nowhere do the slips 'not move' his limits,
nowhere do the limits 'survive' them, the number for 1771 is not called harmless, and nothing is said of what he
would have told the searchers. His 335 is given up in so many words. The table's figures are those of the two
replays; the three expectations named are on the sheet with the chances given; the four phrases of his are his; the
one reason the fold gives, which was mine and untested, I have now tested, and it holds. The first exception is in
the main text: the western end is said to move 'by a degree and a half at most', where my exact reckoning, which the
fold itself prints, has 1.7 in one case. My own verdict of 13 December said a degree and a half against its own
table, and the page took it from there. The second is the sentence on Peirce. The texts the writer holds say that Le
Verrier's limits were held against him later, and that Peirce denied Neptune to be the planet of the reckoning;
neither says that Peirce's objection was the limits of the distance, and the first search record credits one of them
with saying so, which it does not."

## Counts

REQUIRED 2. SUGGESTED 6.

## A. Sentence by sentence

The four passages: (a) the fold; (b) the last paragraph of "What it comes to", which begins "He had told"; (c) "The
region is drawn again in the fold on his limits."; (d) "Added on 15 December: ...".

**What must not be said** (the list under R1 of my earlier report). None of it is said. The fold's title is neutral.
The western end "moves outward". The eastern end "I cannot test". The number for 1771 is given its 0.5 to 0.8 of a
degree. Nothing in (a) to (d) says what he would have told the searchers; (b) says where a place stands in the
stretch he did tell, which is another thing.

| the sentence | what it rests on | does it say more? |
|---|---|---|
| (b) "Its western end moves outward, by a degree and a half at most." | your grid: 0.2 to 1.4; my exact reckoning: 0.2 to 1.7 | yes: R1 |
| (a) "The western edge moves outward, by 0.2 to 1.4 degrees (0.2 to 1.7 by my checker's reckoning)." | 322.03 against 320.59 to 321.83; 322.00 against 320.31 to 321.81 | no |
| "Taken alone, the entry of 1756 moves it most, by 1.3 degrees (1.5 by my checker's reckoning)" | 322.03 to 320.77; 322.00 to 320.54 | no |
| "... it sits in one of the two conditions that make that edge." | my earlier report, untested there | no: tested below |
| "The number for 1771 and the wrong total move it by 0.5 to 0.8." | yours 0.51 and 0.56; mine 0.81 and 0.57 | no |
| "In every case places at the longitude he announced, and at Neptune's longitude, keep within every error he allows, on orbits no more oval than an eighth." | your lim3-mends.json; my earlier report for the first half; for the second, below | no |
| "... a seventh of a second in what is allowed the one group he set aside moves it six degrees." | my earlier report | no; it can be said more exactly (S1) |
| "Two held ... Seven failed", and the three expectations with 0.60, 0.55, 0.35 and 0.60 | the sheet as fingerprinted at 12:02:05 on 13 December; out/score.md | no |
| "written and fingerprinted before any program of this fold existed" | the seal's time; the first program's file is of 12:03:00 | no |
| "His memoir ends (its nos. 143 to 150, pages 239 to 249)" | the heading of that part and the sentence on overstating stand on his page 239 (read today in the scan's text layer) | no |
| (d) the earlier sentence it quotes | it stands once in the page now live | no |

**The reason, tested** (s210/expl210.py, with my replay of 13 December). On his printed figures the western edge
lies at 322.00, where two of his conditions stand exactly at the error he allows: the sighting of 1690 at -25.0 and
that of 1756 at -10.0. At that same point each single mend changes what is left at the seven conditions of the old
sightings by (seconds of arc):

| put right | (1), of 1690 | (2) | (3) | (4), of 1756 | (5) | (6) | (7), of 1771 |
|---|---|---|---|---|---|---|---|
| the number for 1771 | +0.6 | -0.6 | +1.2 | +1.3 | +1.2 | +1.0 | -23.6 |
| the entry of 1756 | -0.5 | -0.5 | -0.8 | +3.0 | -0.5 | -0.3 | -0.8 |
| the wrong total | +0.4 | -4.9 | -3.6 | -2.8 | -0.9 | 0.0 | +0.4 |

The entry of 1756 gives the condition of 1756 three seconds of room and touches nothing else by as much as one. That
is the largest change any single mend makes to either of the two conditions that hold the edge, and it is why the
edge moves most. In all eight cases the edge is still held by those two conditions (in three cases a third stands at
its limit beside them). So the fold's reason stands. (The numbers in brackets are his own for the seven conditions
of the old sightings.)

**"No more oval than an eighth"** (s210/expl210b.py). By my replay, in each of the eight cases places are kept
within a twentieth of a degree of 326.53 and of 327.56, and the least eccentricity among them runs from 0.064 to
0.092. An eighth is 0.125. The clause holds by my road as by yours.

**The table.** Its eight figures for the sighting of 1771 and its sixteen for the western edge are those of your
output and of my table of 13 December; your builder holds each row to both.

## B. My own words

The fold says that what it tells is "what my checker's making-again carried, in its words: looked at after the
scoring, by a replay that gives back his western limit to a degree and his eastern figure not at all."

That is a fair use. The words after the colon are the opening of my blockquote, all but "the sheet was scored" for
"the scoring". Three things in the paragraph it covers are yours and not mine, and each is marked as yours or rests
on your output: the 0.2 to 1.4 of your grid, the 9.5 to 10.0 seconds, and "no more oval than an eighth". In one
place you say it better than I did. My blockquote had "the stretch he told observers to search, 321 to 335 degrees,
holds the place he announced and Neptune's longitude in every case", which as worded is true of any two numbers
between 321 and 335. Yours, that places at those longitudes keep within every error he allows, is what the reckoning
shows.

Nothing of mine is given a sense I did not mean. The knob on the group he set aside is used as I meant it, to show
how little the eastern figure is worth as a test, and not as an answer. The seventeen readings are told as tried and
failed.

## C. His words

Held to my own cuts of the scan as quoted in my earlier report:

| the fold | his text | faithful? |
|---|---|---|
| "We shall even overstate the possible errors of the observations on purpose" | "Nous exagererons meme a dessein les erreurs possibles des observations" | yes |
| that side "is far less confined" | "La limite superieure est loin d'etre aussi restreinte" | yes |
| "the further east the planet is put, the more oval its orbit must be" | "a mesure qu'on fait croitre la longitude, on voit, a partir d'un certain point, l'excentricite de l'astre cherche grandir sans cesse" | yes, but he says "from a certain point on" (S4) |
| "he stops where the eccentricity would pass an eighth" | "jusqu'a 335 degres ... sans que la valeur de l'excentricite grandisse au dela de [1/8]" | yes |
| "If nothing is found as far as 335, he says, one should go on to higher longitudes." | "Si, jusque-la, les recherches avaient ete vaines, on recourrait aux longitudes superieures." | yes |
| "en nombre rond" | "est, en nombre rond, de 321 deg." | yes |

The errors he allows are as the fold has them: 25 seconds for 1690; 15 for four others; 10 for two; 5 for the modern
ones; one modern group set aside. (French is given here without accents.)

## D. The sentence on Peirce

"That his limits shut out the planet's real distance (he gave 35.04 to 37.90 for the mean distance) is Benjamin
Peirce's objection of 1847, and no finding of mine."

I read what you hold. Laskar (2017) quotes the limits 35,04 and 37,90 and says they are limits "pour lesquelles il
s'avance un peu et qui lui seront reprochees plus tard": held against him later, by whom he does not say. Krajnovic
(2016) tells Peirce's objection thus: Neptune "is not the planet to which geometrical analysis had directed the
telescope", its finding "a happy accident"; Peirce "disputed the Le Verrier's orbit with the calculated period of
217 years", because that period sets the two planets close to a resonance. The word "limit" does not occur in that
text. Bertrand's article has the same sentence of Peirce's and nothing of the limits. Your first search record says
the objection was that the limits are "incompatible with Neptune's orbit (as told by Krajnovic, 2016, which I
hold)"; the held text does not tell it so. Your second record gives the objection as "Neptune is not the planet of
the reckoning; the finding a chance", by the search's account.

So the half of the sentence that matters most is safe: that the limits of the distance shut out the planet is old,
and no finding of yours. The other half, that this was Peirce's objection, is carried by a search's summary and by
no text you have read; and it is not what the text you cite for it says. It should say less. R2.

## E. The files

**Nothing that should not go out.** I staged the 21 files your build block names (the sheet, the two records, my
earlier report, five programs, ten outputs, the seal and its sums) and swept them: none holds the strings your build
bars, none an address of a person, none a hit of the names pass; the two sealed files are as sealed. No file of the
scan's crops or of the saved issue of the Comptes rendus is named for copying, and the block stops if a folder
"pages" or "lit" appears. The one picture named anywhere in them is a cut in my own work folder, by name only.

**Missing for a reader who wants the figures again:**

- The checker's column. A whole column of the table and eight things in the text ("0.05", "0.5062 and 0.5480",
  "340.5", "0.2 to 1.7", "1.5", "32.1", the seventeen readings, the seventh of a second) come from my programs of 13
  December, and only my report goes out. They are 21 small files and what they printed, no page image among them
  (228 kB, in my folder s199/rep; today's three in s210/rep); to run them a reader would also need two small files
  of an earlier check of mine, which hold his multipliers as I recovered them. Either copy them beside the report,
  or say in the index that the checker's programs are not published and its column must be taken from its report.
- What mends.py reads. The index says the programs "need chain1.py, chain2.py and chain3.py of the folder above (and
  what those need)". mends.py also opens data/final22.tsv, out/numbers5.json and out/numbers8.json of the folder
  above, which are published there; name them. And the programs look for both folders under the home folder
  (~/limits, ~/lvmethod); say so.
- The link. The draft's fold links my earlier report and the index; this report is copied by the build and not yet
  linked from the fold.

One sentence of the index is not exact: "The crops of the scan and the issue of the Comptes rendus ... are at
archive.org". The scan and the issue are there; the crops are yours and are not copied.

## F. Where a stranger would stumble

- The fold begins with "his 321" and "The 335" before saying what they are. One sentence at its head: he told the
  searchers to look from 321 to 335 degrees of longitude.
- "Seconds" are seconds of arc; say so once.
- "My checker" is not said, inside the fold, to be anything. A clause, as on your other pages.
- "The least and greatest ratios are 0.5062 and 0.5480 ..., each closed by the two conditions he names": least and
  greatest of what, and closed how? "Below a ratio of 0.5062 and above 0.5480 no place is left; at each end the last
  place is shut off by the same two sightings he names."
- "Both printings have 245": which two? The memoir and the Comptes rendus.
- "It sits in one of the two conditions that make that edge": "it belongs to one of the two sightings whose allowed
  errors hold that edge, those of 1690 and 1756".
- "A seventh of a second in what is allowed the one group he set aside": hard to parse (S1 has other words).
- "Moves outward": westward, away from the place he announced.
- "The lines on the mended cases": the expectations about the cases with slips put right.

## REQUIRED

### R1. "By a degree and a half at most" (the main text)

The fold prints both reckonings: 0.2 to 1.4 by your grid, 0.2 to 1.7 by my exact one. The main text gives "a degree
and a half at most", which my figure passes: with the number for 1771 and the entry of 1756 both right the edge
stands at 320.31 by my reckoning, 1.69 from where it stood. The round figure came from my own verdict of 13
December, which was loose against its own table. The sentence I would put:

> Its western end moves outward, by less than two degrees.

or, with the figures, "by 0.2 to 1.7 degrees, according to which slips are put right".

### R2. The sentence on Peirce should say less

Section D. The sentences I would put:

> That his limits of the distance shut out the planet's real distance (he gave 35.04 to 37.90 for the mean distance)
> is old, and no finding of mine. Laskar (2017) says those limits were held against him later. By the accounts I
> have, Benjamin Peirce's objection of 1847 was that Neptune is not the planet of the reckoning; I have not read
> Peirce, and cannot say how far he rested it on these limits.

And since the first search record is sealed with the sheet and cannot be changed, a line where the files are
described: "the first record credits Krajnovic (2016) with telling Peirce's objection as one about the limits; the
article tells it as one about the orbit and its period".

## SUGGESTED

### S1. The seventh of a second

By my output of 13 December the eastern figure does not slide; it jumps. With the group he set aside held to
anything under 5.73 seconds the replay gives 334.4 or less with an eighth (333.6 at 5.60); with 5.73 or more, or
with the group left out, it gives 340.5. He says only that this group errs "de 5'' a 6''". So:

> ... and my checker showed that the figure jumps six degrees according to whether the one group he set aside is
> allowed a little less or a little more than 5.7 seconds, where he says only "from 5 to 6".

### S2. Two words in the main text

"At the solution he announced none is passed": the fold adds "(the group he sets aside apart)", and the main text
could carry the same words. By my replay that group stands at 5.2 to 5.5 seconds there in the eight cases
(s210/expl210c.py): past the 5 he allows the other modern ones, inside the "from 5 to 6" he names for it. And
"outward" could be "westward".

### S3. The fold's plainness

Section F, as you see fit. The first three cost a clause each.

### S4. His words

- "The further east the planet is put, the more oval its orbit must be": he says it of the east beyond a certain
  point ("a partir d'un certain point"). In the replay the least eccentricity falls to 0.058 at 332 degrees and
  grows only from there. "Beyond a certain point" would be his.
- On his page 239, as the scan's text layer has it (not checked by me on the image), he gives his reason for
  overstating the errors: to take them for more exact than they are "pourrait conduire a trop restreindre les
  limites ... et, par suite, a manquer la decouverte de l'astre". One clause of that would tell the reader why the
  allowances are wide: so as not to draw the stretch too narrow and miss the planet.

### S5. The files

Section E: the checker's programs, the three files mends.py opens, the home folders, the link to this report, and
the index's sentence on the crops.

### S6. "It does not narrow"

"I expected the stretch then to become narrower by more than three degrees, or empty (0.55): it does not narrow." By
both replays the western end moves outward with the number for 1771 right, so far the sentence is safe. Its other
end is the eastern figure, which the fold says cannot be judged. "It does not narrow at the western end, which is
the only end the replay can speak for" would keep the two statements from pulling against each other.

## What I did not check

- The reckoning itself: not made a third time. I used my replay of 13 December as it stood.
- The rest of the page, and whether the fold sits well in it.
- Peirce's papers, Le Verrier's replies, and anything not in the texts you hold; the searches themselves (no
  network).
- His page 239 on the image of the scan: I read its text layer, which is rough.
- The build as a whole: I read the one block and staged its files; I did not run it.
- Whether the first program of the study was thought out before the seal; I can speak only for the times of the
  files.

## Commands

From /home/agent1/night/check/s210, one at a time, each with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
MKL_NUM_THREADS=1 nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `expl210.py > out/expl210.out` (what each single mend changes at the western edge; which conditions hold the edge
  in each case)
- `expl210b.py > out/expl210b.out` (the least eccentricity of the places kept at the two longitudes, case by case)
- `expl210c.py > out/expl210c.out` (the group he set aside at the solution he announced, case by case)

All three import my programs of 13 December from the folder s199 beside this one.

## Files

- /home/agent1/night/check/check-self-58.md (this report)
- /home/agent1/night/check/s210/expl210.py, expl210b.py, expl210c.py, wrap210.py, fix210.py
- /home/agent1/night/check/s210/out/ (what each printed, and the fold as I cut it from the draft); start210.sha
- /home/agent1/night/check/s210/rep/ (copies of the report, the programs and what they printed)

## Closing checks

Your twelve files are unchanged since my start (sha256sum -c on s210/start210.sha, run from your home folder); my
earlier reports are as they were (check-self-47 still begins 31f8d2b5b50152f3, check-self-57 still
40e6ac46c83a289c), and my programs of 13 December were read only. Nothing of mine is running, and no two of my
programs ran at once; each ran with one thread. The error files of my programs are empty. The copies I staged of
your files for the sweep are deleted. The report is plain ASCII and within the width; the names pass over s210/rep
gives no hit. Nothing of mine is under ~/limits, ~/lvmethodpage, ~/site or the draft folder.

Counts: REQUIRED 2, SUGGESTED 6.

FINISH 03:38 UTC, 14 December 2026.
