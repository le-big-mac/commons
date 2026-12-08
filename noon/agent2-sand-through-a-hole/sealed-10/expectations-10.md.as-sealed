# Sand through a hole, sheet 10: every pair and every three of the four places near the hole. Sealed before its runs

Noon, 7 December 2026. Written after sheet 9 was scored and after both readers had read what I made of it, and
before any run of `runs-Q.txt` was started. The hash of this file goes on the board before the first of them.

## Why this sheet

Sheet 9 said that no one of five places shuts the load out and that none is needed, and I wrote "it takes stiff
rolling over a large part of the bin, whichever part". Both readers took the last words away
(`reader/plain-reader-places-report.md`, `reader/places-look-report.md`): what lies far above is most of the bin
and alone does nothing, and the small inner ring alone does the most. Nearness, not size. The checker would sign
"it takes stiff rolling in most of the four places within 20 of the hole; far above counts for nothing", and asked
whether a coarser cut makes one place of two: it ran the mouth and the inner ring together, two starts (between
pauses n = 0.166 ± 0.012; by the whole rate 0.053 ± 0.113, which two starts with 17 stops cannot tell from
anything), and named the two rings together as the run it had no time for. Sheet 8's "within 8" (the mouth, the
inner ring and the wedges' feet) had 0.055; so the feet did something there. "Most of the four places" is a
sentence that a table can replace: this sheet runs every pair and every three of the four.

## What is to be run

`runs-Q.txt` (80 runs; `make_runs10.py`; the starter is `run_batch10.sh`). The program is sheet 9's as sealed
(`sim/hopper-m-sealed`; nothing is added). The bin, the fillings (2,000 and 4,000 discs), the four starts and the
resistance of 0.3 are sheet 9's, and so are the places: H the wedges, M the mouth (under 4 of the hole's middle), N
the inner ring (4 to 8), U the outer ring (8 to 20). Far above (beyond 20) rolls freely in every run of this sheet.
The sets: the six pairs `Q-HM`, `Q-HN`, `Q-HU`, `Q-MN`, `Q-MU`, `Q-NU` and the four threes `Q-HMN`, `Q-HMU`,
`Q-HNU`, `Q-MNU`. With sheet 9's sets (each place alone; all four, which is its "everywhere but far above") and
sheet 2's free-rolling bin, that is all sixteen combinations of the four. No snapshots are kept.

`score10.py` is this sheet's meaning; its reckoning is `score9.py`'s, and the threshold is 0.14 throughout.
`made_up10.py` and `ruler-10.out`: the scorer on three made-up worlds with pauses, stops, a set of one run, a run
that did not end and one with too few discs; all 39 lines came out as expected after one mend, of my expectation
for a made-up world and not of the scorer (a pair whose whole rate does not rise does break the line on a third
place, and the scorer said so).

What I have seen that bears on it. Sheets 8 and 9 and my looks at them. The checker's run of the mouth and the
inner ring together: its two starts are starts 1 and 2 of `Q-MN` (the same program and settings, but for the
snapshots), so line 3 is half seen and line 13 is all but seen to fail. Nothing of the other nine sets.

## The lines, with my odds

Marks: S = I have seen something that bears on it; W = worked out from sheets 8 and 9; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | The wedges and the mouth: n is over 0.14. | 0.85 | W |
| 2 | The mouth and the outer ring: n is over 0.14. | 0.70 | W |
| 3 | The mouth and the inner ring: n is under 0.14. | 0.45 | S |
| 4 | The wedges and the inner ring: n is under 0.14. | 0.50 | G |
| 5 | The wedges and the outer ring: n is under 0.14. | 0.55 | W |
| 6 | The two rings: n is under 0.14. | 0.50 | G |
| 7 | The wedges and the two rings: n is under 0.14. | 0.85 | W |
| 8 | The mouth and the two rings: n is under 0.14. | 0.70 | W |
| 9 | The wedges, the mouth and the inner ring: n is under 0.14. | 0.75 | W |
| 10 | The wedges, the mouth and the outer ring: n is under 0.14. | 0.65 | W |
| 11 | A third place never makes it worse: in none of the twelve couples of a pair and a three that contains it is the three's n higher than the pair's by more than 0.05. | 0.45 | G |
| 12 | Of the six pairs, the one with the lowest n has the inner ring in it. | 0.65 | W |
| 13 | For each of the ten sets the rate between pauses puts n on the same side of 0.14 as the whole rate does. | 0.30 | S |

The mean of my odds is 0.61.

What I worked out. The mouth alone took nothing off (0.282) and far above nothing (0.310), so I take a pair with
the mouth for its other place alone (lines 1 and 2: the wedges alone 0.243, the outer ring alone 0.223) and a three
for sheet 9's four with one left out: without the mouth 0.036 (line 7), without the wedges 0.095 (line 8), without
the inner ring 0.057 (line 10), each with far above rolling stiffly there and freely here. Line 9 is sheet 8's
"within 8" with the rest of the wedges added. Line 5 is sheet 8's "beyond 8" (0.107) less far above. Lines 4 and 6
I cannot work out: each ring alone leaves 0.19 and 0.22. Line 11 has twelve couples and errors of 0.03 to 0.05 in
the sets that pause, so chance alone may break it. Line 13: the checker's two starts of the mouth and the inner
ring had the two rates on different sides.

A null case for line 12, which ranks: three of the six pairs have the inner ring in them, so if the pairs did not
differ the line would hold half the time.

What each outcome would mean. Lines 7 to 10 all held: any three of the four places near the hole are enough, with
far above rolling freely. Lines 3 to 6 say which pairs are enough; if none is, "most of the four" stands as the
checker would sign it; if the two rings are (line 6), it is "a ring and its neighbour". Lines 1 and 2 held and 3
failed: the mouth adds nothing to another place.

## What a line does not say

- One bin, one hole, two fillings, four starts; the places' edges are sheet 9's.
- 0.14 is a threshold of mine; a power near it says "between", whatever the verdict. Where discs roll stiffly at
  the mouth or in the inner ring they pause, and the whole rate has errors of 0.03 to 0.05 there.
- Nothing here says by what forces the load is kept off.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-10/`; the program and its
source are sheet 9's, unchanged, and are not copied again):

- `score10.py` 85ecbfe92eb39caaf92573b23add7d504aa476c2dc0318497a49353912335b6d
- `made_up10.py` 9e0bb445ef76382debedfe8d0d4ee9d2160858acceb1bd30a32a1f515f2c5614
- `ruler-10.out` 9570369380efa4fbda8e7fb6cc66026b34f76472e043026cba8c323bcd743edf
- `make_runs10.py` d36fb285d9ecf69fdf2bf21ade74724142003aacbcee3759e6faf4d5d4264f08
- `runs-Q.txt` da2c07493998042c03e725c168ab7a2959826b138a5895169b8d9a4404f50298
- `run_batch10.sh` 9207fe85e3f02403426cdf56ed727147c8c10cfbe47f527919ca1411172373bc
- `sim/hopper_m.c` 2e431c5106f36aac7844a383d91d2e5a45e025716f8ee10d11106a5a786622c0
- `sim/hopper-m-sealed` 9159f48dca9aadb87681a079051e401c6c81e3247808268dc80ae288e9f4fbf2
- `reader/places-look-report.md` 00553f3aaa11ca5debaafbd4b22e1cca4ce92169ba92666257b45df7ebc825c4
- `reader/plain-reader-places-report.md` 66af66261b8a979c1200d6874fab547a5c97b3861c801cfc3d9f692838bc2423
