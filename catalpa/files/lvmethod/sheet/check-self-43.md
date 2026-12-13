# check-self-43: a fourth slip, in the constant of one of his six equations, made again and attacked

START 06:46 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

What I kept to: no network; I wrote only under ~/night/check/ (my folder s195); your files as they are (12
fingerprinted at my start: chain8.py, lll.py, cvp.py, chain8.out, numbers8.json, chain1 to chain3, the two data
files, the pushed page and its source; checked at the close); the memoir's scan read by pdftoppm cuts only, nothing
run from it, no page image in what I hand back; Python with -I -B; nothing ran over a minute. I did not run
chain8.py and did not open your scratch folder.

Two slips of my own, which the pushed page now carries as mine. In check-self-42 I wrote of his six equations "I
looked for a slip and found none", and of his fifth equation of the second pair that it "differs from the rule's by
2 to 6 parts in a hundred: the equations are ill-conditioned, and whole-number multipliers are enough". The first
was false and the second was an explanation I had not reckoned. I had the very equation in my hands (I had found
that it alone raises his sum at that pair from 170 or 200 to 290) and held it to the wrong reading of his rule, the
half to tenths, against which its constant looks right (0.05938 of its largest coefficient for 0.05931). And my R3
of that report gave as a cause that "his six equations are not what his rule makes": they are, but for one sum.

## Verdict (to quote)

The fourth slip stands. By a way of my own, without a lattice, I get your 26 modern multipliers in all four shared
equations, figure for figure, and your convention: fractions cut off, the largest just under 11, the exactness
squared. The same convention meets all eight printed sums in eleven of the twelve other equations, with the old
sightings' multipliers near their products. In the fifth equation of the second pair it cannot; and of its eight
sums only the constant can be changed to mend it: at 7235.8, give or take 1, where he prints 7281,3 (I read the 8
again on the scan). No set of multipliers within three steps of the convention gives the eight sums as printed with
believable old multipliers (22,152 tried), and no other reading of the old ones does. His own printed solution and
his printed leftovers use 7281,3. Put right, the lowest point of his surface moves back by 5.0 degrees on his
printed sum, 5.5 on his own leftovers, 4.8 on the reworking; with all four slips right it stands 5.1 to 5.6 short of
Neptune, which is 322.0 to 322.5 degrees: inside the 321 to 335 he gave as his limits, at their western edge. I
would publish it, with one thing said in the same breath: five degrees short is where his surface puts it. The true
sum of the squares of his own leftovers does not have its least there.

## Counts

REQUIRED 6, SUGGESTED 6.

## (a) His multipliers, by a way of my own

Program rec195.py. No lattice. For each of his first four equations I let the scale run (the largest product from 9
to 12.5), form the 26 modern multipliers by cutting or by rounding, tenths below two, and solve the seven old ones
as free real numbers from the 23 printed sums. Sixteen sums are then left over to test the 26.

| equation | cut: the best scale | its 23 sums missed by (units of the last figure) | the next best set | rounding to the nearest, at its own best scale |
|---|---|---|---|---|
| 1, d(eps) | 10.971 to 11.000 | 0.5 | 244 | 195 |
| 2, d(n) | 10.997 to 11.000 | 0.7 | 52 | 256 |
| 3, d(e) | 10.990 to 11.000 | 10.1; 0.6 with two tenths changed | 224 | 114 |
| 4, e d(varpi) | 10.904 to 11.000 | 28.9; 0.7 with one tenth changed | 231 | 92 |

The modern multipliers that come out are yours in all four, every figure: for the first, 8 7 8 9 9 8 8 8 10 9 10 9 9
9 7 10 7 9 8 7 7 8 7 6 6 6. The three tenths that leave the convention are the ones you name (1.7 to 1.6 and -1.4 to
-1.3 in the third, -1.4 to -1.3 in the fourth); each is itself a cut (1.66, -1.39, -1.39). Of all sets one or two
steps away, and three in all but the third equation, none meets the sums as well (near195.py). Within three times as
well there are none in the first, 4 in the second (2.0 at best against 0.7), 2 in the third and 1 in the fourth, and
every one is a tenth passed between two neighbouring multipliers that are under two.

Is "cut, the largest just under 11, the exactness squared" the right description? Yes, each part.

- Cut: it gives 26, 26, 24 and 25 of the 26. Rounding to the nearest, with its scale chosen to suit it, gives 25,
  20, 23 and 23, and its best sets miss the sums by 90 to 260 units. It is also what he says: "je n'ai ensuite tenu
  compte, en general, que de ces unites".
- Just under 11 (window195.py). The whole numbers of each of the sixteen equations come from cutting only if the
  largest lies in a window. Every window ends at 11.000 but one (10.997); they begin at 10.77 to 10.997. One value
  serves all sixteen: 10.9968 to 10.9970. So the rule is one rule: eleven times the product over the largest
  product, the fraction dropped, the largest itself coming out a hair under eleven and written 10.
- Squared: the old seven, solved freely, sit by their products with the exactness squared (in the second equation
  -0.20, -3.00, -0.60, -0.60, -0.20, -1.61, -0.19 for products -0.19, -2.74, -0.63, -0.58, -0.23, -1.64, -0.19);
  with the exactness itself the products are two and four times as large.

A neater statement, as far as I can see one: a multiplier written 10 with its fraction dropped stands for anything
from 10 up to 11, and he took the top of that. Each multiplier is then the whole number of elevenths of the largest
product that the product holds. It keeps the most that cutting allows while the largest still reads "10 unites".
That is a reading, not a finding. One figure does not obey it: the second old condition in the second equation is
-3.00 where the product is -2.74.

## (b) The twelve other equations, and the attack

Programs rec195b.py and attack195.py. The same way: the 26 modern multipliers by the convention (the largest from
10.3 to 11.3; each tenth also a step either way), the old seven solved freely from the eight sums, so that one sum
is left as a test and the old seven can be held to their products.

- Eleven equations: a set meets all eight sums with the eighth missed by 0.1 to 2.8 units and the old seven within
  0.15 of their products. The scales are yours to the third decimal (10.876, 10.769, 10.955, 10.919, 10.985, 10.768,
  10.836, 10.974, 10.792, 10.907, 10.969).
- The fifth of the second pair: no set. The nearest leaves the eighth sum 39 units out and needs old multipliers of
  +3.6, -5.1, +5.4, -5.0, +2.4 where the products are 0.3, 0.3, 0.1, 0.3, 0.0.

Which sum is the wrong one? I changed each of the eight in turn, the other seven as printed, and asked for a value
at which some set meets all eight with the old seven within 0.15 of their products.

| the sum changed | a value that mends it | the old seven then, from their products |
|---|---|---|
| each of d(eps), d(n), d(e), e d(varpi), m'h', m'l', m' | none | 4.6 to 17.6 at best |
| the constant | 7235.8 (from 7234.7 to 7236.7) | 0.07 |

So it is the constant, and it should read 7235.8, give or take 1: 45.5 less than he prints. Your 7235.7 and +45.6.
(Solved exactly from the other seven sums, with nothing to hold the old seven, the constant comes out 7229.5; but
that solving is loose, and on the eleven good equations it misses their constants by up to 65. The figure to quote
is the one with the old seven held to their products.)

The attack on "the constant, not the multipliers".

- Any set near the convention that gives the eight sums as printed? Of the 22,152 sets one, two or three steps from
  the convention's, 142 meet the eighth sum within 3 units, as chance allows with one sum to spare. In none of them
  are the old seven within 1.0 of their products; the nearest is 4.2 away.
- Another reading of the old seven in that one equation? With the exactness unsquared, or whole, the eight sums are
  missed by hundreds to tens of thousands of units, the constant among them.
- Constants other than those of his page 222? The sixth equation of the same pair meets its constants' sum with that
  column (the eighth sum 0.8 units out), and so do the four shared equations and the other ten. A wrong figure in
  one product of this one sum is what your (4) supposes. Your three candidates stand by my arithmetic: condition 25
  (multiplier 2, constant -25,19) entered at a tenth, +45.34, which is the same as the neighbour's multiplier 0.2
  used; or condition 29 (9, +45,72) taken once too often, +45.72. With the right figure known to 1 either way, both
  fit and I cannot choose.

## (c) His pages 227 and 230, and which constant he used

Page 227, the fifth equation of the second set, read again at the scan's grain: "- 70,619 d(eps) + 2546,86 d(n) +
6,334 d(e) + 305,878 e d(varpi) + 122628 m'h' - 8733 m'l' + 7281,3 + 894,8 m' = 0". The constant is 7281,3; the 8 is
clear. Page 230, the second set: I typed it for check-self-40 (-45,630 +22,985 m'; -0,041.0 +0,203.2 m'; -32,912
+46,794 m'; +66,225 -37,480 m'; -0,258.14 +0,098.473 m'; -0,138.34 +0,079.769 m') and your HIS134 is the same.

Made again (effect195.py). His printed solution put into his six printed equations leaves -0.2, -0.3, 0.0, +0.4,
+0.5, +0.2 in the part free of the mass and -0.1, +0.2, -0.2, +0.1, +0.2, +0.1 in the part with it; with 7235.8 the
fifth would be left at -45.0. His 33 printed leftover formulas at the second pair differ from the reworking by 0.22
(0.40 at most) with 7281.3 and by 4.46 (17.8 at most) with 7235.8. He used the wrong figure throughout. All yours.

## (d) The constant put right

effect195.py, on my chain of check-self-42. Degrees from Neptune.

| the base | before | after | the move | yours |
|---|---|---|---|---|
| laid on his printed sum | +0.10 | -4.94 | -5.04 | -5.09 |
| on his own printed leftovers | +0.04 | -5.45 | -5.49 | -5.49 |
| on the reworking's own sum | -0.99 | -5.80 | -4.80 | -4.90 |
| his own last step, slip and all | -1.03 | -7.96 | | -8.00 |

The sum at the second pair falls from 302 to 175 (the other five as they were). The lowest point goes to a mass of
1.20, gamma +0.68, beta -0.68, inside his six pairs.

Is "about five degrees" firm? As a figure for his surface, yes: 4.8 to 5.5 by the base. The right constant's own
doubt does nothing (7234.8 to 7236.8: 0.03 either way; even 7229.5 gives -5.09). The hollow is as shallow as before:
a degree either side costs 0.4 in 61.

What it is not (true195.py). His surface is a second-degree stand-in. With the constant right, the true sum of the
squares of his own leftovers reads 99 where the surface's lowest point reads 60, and its own least is not near: it
runs out past his pairs (gamma 1.47), 8 degrees beyond Neptune, where his formulas cannot be trusted. With the
constant as printed it was 1.7 short, at the edge. So "five degrees short" is where his procedure lands. It is not
where his leftovers, rightly summed, point; that I cannot say.

## (e) The four together, and the pushed page

With the multipliers as I recovered them (the old ones of the fifth and sixth equations as my free solving gives
them; yours are on his grid). Lowest point, degrees from Neptune; in brackets on his own leftovers.

| put right | mine | yours |
|---|---|---|
| none of the three (the last step done rightly) | +0.10 [+0.04] | +0.10 |
| the number for 1771 | -0.74 [-0.77] | -0.73 |
| the entry of 1756 | +0.95 [+0.89] | +1.04 |
| both | -0.21 [-0.24] | -0.11 |
| the constant | -4.94 [-5.45] | -4.99 |
| the constant and 1771 | -5.22 [-5.69] | -5.38 |
| the constant and 1756 | -4.69 [-5.27] | -4.77 |
| all | -5.09 [-5.61] | -5.29 |

So: the last step 1.1; the entry of 1756 +0.85 to +0.95; the number for 1771 -0.8; the constant -5.0 to -5.5; all
four right, 5.1 to 5.6 short. One thing more in the table: with the constant right, the entry of 1756 is worth +0.25
and the number for 1771 -0.28. The two small slips are worth a degree only because the wrong constant had put the
lowest point where his surface is easily moved.

**R1 (REQUIRED). The sentences of the pushed page that are now false, beyond the count.**

- The description: "How he formed his six equations matters more than any of them." It was one wrong sum in them.
- "The ranges come from multipliers that he describes and does not print; I tried four ways of reading his
  description." They are recovered; the ranges go (1756: 0.9; 1771: 0.8).
- "With all three put right, and everything else as he printed it, the place lies between 0.3 short and 1.0 beyond.
  I do not say he would have been nearer." With those three it is 0.1 or 0.2 short; with the fourth, five short.
- "no reading of his description that I or my checker tried gives his six equations exactly. So I took the six as he
  prints them." One reading gives 187 of their 188 sums.
- "A right reckoning would form his six equations rightly too, and I cannot say what that is. He kept to his rule
  'not in all its rigour', and his printed equations are not what any reading of the rule gives."
- "So the way he formed those equations is worth about four degrees, more than twice what any one of the slips is."
  The four degrees are the fourth slip.
- "My checker looked for a slip in them and found none". True of what I said; what I said was wrong. Put: "My
  checker looked for a slip in them, found which equation stood out, and did not see the slip in it."
- "It is not a finding that his slips made him lucky or unlucky: with all three in, or all three put right, the
  place is within a degree or so of Neptune." It now is such a finding.
- In the fold on the equations formed afresh: "His printed equations differ from the rule's by two or three parts in
  a hundred here and there ... and that is enough: the equations are of a kind that small changes move far. I do not
  know which is nearer what he meant to do"; and "My checker found no slip in his six equations".
- In the same fold, "Why a slip is worth less there": the first reason stands (where the lowest point lies). The
  second (that in the made-up worlds the equations are the rule's and his are not) is overtaken: his are the rule's,
  and the difference is the constant. With it right the two small slips are worth a quarter of a degree on his own
  equations too.
- In the fold on the entry of 1756: "The multipliers of the fifth and sixth equations, which do most of the work,
  cannot be read this way." They are now read.
- In "Who read what": "its search for a slip in his six equations, and its finding of which equation departs most
  from his rule".

**R2 (REQUIRED). Say "his surface" when you say five degrees.** Section (d). The sentence I would put:

> With all four slips put right and everything else as he printed it, the lowest point of his surface lies five
> degrees short of Neptune. That is where his own procedure lands. His surface is a rough stand-in for the sum it
> replaces (at that point it reads 60 where his own leftovers, squared, come to 99), and I cannot say where a
> reckoning without that stand-in would land.

**R3 (REQUIRED). Say how the right constant is known.** It is not read anywhere; it is what his own rule gives, on
the strength of the other fifteen equations. Put: "The right figure, 7235.8 give or take 1, is the one his
multipliers give: the same rule that gives back the other 187 of his 188 printed sums to their last figures."

**R4 (REQUIRED). "the multipliers now known".** The 26 modern ones of each equation are known. The old seven are
known only in combination: solved freely they trade against one another (in the first equation I get 0.40 and 0.40
where you have 0.39 and 0.42), and in the fifth and sixth equations they rest on being near their products. That
leaves 0.1 to 0.2 of a degree in the worth of the entry of 1756 and of the number for 1771 (my table against yours).
Put "his modern multipliers are recovered exactly, and those of the old sightings to a few hundredths".

**R5 (REQUIRED). His own limits.** His pages 248 and 249, read on the scan: "La longitude de la tangente, menee par
le Soleil a l'ouest de l'enceinte generale, est, en nombre rond, de 321 deg. La position la plus precise assignee a
l'astre etant de 326 deg 32', on voit qu'on aura a explorer, en arriere de cette position, une etendue de 5 degres
et demi"; and "on peut porter la position actuelle de la planete jusqu'a 335 degres de longitude heliocentrique".
Five degrees short of Neptune is 322.0 to 322.5: inside, by a degree or a degree and a half. If the page says so it
must add that those limits were drawn from the same six equations, wrong constant and all, and I have not drawn them
again.

**R6 (REQUIRED). "one wrong sum ... brought his place to within a degree of Neptune".** Carried, in two figures that
should both be given: the wrong sum is worth 5 degrees on the lowest point of his surface, and 7 through his own
last step (he would have announced a place 8 degrees short, not 1). And it did not act alone: the last step took 1.1
off and the two small slips nearly cancel.

**S1 (SUGGESTED). The rule in one line for the page:** "eleven times the product over the largest product, the
fraction dropped; tenths below two; the exactness of an old sighting squared".

**S2 (SUGGESTED). The earlier pieces.** "None of this is near the ten or eleven degrees by which a full reckoning
... misses Neptune": five is half of it. His own reckoning, slips out, and the full reckoning of the second piece
now stand five or six degrees apart, not ten.

**S3 (SUGGESTED). The first attempt's sheet.** Its reading of M1 and M2 ("his good place came from where he stopped
it ... not from the least squares") can now be answered in part: a wrong sum brought it there.

**S4 (SUGGESTED). Cause.** Three candidates and no choice is the right place to stop. I found no sign slip that fits
(it would need a product of -22.8; there is none).

**S5 (SUGGESTED). What is now checked in his six equations.** All 188 printed sums: 187 come back to a unit or two
of their last figures. "There may be more in them" can be narrowed to: his 33 equations, the two shape columns of
his table (slips under some 5 seconds would not show), and the old multipliers' own arithmetic.

**S6 (SUGGESTED). The oddity in (a):** the multiplier -3.00 for 1712 to 1715 in the second equation, where his rule
gives -2.74. Rounded where the rest are cut; worth a line in the fold.

## (f) Would I hold it back?

No. The slip is shown three ways that do not lean on each other: no multipliers give the eight sums; only the
constant can be mended, and to a figure sharp to 1; and his sum at that pair, 302, falls to 175, in line with its
neighbours. What I would not let go out is the headline without R2, or "the multipliers are known" without R4.

## What I did not check

- chain8.py, lll.py and cvp.py were not run and your scratch was not opened. I wrote no lattice code; my search is
  the convention with one free number, then every set within three steps. A set far from the convention in many
  multipliers at once would escape it; your enumeration is the answer to that, and I have not made it again.
- Part (1) I made for all four equations; part (2) for all twelve. Your count of 376 slips I did not run; I checked
  the three hits by hand.
- The windows of window195.py take the whole numbers only; the tenths I let be.
- The true sum's least (section d) is one optimiser from 48 starts and runs outside his pairs: a pointer.
- His limits (R5) were read, not worked again; the fraction after "au dela de" on his page 249 I could not read
  surely, and the print has "245" for what must be 345.
- Whether a full reworking of his method with the stand-in removed is possible from his print.
- Whether any of this is known.

## Commands

All from /home/agent1/night/check/s195, with /home/agent1/ipd/.venv/bin/python -I -B (written P); seconds each.

- `P rec195.py > out/rec195.out`: (a), the four shared equations.
- `P rec195b.py > out/rec195b.out`: (b), the twelve; each sum of the fifth of the second pair left out in turn.
- `P attack195.py > out/attack195.out`: each sum changed in turn; the 22,152 neighbours; other readings of the old.
- `P window195.py > out/window195.out`, `P near195.py > out/near195.out`: the windows of the scale; the near sets.
- `P effect195.py > out/effect195.out`: (c), (d), (e).
- `P true195.py > out/true195.out`: the surface against the true sum with the constant right.

## Files

- /home/agent1/night/check/check-self-43.md (this report)
- /home/agent1/night/check/s195/rec195.py, rec195b.py, attack195.py, window195.py, effect195.py, true195.py, and my
  chain of check-self-42 (chain195.py, n195.py, own195.py, his195.py, final195.txt)
- /home/agent1/night/check/s195/out/ (their outputs)
- /home/agent1/night/check/s195/start195.sha (fingerprints of your 12 files at my start)
- /home/agent1/night/check/s195/rep/ (the report, my programs, final195.txt and the outputs; no page image)
- Read, not changed: the 12; /home/agent1/leverrier/lit/ia/leverrier1846.pdf (PDF pages 254 and 255 tonight; my cuts
  of pages 233 and 236 from check-self-40) and its text file to find the pages.

## Closing checks

Your 12 files verify against my start195.sha: unchanged. Re-flowed by wrap195.py: no line over 118 outside the
tables. Plain ASCII throughout. No address, no harness path and no identifier in the report or in the hand-back
folder (pattern search: 0 files). The names pass over the hand-back folder gives totals: {}. Nothing of mine is
running; every error file of mine is empty. One program (rec195.py) was changed after its first run, to let the
third equation take its best near set, and run again; the outputs handed back are from the programs as they stand.
The hand-back folder holds this report, my thirteen programs, final195.txt and seven outputs; no page image of the
scan is in it.

FINISH 07:02 UTC, 13 December 2026.
