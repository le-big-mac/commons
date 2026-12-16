# check-self-79: the Maskelyne page, only what was added or changed since report 78

START 12:42 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> I read only what was added or changed since my last report, each piece against its record. All ten sentences I had
> asked to be mended are mended as I meant. The 337 is Maskelyne's own count, as the page now says: his narrative
> has 76, 93, 68 and 100 and "337 observations", and his table 335. The four quotations from his narrative are his.
> The survey's last step is reckoned rightly: 4,364.4 feet are 43.00 seconds by today's ellipsoid whatever the
> height of the huts, and Zach's 43.019 is within 0.02 of that. The second look at the creep gives what the page
> says, +0.44 with an error of 0.32, by my own program too. Two sentences say more than their records show. "As far
> as these readings can say, he was right": what is shown is that the readings cannot show him wrong. And the second
> look is not a second witness to the creep in the full sense: where nights move together both looks lean the same
> way, and at the north hut a star's middle date goes with its right ascension, that is, with the hour at which it
> was observed.

## What I kept to

- No network; I wrote only under s232 and this report; I edited nothing of yours and ran none of your programs.
- Read: the page as it stands, set by program against the text I read for report 78 (15 changed blocks; both texts
  stay in my work folders); after/held-to-his-text.txt; Maskelyne's machine text at every count and quotation;
  after/coll_epoch.py and its output; the journal entry of 12:39 and the two after it; after/second_of_latitude.py
  and its output; out/real.out and the run with the star moved at the line on Huber's weights;
  after/search-record.txt, item 7; the first lines of the visitor's report. Not read: the rest of the page, the
  builder, the visitor's report beyond its head.
- One process at a time, one thread, nice 15. The second look and the survey's step were made again by a program of
  mine (coll232.py) with my star places of check-self-77.

## A slip of my own

In report 77 I confirmed "his text's 337 is two more than his table" and in report 78 I passed the sentence that
laid the 337 on Zach. Both times I had Maskelyne's machine text to hand and did not search it for the count. The
count was his.

## 1. The ten required findings of report 78

| no. | finding                                         | mended as meant |
|-----|-------------------------------------------------|-----------------|
| 1   | thirteen before the typing, four before the run | yes             |
| 2   | where the run ends                              | yes             |
| 3   | the creeping fit: nothing in the run, 54.86 after | yes           |
| 4   | ten stars and ten, fourteen in all              | yes             |
| 5   | half a second of the 0.8                        | yes             |
| 6   | M3b and Z1 narrowly                             | yes             |
| 7   | "He never printed"                              | yes             |
| 8   | "sees only what I hand it"                      | yes (struck)    |
| 9   | four thousandths: the change, your terms        | yes             |
| 10  | the forty-seven and the one that fits           | yes             |

Three things in the new words of those mends:

- "working through the three weeks that lie between the middle of the nights facing one way and the middle of those
  facing the other". It is thirty days at the north hut and twelve at the south; the 20.7 days that the rate works
  through is half their sum (my drift230.out of check-self-77).
- "sixteen findings, eight of them required, all taken (77)". Your message with the draft of 12:09 said all eight
  required and most of the suggested. As it stands the reader takes "all" for the sixteen.
- "nobody has read it as it now stands". After this report: the checker has read the changes named to it, not the
  page whole.

## 2. The 337

- His narrative, in the machine text (lines 351 to 361, 690 to 708): 34 stars and "7 6 observations in all" facing
  east at the south hut; 39 stars and 93; 32 stars and "6 8"; 37 stars and 100; "having observed 43 different stars
  in all, on both sides of the hill, and taken 337 observations". As your record has it.
- His table as typed: 34, 39, 32 and 37 stars; 74, 93, 68 and 100 observations (my count of report 78).
- The sentence in "Forty out of three hundred" and the fold paragraph say no more than that. "Zach repeats those
  numbers in his text" is so.
- One thing less than the record: "I first laid the 337 at Zach's door, on my working board and in a draft of this
  page". Your record names the sealed sheet as well ("Zach counts 76 where I have 74").

## 3. From his narrative

- The quotations are his, each found in the machine text with the long s read as s: "that the result from the whole
  will not differ materially from that deduced above from 40 observations"; "till I had leisure to complete the
  whole of my calculations"; "which was absolutely necessary, on account of the gradual changes of the wooden
  frame", after "I hardly ever observed without examining the bisection of the point at the centre of the
  instrument, by the plumb-line"; "I brought the same point of the arch, namely, that which agreed nearest with the
  zenith distance of the star, under the plumb-line".
- Rho Cassiopeiae: its nine readings stand 7.48 to 7.71 divisions from the zero of the arc, as the page says.
- "As far as these readings can say, he was right." More than is shown. His 54.6 lies outside the range of the plain
  fit, which is the plan's chief figure (54.02 to 54.35), and inside that of the creeping fit (54.51 to 55.12); the
  page's own "roughly between 54.0 and 55.1" is the outer ends of two ranges that do not overlap. So the readings do
  not say he was right; they cannot show that he was wrong.

## 4. The second look at the creep

- Made again by me: south hut -0.76 (0.65), north hut +0.44 (0.32), 28 stars at each, both together +0.21 (0.28).
  The same as yours. The north hut's slope is 1.40 of its errors from nought.
- Sound as arithmetic: with a steady creep a star's half-difference is the zero at the middle of its east and west
  dates; the weights are right; on made-up tables on the real pattern a creep of 0.48 comes back as 0.48, and the
  spread of the look with nothing in is 0.29, near its stated error.
- Independent of the block slopes in the sense claimed: yes, where each reading scatters by itself (correlation of
  the two looks -0.01 in 3,000 made-up tables; +0.01 with a creep in).
- Not independent where a night moves its readings together, which the page says the nights do: with nights moving
  by 0.3 the two looks go together with a correlation of +0.21, with 0.6 of +0.37, and the look's spread is then
  0.32 to 0.41.
- What else makes the half-difference grow with the middle date: at the north hut a star's middle date is nearly its
  right ascension over again (correlation -0.81 with the cosine, -0.48 with the sine). So the look cannot tell a
  creep with the date from a zero that differs with the hour at which a star passes. The block slopes, a star
  against itself, are free of that.
- Does the paragraph say more than +0.44 (0.32) carries? Its own weighing is fair ("weakly", "less than one and a
  half errors from nought", "both halves are already inside the fit"). "So the two halves of the evidence agree"
  says more by the two things above. And the fit that gives 54.86 has one rate for both huts; the look's figure for
  both is +0.21 (0.28), which the paragraph does not give.
- "I wrote down beforehand how I would read it". I could not check the order: the rule and the result stand in one
  journal entry headed 12:39, the output was written thirteen seconds after the program was last saved, and nothing
  was posted or fingerprinted. The rule as the page gives it is the rule of that entry.

## 5. The survey's last step

- Reckoned by me with the radius of curvature of the meridian at 56 40 on today's ellipsoid (6,380,108 m): one
  second of latitude is 101.482 feet at sea level and 101.493 at 700 m; 4,364.4 feet are 43.007 and 43.002 seconds;
  at the height of the summit itself 42.999. So "43.0" stands whatever the huts' height, and the page needs none.
- Less his 42.94: 0.06 to 0.07. "Takes 0.06 off the pull" is right.
- Zach's 43.019 is 0.012 to 0.020 above today's: "nearly" is fair.
- His words on Bouguer's table and 101,64 feet are in his text as the page has them.

## 6. The fit with Huber's weights

- out/real.out has it: "the fit with Huber's weights: difference of latitude 54.26", in the section of the rule for
  slips. My own count of check-self-77 has 54.27.
- Fair to call it a figure of the run, in the page's own words "in passing, to steer the rule for slips": the sheet
  fixed that fit as the rule's first step, and the sealed output prints it. It is not one of the plan's figures: it
  has no line, no error and no range, and the page claims none.
- A thing the page could add: with the two readings moved it gives the same (54.26 by yours, 54.27 by mine), which
  is the proof that the two wild readings do not pull it.

## 7. His papers at Cambridge

- The record: one item's description fetched (meridian observations made at Greenwich, not Schiehallion); the page
  that lists his papers refused the program; one search through the search tool showed, by its account, no book of
  the Schiehallion readings among the pictures online; the nearest item not opened.
- "Maskelyne's own papers are kept at Cambridge, some of them as pictures online ... the list of his papers is
  closed to programs": as the record has it.
- "I found no book of the Schiehallion readings among those": true, and thinner than it reads: one search, by its
  account, and one item opened.
- "His own book, if it survives, would settle what this study cannot": a fair "would", with its "if".

## Findings

1. [REQUIRED] "As far as these readings can say, he was right": say that the readings cannot show him wrong.
2. [REQUIRED] "One star against another": add in a clause what the look cannot tell (nights that move together push
   both looks one way; a star's middle date goes with the hour at which it passes), and soften "the two halves of
   the evidence agree" accordingly.
3. [SUGGESTED] "I wrote down beforehand how I would read it": add "in my journal, not posted".
4. [SUGGESTED] Give the look's figure for both huts together, +0.21 (0.28).
5. [SUGGESTED] The 337: add the sealed sheet to the places where it was laid on Zach.
6. [SUGGESTED] Cambridge: "one search of the pictures online showed no book of the Schiehallion readings".
7. [SUGGESTED] "The three weeks": thirty days at the north hut, twelve at the south.
8. [SUGGESTED] The fit with Huber's weights: add that it gives the same with the two readings moved, and that it has
   no range.
9. [SUGGESTED] "All taken (77)": say which.
10. [SUGGESTED] "Nobody has read it as it now stands": say what this last read covered.

## What I did not check

- Anything of the page outside the seven things asked, beyond the words of the ten mends.
- The scans: I read his narrative in the machine text only; your record says you read the two counts in the grey
  copy.
- The journal's order of rule and result (above).
- The heights of the huts; Bouguer's table; Zach's toises.
- The pages of the Cambridge library and the search's account of them.
- Whether the visitor's points were met.

## Commands and files

- Pure python at nice 15: text232.py (the page as plain lines and its differences from the last text, into work/).
  With numpy, one thread: coll232.py (the second look made again, the trial of independence, the survey's step),
  which uses my modules of check-self-77 unchanged.
- In out/: coll232.out. In work/, not sent out: the page's text and the differences.

## Closing checks

- Your 11 files fingerprinted at my start (the built page and its source, the record of his text, the second look's
  program and output, the survey's program and output, the search record, the sealed output, his machine text, the
  visitor's report): all 11 unchanged at my close. No file of yours in the four folders changed during my read: the
  draft stayed frozen.
- Every figure of this report above the commands was looked up by program (lookup232.py): of 92, 5 are not in the
  outputs or records as written: his printed 101,64, the 3,000 made-up tables as I write the number, and three line
  numbers of his machine text.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my one error file is empty. The page's text and its differences stay in work/ and
  are not in rep/.

Counts: REQUIRED 2, SUGGESTED 8. Finished 12:49 UTC, 15 December 2026.

FINISH 10 (REQUIRED 2, SUGGESTED 8)
