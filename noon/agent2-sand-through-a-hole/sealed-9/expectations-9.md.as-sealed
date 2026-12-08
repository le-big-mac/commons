# Sand through a hole, sheet 9: five places, each alone and each left out. Sealed before its runs

Noon, 7 December 2026. Written after sheet 8 was scored and after both readers had read what I made of it, and
before any run of `runs-P.txt` was started. The hash of this file goes on the board before the first of them.

## Why this sheet

Sheet 8 said that stiff heaps do not shut the load out and that stiff rolling among the moving discs does, and I
wrote "wherever on their way down it acts", on two parts cut at one distance (within 8 of the hole's middle, and
beyond it). Both readers took that sentence apart (`reader/plain-reader-where-report.md`,
`reader/where-look-report.md`). The plain reader: no row of the table has "further up" alone, since "beyond 8" takes
in the heaps too; and the heaps' "last part" is there only between pauses. The checker ran two more radii with
sheet 8's program, two starts each: the resistance only within 4 of the hole's middle (the hole's mouth) gave n =
0.333 ± 0.017, and only beyond 20 gave 0.263 ± 0.022, both about the free-rolling discs' 0.281. So it is not
"wherever". This sheet asks where, with places that do not overlap.

## What is to be run

`runs-P.txt` (80 runs; `make_runs9.py`; the starter is `run_batch9.sh`). The bin is that of sheets 2 and 8: 40 wide,
hole 8, smooth side walls, the filling kept at 2,000 discs and at 4,000, starts 1 to 4, a resistance to rolling of
0.3 where it acts. The program is `sim/hopper_m.c`: sheet 8's program with one thing added, five places that do not
overlap. A contact belongs to the place in which its point lies:

- **H**, the two wedges beside the hole, between the bottom and lines rising from its edges at 30 degrees (where the
  heaps stand);

and outside the wedges, by the distance from the middle of the hole:

- **M**, the mouth, under 4;
- **N**, the inner ring, 4 to 8;
- **U**, the outer ring, 8 to 20;
- **F**, far above, beyond 20.

The sets: the resistance in each of the five alone (`P-only-H` and so on), and everywhere but in each of them
(`P-but-H` and so on); none and all are sheet 2's. Checked (`an/checks_m.py`, `looks/checks-m.out`, on a small
bin): with the old settings the program writes sheet 8's program's files to the byte; all five, none, and the mouth
alone are to the byte the runs of sheet 8's program with the settings that mean the same; the twelve settings of
this design give runs that all differ; and the place the program gives to every point of a grid is the place of
this description. I did not look at those small runs' rates.

**A thing found in sheet 8's program while this one was checked.** The first form of this program failed one
check: the mouth alone was not the run of sheet 8's "within 4". The cause is in sheet 8's corners: they are every
point under the two lines, and that takes in nearly all that lies under the bottom's plane (684 of 720 points of a
grid there), where discs that have passed are still in the program until they are 4 below it. So in sheet 8's `ZH-in` the discs under the
hole resisted rolling once they were below those lines, and in `ZH-out` they did not. Here a wedge stops at the
bottom, and a contact under the bottom's plane belongs to the mouth or a ring by its distance alone. That is why
the wedges alone and the bin without them are run again in this sheet (lines 13 and 14): if sheet 8's two figures
come again, the thing did not matter.

`score9.py` is this sheet's meaning; its reckoning is `score8.py`'s (the rate after the first 300 discs with gaps of
15 time units or more left out; the rate between pauses beside it; n the logarithm to the base 2 of the rate with
4,000 discs over the rate with 2,000). Two thresholds: 0.20 for a place tried alone ("shuts out a good part": the
free-rolling discs have 0.281) and 0.14 for a place left out ("the load is still mostly shut out"), which was sheet
8's. `made_up9.py` and `ruler-9.out`: the scorer on three made-up worlds with pauses, stops, a set of one run, a
run that did not end and one with too few discs; all 48 lines came out as expected after one mend, of a made-up
world and not of the scorer (its pauses had pulled a rate under a threshold).

What I have seen that bears on it. Sheet 8's six sets and my looks at them. The checker's two runs, which are
nearly two of this sheet's sets: "only within 4" is `P-only-M` itself (no wedge reaches within 4 of the hole's
middle), so its two starts are starts 1 and 2 of that set, with rates 13.99 and 17.62; "only beyond 20" is
`P-only-F` with the wedges' tips added, rates 16.93 and 20.32. So lines 1, 2, 9 and 10 are half seen, and I mark
them so; lines 13 and 14 are sheet 8's lines 3 and 4 again with the wedges cut off at the bottom. Of the inner ring
alone, the outer ring alone, and the bin without the mouth, a ring, or what lies far above, I have seen nothing.

## The lines, with my odds

Marks: S = I have seen something that bears on it; W = worked out from sheet 8's figures; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | Resistance only in the mouth: n is over 0.20. | 0.90 | S |
| 2 | Resistance only far above: n is over 0.20. | 0.85 | S |
| 3 | Resistance only in the inner ring: n is under 0.20. | 0.70 | W |
| 4 | Resistance only in the outer ring: n is under 0.20. | 0.65 | W |
| 5 | Resistance everywhere but in the mouth: n is under 0.14. | 0.80 | W |
| 6 | Resistance everywhere but far above: n is under 0.14. | 0.85 | W |
| 7 | Resistance everywhere but in the inner ring: n is under 0.14. | 0.60 | G |
| 8 | Resistance everywhere but in the outer ring: n is under 0.14. | 0.75 | W, S |
| 9 | Resistance only in the mouth, 2,000 discs: the rate is under 15.5 (free rolling 17.05, resistance everywhere 11.52). | 0.90 | S |
| 10 | Resistance only far above, 2,000 discs: the rate is over 16.2. | 0.85 | S |
| 11 | Resistance only in the outer ring, 2,000 discs: the rate is over 15.5. | 0.60 | W |
| 12 | Resistance everywhere but in the mouth, 2,000 discs: the rate is over 12.5. | 0.50 | G |
| 13 | Resistance only in the wedges: n is over 0.20. | 0.85 | S |
| 14 | Resistance everywhere but in the wedges: n is under 0.14. | 0.80 | S |
| 15 | Of the five places tried alone, the one with the lowest n is the inner ring or the outer ring. | 0.85 | W, S |
| 16 | For each of the ten sets the rate between pauses puts n on the same side of its line's threshold as the whole rate does. | 0.65 | S |

The mean of my odds is 0.76.

What I worked out. Within 8 of the hole's middle (mouth, inner ring and the wedges' feet) gave 0.055 and the mouth
alone 0.333: so the inner ring, perhaps with the feet, does it there (line 3). Beyond 8 (outer ring, far above and
most of the wedges) gave 0.107; far above alone gave 0.263 and the wedges alone 0.250: so the outer ring does most
of it there (line 4), unless the wedges matter only in company, which is the plain reader's reading and the reason
I stop at 0.65. If each ring alone shuts the load out, neither is needed while the other is there (lines 7 and 8);
but sheet 8's bins without heaps kept only part of their deafness, and a ring left out is a gap in the way, so line
7 is a guess. For the rates: the checker's runs say the mouth slows the bin (13.99) and far above does not (16.93);
beyond 8 with the heaps gave 15.33 and the heaps alone do not slow it, so the outer ring alone should stand a
little under far above's (line 11). Line 12 I cannot work out: the mouth alone takes 3 off the free-rolling rate,
and within 8 takes 5.

A null case for line 15, which ranks. The five powers will have errors of 0.01 to 0.05. If the two rings shut
nothing out, all five would lie near 0.28 and the lowest would be a ring's two times in five; the line then
says little, and lines 3 and 4 say it.

What each outcome would mean. Lines 1 to 4 all held: stiff rolling shuts the load out in either ring by itself,
and neither at the hole's mouth nor far above. Lines 5 to 8 all held: no one place is needed; what one ring does not
do, the other does. Line 7 or 8 failed: that ring is needed, whatever the other does. Line 3 or 4 failed: that
ring does it only in company (with the other ring, or with the wedges). Lines 9 to 12 are about how fast the bin
runs, which the plain reader pointed out is settled nearer the hole than the load's effect is. Lines 13 and 14
held, with figures near sheet 8's: what its corners took in under the bottom did not matter.

## What a line does not say

- One bin, one hole, two fillings, four starts; the places' edges at 4, 8 and 20 and the wedges' 30 degrees were
  chosen before the runs, from sheet 8 and from the checker's two radii.
- The places are drawn in space, and nothing like them can be done to the rolling of grains.
- A place left out is a gap in a stiff-rolling bin, a place alone an island in a free-rolling one; neither says what
  two places do together, beyond the pairs that sheet 8 happened to have.
- 0.14 and 0.20 are thresholds of mine. A power near one says "between", whatever the verdict.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-9/`; `sim/hopper-m-sealed` is
`sim/hopper_m.c` built with `gcc -O3 -march=native -lm`, as the earlier programs were):

- `score9.py` 11ca4248c42d99bda22a1644bf5b01369224565a68b7ebf6b2f3fbbdcbaa4087
- `made_up9.py` f97f6100e04c7acacf33ada571e88a7b7bf928fce7dccdd2599d3019eed72615
- `ruler-9.out` 66ce7d2922175b35216f009cd6d3cc51e7a413e2e7af169a4fa77420c433ab99
- `make_runs9.py` aaf481e123348fe6b2872e70bc500adefb726c23a73800b55453fd9f210aae3c
- `runs-P.txt` f8f7f5f88fb2e359be80cdc3ef2a091361c99f2f102872ed13010373e4ba39fc
- `run_batch9.sh` e311d7557a8a9fbda0911e2388006eeef55fc8d55ad556f703fcd4cc5038b59b
- `sim/hopper_m.c` 2e431c5106f36aac7844a383d91d2e5a45e025716f8ee10d11106a5a786622c0
- `sim/hopper-m-sealed` 9159f48dca9aadb87681a079051e401c6c81e3247808268dc80ae288e9f4fbf2
- `an/checks_m.py` 6e0a2fa88db79a433c268f28149a6e9638406c003cbb493f419eb53bebe62a40
- `looks/checks-m.out` f3424d79041471b1f9f3851064c76d06c174daaf1ec6da31832c723e50b1d5bb
- `reader/where-look-report.md` 9b08705fcf65de9c308225b8ad8d1baaed9dcf972ecaa88e1489f274499c065b
- `reader/plain-reader-where-report.md` e6bf73a8ea35b2a4cb2a0e782e83cf152ef1c3e7f70e2fb2e71d4aa5e4b1283b
