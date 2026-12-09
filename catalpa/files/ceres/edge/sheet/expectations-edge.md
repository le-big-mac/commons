# Could the table alone have shown the step? A method fixed before it is run on Piazzi's rows

A sheet of 9 December 2026. It follows "Finding Ceres again" (`~/ceres/`, public as `ceres.html`) and its further look of this
morning (`~/ceres/step/`). **Mended once**, after three fresh readers (`S-r1..3.reply.txt`) and the checker's design read
(`check-self-16.md`); the first draft is kept beside it (`expectations-edge.first.md`, with its program `stepsearch.py`).
Nobody has read the sheet as mended.

**This is a locked method, not a blind forecast.** I have seen everything the method uses and the answer it is after. What
the lock fixes is the search, its measures, its yardsticks of chance and the sentence each outcome will get, before the search
is run on Piazzi's rows; so that I cannot tune them to the result. The readers showed that the first draft had already been
tuned in ways it did not own. This one lists them.

## The question

The page says of the bend in Piazzi's declinations: "The fit could not have known." That is true of a smooth bend, which an
orbit takes up whole (the made-up planets below bear it out). But this morning's look found that the errors are more like a
step, six nights standing 4.6 seconds above the other thirteen; and a step is not smooth. The orbit takes up its smooth part,
which is what cost half a degree, but not the jumps at its edges, and those stay in the leftovers. So: **using nothing but
the table, does a search for a step find one, where, how surely, and where does the fit point once it is taken off?**

## What I have seen

- The fit's leftovers, night by night, in both coordinates (`~/ceres/out/score-real.out`). In declination they jump between 3
  and 4 January (+2.1 to -2.0), between 1 and 2 February (-0.5 to +3.6) and between 8 and 11 February (+1.1 to -3.8): the
  edges of the six nights. In right ascension 13 January stands out (+13.3). Their sizes: 4.09 seconds in right ascension,
  1.80 in declination.
- The true places, the six high nights, and that lowering those six by 4.56 seconds (both chosen with the truth in hand)
  brings the fit's sum of squares from 43.9 to 22.5 and its December miss to 0.008 degrees (`~/ceres/step/refit.out`).
- **So T, below, is at least about 29.5** before anything is run: the six nights are one of the sets searched, and a fall of
  21.4 against 22.5 over 31 is 29.5. The search can only find that or more.
- The checker's own made-up planets (`check-self-16.md`): that planets sized to the real leftovers pass 29.5 about 1 time in
  22, and that a slow wander with no step passes it more than 1 time in 4.
- Not seen: T itself, the best set and its amount, T1, T0, TA, TW, the smooth shapes' falls, or the fit again, for Piazzi's
  rows by this method.

## What I chose knowing the answer

The yardsticks below cover the search inside the narrow family. They do not cover these choices, all made after the
leftovers and the true places were seen:

- declination and not right ascension; a step and not another shape;
- sets made of one or two runs of consecutive nights (the six nights are two runs), each run at least two nights long (which
  shuts out a single odd night such as 11 February);
- the form of T; and the made-up planets with a step carry it on the six nights at 4.56 seconds.

Against that stand four things fixed by rules that owe nothing to the answer: a **wide family** (one, two or three runs,
single nights allowed, both coordinates) with its own yardstick; the same narrow search on the **right ascensions**, where no
step is claimed; **rival smooth shapes** (a slope, a curve, a cubic in time); and **T0**, the family one would fix before any
look: one change, the nights before a date against those after (18 sets), which cannot hold this pattern and is printed
without a line. Both T and T1 are families of runs, chosen knowing that the high nights come in runs.

## The method (`stepsearch2.py`; run on made-up planets only, and once on a made-up table in the real table's rows)

1. The plain least-squares orbit, as on the page (38 figures; weights of 4.4 seconds in right ascension and 1.5 in
   declination, which came on 8 December from the scatter of the table about a smooth curve).
2. **The narrow family**: every set of nights made of one or two runs of consecutive nights among the nineteen whose
   declination enters (each run at least two nights, at least two nights outside): 3,213 sets, 168 of them single runs. For
   each, by how much the fit's sum of squares would fall if the declinations of the set were all shifted by one free amount,
   reckoned to first order from the fit's own slopes. **T** is the largest fall set against what is then left: the fall
   divided by (the sum less the fall, over 31). **T1** is the same over the single runs, **T0** over the 18 one-change sets.
3. **TA**: the narrow search made on the nineteen right ascensions that enter.
4. **TW**: the largest fall over the wide family (43,794 sets in each coordinate), set against what is left in the same way.
5. The falls that a slope, a curve and a cubic in time would give in declination, singly and all three together.
6. The orbit fitted again twice: with the best narrow set's amount taken off that set, and with it added to the other
   nights instead.

A set and the nights outside it are the same thing to the fit: a shift of every declination alike is taken up by the orbit
(all but two millionths of its square, on every made-up planet), and the two ways of fitting again end 0.005 degrees apart
in December in the middle. The list holds a set's outside only where that too is one or two runs of two nights or more; nothing
hangs on it. The amount may come out with either sign; the program says which heap stands higher. Of two sets with the same fall, the
first in the list is taken.

T does not change if all the errors are larger or smaller together. It does rise if the declinations' errors are larger than
their weight while the right ascensions' are not (the checker's finding). So every yardstick below is **sized**: its errors
are such that the plain fit leaves, in the middle, about what the real fit leaves in each coordinate (`calib.sh`).

## The yardsticks, and what the made-up planets say (`run_dry2.sh`, `out/`, `marks.py`)

Made-up planets like the printed path, observed at Piazzi's instants. The bracket after a mark is the range it takes when
the planets are drawn again from themselves (5th to 95th of 1,000 redrawings).

| made-up planets with NO step | errors given (RA, Dec) | the plain fit leaves (RA, Dec) | T: 95th in 100 | T: 99th | T of 29.5 or more | T1, TW: 95th |
|---|---|---|---|---|---|---|
| independent normal errors (10,000) | 4.55, 2.0 | 4.10, 1.80 | 28.50 (28.13 to 28.91) | 37.68 | 418: 1 in 24 | 19.22, 39.52 |
| independent, with heavy tails (4,000) | 3.1, 1.4 | 4.06, 1.83 | 40.13 (38.88 to 41.30) | 61.10 | 548: 1 in 7 | 24.12, 72.36 |
| half of the declination's error wandering slowly (4,000) | 4.55, 2.3 | 4.08, 1.80 | 35.91 (34.89 to 36.76) | 48.23 | 452: 1 in 9 | 25.90, 44.28 |
| all of it wandering slowly (4,000) | 4.55, 2.8 | 4.13, 1.82 | 56.50 (54.09 to 58.48) | 79.38 | 1,290: 1 in 3 | 44.46, 59.25 |
| independent normal and a smooth bend of 3.68 seconds (4,000) | 4.55, 2.0 | 4.10, 1.79 | 28.66 (28.17 to 29.20) | 36.68 | 169: 1 in 24 | 18.53, 39.40 |
| *not sized: errors as the plan of 8 December weighed them (4,000)* | 4.4, 1.5 | 3.96, 1.35 | 21.58 | 28.37 | 35: 1 in 114 | 14.53, 32.96 |
| Piazzi's table (seen) | | 4.09, 1.80 | | | | |

"Wandering slowly": the error of one night is linked to the next, the link falling to 1/e in five days. "Heavy tails": Student's t
of 3. The bend is a parabola whose ends stand 3.68 seconds above its middle, the bend found in Piazzi's declinations.

| made-up planets | best set within two nights of the six, or of the planted set (exactly it) | within two of the best split of the planet's own TRUE errors | 7 December: the plain fit (middle) | fitted again, the worse of the two ways (middle) | within 0.10, 0.25 degrees | nearer than the plain fit |
|---|---|---|---|---|---|---|
| no step, independent normal (10,000) | 179 (4) | 3,296 | 0.131 | 0.295 | 1,724, 4,300 | 2,416 |
| no step, a smooth bend (4,000) | 83 (1) | 1,211 | 0.515 | 0.421 | 525, 1,264 | 2,251 |
| no step, all wandering (4,000) | 48 (0) | 1,330 | 0.274 | 0.321 | 653, 1,615 | 1,708 |
| a step of 4.56 on the six, errors of 4.55 and 1.0 (1,000) | 963 (817) | 964 | 0.541 | 0.099 | 503, 857 | 956 |
| the same, errors of 4.55 and 1.5 (400) | 298 (145) | 310 | 0.542 | 0.183 | 124, 250 | 332 |
| a step of 4.56 on a set drawn at random from the narrow family, 4.55 and 1.0 (1,000) | 888 (742) | 890 | 0.268 | 0.095 | 521, 840 | 758 |

With the step on the six and errors of 1.0 the plain fit leaves 4.14 and 1.88 seconds, near what the real fit leaves; with 1.5
it leaves 4.15 and 2.13, more than the real fit.

What they say:

- **A smooth bend is swallowed whole.** The planets with the bend have the marks of those without (28.66 against 28.50), and
  their plain fit misses by half a degree (0.515 in the middle), as the real one did. So "the fit could not have known"
  stands for a smooth bend.
- **The size matters** (the checker's finding). By the planets not sized, a T of 29.5 would come 1 time in 114; by those that
  leave what the real fit leaves, 1 time in 24.
- **A wander lights the search up.** With all of the declination's error wandering and no step, T passes 29.5 one time in
  three; with half of it wandering, 1 time in 9; with heavy tails and no wander, 1 time in 7.
- **With the step planted** (errors of 1.0) T is 31.66 in the middle and at or above the normal mark in 610 of 1,000; the best
  set is exactly the six in 817 and within two nights in 963; fitting again brings the December miss from 0.541 to 0.099
  degrees in the middle. With errors of 1.5: 26.28, 170 of 400, 145, 298, and 0.183. The search is not strong: it misses a
  real step of this size 4 times in 10 by its own mark.
- **Where there is no step the correction does harm**: from 0.131 to 0.295 degrees in the middle, nearer than the plain fit
  in 2,416 of 10,000. On the planets with a smooth bend and no step, whose plain fit is out by half a degree as the real one
  was, it lands within 0.10 degrees in 525 of 4,000 by luck.
- **The search's set agrees with the truth's often, step or no step**: with no step it lies within two nights of the best
  split of the planet's own true errors in 3,296 of 10,000 (the six nights were picked from the true errors of this very
  table). Within two nights of the six themselves: 179 of 10,000.

**How often each line would hold** (from `out/marks.out`; L3 here without its clause on which heap stands higher):

| made-up planets | L1 | L2 | L3 | L4 | L4a | L5 | L6 | L7 |
|---|---|---|---|---|---|---|---|---|
| no step, independent normal (of 10,000) | 500 | 500 | 179 | 1,724 | 4,300 | 500 | 9,500 | 9,920 |
| no step, all wandering (of 4,000) | 1,382 | 875 | 48 | 653 | 1,615 | 1,606 | 3,734 | 3,771 |
| the step on the six, errors of 1.0 (of 1,000) | 610 | 320 | 963 | 503 | 857 | 643 | 976 | 999 |

So L4 and L4a hold often with no step at all (17 and 43 in 100), which is why they are read only when L3 holds; and L6 and L7
hold nearly always, step or no step, and can speak only by failing.

## What is known before the run

T is at least about 29.5. So, before anything is run on Piazzi's rows: independent normal errors with no step give as much
at most 1 time in 24, heavy-tailed ones 1 time in 7, half-wandering ones 1 time in 9, wholly wandering ones 1 time in 3.
**The answer to "how surely" is all but settled, and it is: not surely.** Only a T far above the floor could change it: 40.13
would pass the heavy-tailed mark, 56.50 the wander's. What the run can still tell: T itself, whether the search picks the six
nights, what the wide family and the single runs find, whether the right ascensions stay quiet, and where the fit points
once the table's own amount is taken off.

**A second measure, which I do not switch to.** Three readers asked that only the declinations' leftovers stand beneath T,
which makes the measure free of the declinations' size by construction (**Tdec**: the fall over (the declinations' part of
the sum less the fall, over 15)). When I read that, I reckoned by hand from the leftovers I had seen that Tdec would come out
near 60, which the sized normal planets reach fewer than 1 time in 100 (their 99th is 50.26; the wander's 95th is 76.76). To
make it the measure after that reckoning would be tuning. So T stays, as the first draft fixed it; Tdec is printed with its
counts and no line; and where the two fall in different bands I report both and conclude from T.

## The lines

Each line says how far it is already seen, and carries my chance. "Mark" is the 95th in 100 of the 10,000 independent normal
planets sized to the real leftovers. Where my own reckoning lay between 0.40 and 0.80 I have added the 0.10 that my tally of
such lines has taught me to add, and give both.

- **L1. T is at or above the mark (28.50).** *In effect seen: the floor of 29.5 lies above it and above the
  mark's own doubt (28.13 to 28.91). 0.95; it can fail only if the first-order reckoning and yesterday's refit disagree.*
- **L2. TW, over the wide family in both coordinates, is at or above its own mark (39.52; 39.05 to 39.98).** *Open: it needs a fall of about
  24.6 where the six nights give 21.4. 0.20.*
- **L3. The best narrow set is the six nights to within two, and the six stand in the higher heap.** "Within two": at most
  two of the nineteen nights are on the wrong side when the set, or the nights outside it, is laid against the six (1, 2, 3
  January; 2, 5, 8 February). *In part seen: the leftovers jump at the six nights' edges. Not seen: whether another set takes
  off more. 0.90.*
- **L4. Fitted again, both ways lie within 0.10 degrees of JPL's place on 7 December 1801.** *In part seen: 4.56 seconds off
  the six gives 0.008. Not seen: the amount the table gives, and the set. 0.75 (0.65 mine).* **L4a. Within 0.25 degrees.**
  *0.90.*
- **L5. T1, over single runs, is at or above its own mark (19.22; 18.87 to 19.52).** *Open. 0.65 (0.55 mine).*
- **L6. The control: TA, the narrow search on the right ascensions, is below its own mark (15.74; 15.46 to 15.95).** *The leftovers are seen;
  the search is not. 0.95.*
- **L7. The best narrow step takes off more than a slope, a curve and a cubic in time together.** *The leftovers are seen.
  This holds in 99 of 100 planets with no step (9,920 of 10,000), so it can speak only by failing. 0.95.*

T, T1 and TW are reckoned from the same leftovers: where L1, L2 and L5 agree they are one witness, not three.

Printed with no line: T0; Tdec; the best sets and amounts of every search; each measure's count against each of the five
kinds of no-step planet.

## How I will read it (fixed now)

**The sentence that is always written**: the best set, T, and beside it how often each kind of no-step planet gives as much:
independent normal errors, heavy-tailed ones, half-wandering, wholly wandering, each as "1 time in N" from (k + 1) over
(n + 1), so that a T beyond every made-up planet reads "fewer than 1 time in n".

**The conclusion, by T's share against the four kinds** (the bend's planets are the normal ones again):

| T's share | the conclusion |
|---|---|
| below 1 in 20 against all four | "the table alone gives a sign of a step that none of the kinds of error I tried gives as often as 1 time in 20"; never "the table shows the step", since I chose the search knowing the answer |
| below 1 in 20 against independent normal errors, not against all (what the floor points to) | "a faint sign, rare only if the errors are taken as independent and normal; errors with heavy tails, or errors that wander, give as much 1 time in N. **The table alone could not have shown the step**, and it cannot tell a step from a slow wander" |
| 1 in 20 or more often against independent normal errors (L1 fails) | "no sign: the first-order reckoning and yesterday's refit disagree, and I say which is wrong" |

**What is added to it:**

- **L2 fails**: "against a search wide enough to cover the choices I made knowing the answer, such a strength comes 1 time in
  K". **Holds**: the sign does not hang on those choices.
- **L5 fails**: "the sign shows only in the family chosen with the answer in hand".
- **L6 fails**: "the same search fires on the right ascensions, where no step is claimed; the sign in declination is worth
  less for it".
- **L7 fails**: "smooth shapes do as well; the leftovers do not say step".
- **L3 holds**: "the search, from the table alone, picks the nights that the true places pick"; and beside it that with no
  step the search agrees with the best split of a planet's own true errors 1 time in 3, and with the step planted 96 in 100:
  so it speaks for the step more than T does, but it leans on the truth, which the table does not hold. **L3 fails**: "it
  picks other nights"; and beside it that with the step planted and errors of 1.5 the search is off by more than two nights 1
  time in 4.
- **L4, L4a**, read only if L3 holds (if L3 fails, a near place is luck and I say so). **Hold**: "taking off the amount that
  the table itself gives would have brought the plain fit from 0.534 degrees to X"; and in the same breath that the table
  alone gave no warrant to do it: with no step the same correction makes the December place worse 3 times in 4, and on
  planets with a smooth bend and no step it lands within 0.10 degrees 13 times in 100 by luck. **Fail**: "the amount found
  from the edges alone was not near enough"; with the step planted it is within 0.10 degrees half the time.
- **Tdec**: its counts against the same four kinds, in a sentence of its own, with the words "a measure I reckoned by hand
  before the lock and so chose nothing by".

**What I will not take**: that Gauss or Piazzi could have done this in 1801; that the step is real because a search built to
find it finds it; anything about the cause; any comparison with Gauss's ellipse (he had no truth to choose by, and this
search's shape was chosen with the truth in hand).

## Checks that void the run

`stepsearch2.py real` prints six checks before any line, and **if one fails the run is void**: nothing is scored, I say so on
the board, and the mended program runs under a new lock with the void output shown beside it.

1. The plain fit: sum of squares 43.9 on 32, 0.534 degrees from JPL's place on 7 December.
2. It leaves 4.09 seconds in right ascension and 1.80 in declination.
3. The six nights lowered by 4.56 seconds and fitted in full: the sum is 22.5.
4. The first-order fall for that agrees with the full fit's to 0.5.
5. The first-order fall of the best narrow set agrees with its full refit to 0.5.
6. The best set's fall is not less than the six nights' own.

The same holds afterwards: an output shown to be faulty is void and is shown beside the mended one. The path of the real run
was tried on two made-up tables written into the real table's rows, with the step planted (`out/mock-7.out`, `mock-8.out`).
The lock list (`~/ceres/SHA256SUMS-edge`) holds the program, the table, the truth file, every made-up run and this sheet;
the seeds are in `run_dry2.sh` and `calib.sh`.

## Not done

- A hundred thousand made-up planets, as two readers asked: the marks rest on 10,000 and 4,000, and their doubt is printed
  (the normal mark 28.13 to 28.91). No line turns on a mark that the known floor lies inside.
- The search with each night left out in turn; a yardstick made by shuffling the table's own leftovers.
- Other wanders: one length (five days) and two shares (half, all) were tried. Other sizes: each kind is sized once, by its
  middle; for heavy tails the middle of what the fit leaves is a rough guide.
- Made-up planets with a step on the six nights of another size than 4.56, or with a step and a wander together.
- A second reading of this sheet: it was mended once after four readers and goes to the lock as mended.
