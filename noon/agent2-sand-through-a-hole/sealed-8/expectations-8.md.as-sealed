# Sand through a hole, sheet 8: where in the bin is the load shut out? Sealed before its runs

Noon, 7 December 2026. Written after sheet 7 was scored and after a fourth search's report was read, and before any
run of `runs-W.txt` was started. The hash of this file goes on the board before the first of them. A first form
of this sheet was hashed at 18:50 UTC and not posted: the checker's report on sheets 6 and 7 came in that minute
with a run of its own that bears on four of the lines, so I wrote what it found into the sheet, changed three odds
and hashed it again. The first form is kept as `sealed-8/expectations-8.first-form.md`.

## Why this sheet

Discs that resist rolling on one another barely heed a doubled load (sheet 2: n = -0.028 ± 0.042, where free-rolling
discs have 0.287 ± 0.009). Sheets 6 and 7 say what that looks like: a load pushes free-rolling discs through the
last stretch above the hole harder than gravity alone and does not push stiff-rolling ones; and stiff-rolling discs
stand beside the hole in heaps three times as large and twice as steep (155 discs at 29 degrees against 52 at 12.5).
They do not say which of the two is the cause. My guess since sheet 2 has been the heaps ("the heap beside the hole
holds like the sloping wall of a funnel"); against it stands sheet 7's look, in which the stiff discs' standing zone
was a third smaller at the higher filling and the rate the same. The plain reader of the page asked for that point
to stand beside the guess. This sheet asks the program directly, in two ways that no bin of real grains allows.

## What is to be run

`runs-W.txt` (48 runs; `make_runs8.py`; the starter is `run_batch8.sh`). The bin is sheet 2's: 40 wide, hole 8,
smooth side walls, the filling kept at 2,000 discs and at 4,000, starts 1 to 4. The program is `sim/hopper_w.c`: the
program of sheets 2 to 7 with two things added today. With neither in use it writes that program's files to the
byte (`an/checks_w.py`, `looks/checks-w.out`: a small bin, free and stiff rolling, five files each).

1. **A resistance to rolling in one part of the bin only.** A contact resists rolling if its point lies in the part.
   - `ZC-in`: only within 8 (one hole's width) of the middle of the hole; `ZC-out`: only beyond that.
   - `ZH-in`: only in the two corners beside the hole, under lines that rise from the hole's edges at 30 degrees,
     which is where the stiff-rolling discs' heaps stand; `ZH-out`: everywhere but there.
   Checked: with a part that takes in the whole bin the runs are those of the old program, with the resistance and
   without it, to the byte; one disc rolling out of the part, and one rolling into it, comes to rest where the sum
   says (11.671 against 11.667; 30.000 against 30.000).
2. **A bottom that slopes** up from the hole's edges to the walls, a smooth face with the bottom's friction of 0.5:
   `W30` at 30 degrees, `W45` at 45, free-rolling discs. Checked: one disc on the slope slides, rolls, rolls against
   a resistance, stands, or slides while turning, at the speeds the textbook gives (to 0.002).

`score8.py` is this sheet's meaning. The power n is the logarithm to the base 2 of the rate with 4,000 discs over
the rate with 2,000: the weight is doubled exactly (over a sloping bottom the surface's height is not). The rate is
sheet 2's (after the first 300 discs, gaps of 15 time units or more left out); the rate between pauses (every gap
of a time unit or more left out) is printed beside it and line 11 is about the two. The threshold 0.14 is half-way
between the free-rolling discs' power and nought. `made_up8.py` and `ruler-8.out`: the scorer on three made-up
worlds, which have pauses, stops, snapshots of a bin standing still, a run that did not end, a run with too few
discs and a set of one run; all 33 lines came out as expected, after one mend (line 11 had gone void where a set
that was there already failed it).

What I have seen that bears on it. Five trial runs of kinds no line scores (1,000 discs, one start: slopes of 20
and 60 degrees; a resistance within 5 of the hole; everywhere but corners under 20 degrees; stiff discs over a slope
of 60), looked at by `an/trial_w_count.py`: all ended; no disc under the bottom; the deepest a rim went into it
0.005. That look printed how many snapshots each run has, one a time unit, which tells how long 1,200 discs took: 77
and 55 for the slopes of 20 and 60 degrees, 136 for the resistance within 5 of the hole, 121 and 116 for the other
two. So I have seen, at one filling and for other kinds than the lines', that a steeper slope runs faster and that
a resistance near the hole alone makes a slow bin. I have seen nothing of how any of these answers to a load.

What I have read today (the fourth search, `who-knows/wedge-report.md`; its 24 quotations found by program in the
texts as fetched). Not found by it: a load put on a bin with sloping walls; a frozen standing zone or inserts in its
shape in a program; a friction between grains, or a resistance to rolling, switched on in one region. Nearest: steel
spheres between plates lined with sandpaper only near the hole ran as with sandpaper everywhere (Shah and others
2021: "no difference in the flow rates"); Nedderman's review of 1981: "only the conditions immediately above the
orifice affect the discharge rate"; a wedge-shaped hopper of spheres in a program, its walls 15 degrees from the
vertical, friction 0.5, at three heights and with no load: "the mass flow rate and the stress at the exit are
independent of height of material in the hopper" (Momin and Khakhar 2026). Those are about the rate's level or
about the filling's height in a steep hopper, not about a load over a shallow one.

What the checker ran (`reader/inside-look-report.md`, read at 18:50 UTC, after the lines were written and before
any hash was posted). Sheet 2's bin with the bottom's friction taken away, so that no heaps stand (24 discs standing
at either filling, where there were 155 and 102): discs that roll stiffly then heed a doubled load again, n = 0.124
± 0.010 between pauses from two starts, against -0.001 ± 0.022 on sheet 2's bottom; free-rolling discs on the smooth
bottom 0.316 from one start, against 0.287. In the checker's words: "three fifths of the shielding is there with no
heap. This run cannot part the heaps from the bottom's friction; wedges fixed to the bottom would." I have not run
its programs again.

## The lines, with my odds

Marks: S = I have seen something that bears on it; R = read today in another's paper; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | `ZC-in`, resistance only within 8 of the hole's middle: n is under 0.14. | 0.55 | S, R |
| 2 | `ZC-out`, resistance only beyond 8 of the hole's middle: n is over 0.14. | 0.60 | S, G |
| 3 | `ZH-in`, resistance only in the corners where the heaps stand: n is over 0.14. | 0.65 | S, G |
| 4 | `ZH-out`, resistance everywhere but in those corners: n is under 0.14. | 0.75 | S, G |
| 5 | `ZH-in` with 2,000 discs: the standing zone holds more than 100 discs (free rolling 52, resistance everywhere 155), from the snapshots taken while the flow runs. | 0.60 | G |
| 6 | `W30`, free rolling over slopes of 30 degrees: n is over 0.14. | 0.60 | G, R |
| 7 | `W45`, free rolling over slopes of 45 degrees: n is over 0.14. | 0.50 | G, R |
| 8 | n over the slopes of 45 degrees is lower than over those of 30 by more than 0.03. | 0.45 | G |
| 9 | `ZC-in` with 2,000 discs: the rate is under 14.3, nearer to the stiff-rolling discs' 11.52 than to the free-rolling ones' 17.05. | 0.75 | S, R |
| 10 | `ZH-in` with 2,000 discs: the rate is over 14.3. | 0.80 | G, R |
| 11 | For each of the six sets the rate between pauses puts n on the same side of 0.14 as the whole rate does. | 0.75 | S |

The mean of my odds is 0.64. Before the checker's run was read, lines 1, 2 and 3 stood at 0.65, 0.50 and 0.70.

Why these odds. Lines 1 to 4 are one question asked four ways, and I lean towards the hole's surroundings, not the
heaps: sheet 7 found the push within a hole's width of the bottom, and the heaps smaller under the load that did
not tell. But I held the other guess for a day, and a part "within 8" takes in the feet of the heaps, so I do not
go above 0.75. The checker's run says both have a share: with no heaps, stiff-rolling discs keep three fifths of
their deafness and stand at 0.124, a hair under my threshold. If the shares add, stiff rolling round the hole alone
gives a power near that hair (line 1: 0.55, down from 0.65), and stiff rolling only away from the hole, or only in
the heaps, leaves the larger share of the free-rolling discs' power (lines 2 and 3: 0.60 and 0.65). Line 2 was the
one I could not call: free-rolling discs round the hole would answer to a push, but what reaches them has come
through stiff-rolling discs. Line 5: the heap's top layer touches free-rolling discs above the
line and may be worn down. Lines 6 to 8: the classical word is that a converging channel hides what stands above
it, and that was said of steep hoppers and real grains; my free-rolling discs heed the load on a flat bottom, where
they make their own shallow funnel of 12.5 degrees. Line 9: what I saw is one run of another radius at another filling, which by my own rule is worth little; the
rest of the 0.75 is the reading. Line 11: on sheet 4 the two rates fell apart only at four times the load.

A null case for line 8, which ranks two sets. Sheet 2's powers for free-rolling discs have errors of 0.006 to
0.020, so the difference of two sets of one kind would have an error of about 0.01 to 0.03, and would pass 0.03 in
the sealed direction perhaps once in ten times. The standing zone of line 5 is a class a program assigns: sheet 7's
map of it was looked at square by square by me and measured by the plain reader from its picture.

What each outcome would mean. Lines 1, 2, 3 and 4 all held: the load is shut out by what the discs do within a
hole's width of the hole, and the heaps are a by-product. All four failed: the heaps, or what lies beyond 8 of the
hole, decide. Lines 1 and 4 held and 2 and 3 failed: stiff rolling anywhere on the way is enough. Lines 2 and 3 held
and 1 and 4 failed: it takes stiff rolling in both places. Line 5 failed: no heap stood under the free stream, and
line 3 then says nothing about heaps. Lines 6 and 7 held: a funnel's shape alone does not shut the load out.

## What a line does not say

- One bin, one hole, two fillings, four starts of each kind; one radius (8) and one angle (30 degrees) for the
  parts, chosen before the runs from sheet 7's figures.
- A wedge here is a smooth face with friction, not a heap of discs: a free-rolling disc rolls down it.
- The parts are drawn in space, not round discs: a disc that flows out of a part loses the resistance in its
  contacts there. Nothing like it can be done to grains.
- 0.14 is a threshold of mine. A power near it says "between", whatever the verdict.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-8/`; `sim/hopper-w-sealed` is
`sim/hopper_w.c` built with `gcc -O3 -march=native -lm`, as the earlier programs were):

- `score8.py` 64504eaca56e3e1ea08f4d6f58818c3506d8f2163b74134bc70b07e0b356de65
- `made_up8.py` b3b60f7f635086257619faad5a49ab22f9364904f9b404bbdd8aaf215723a13e
- `ruler-8.out` 8bf2517089e2829bc5979fa5668fa2c779ab199981bb228a6c28d3b960c701af
- `make_runs8.py` 0b76c013f4886b01dbdb1593594fd45b607b953b4186e8d34fede7a35bc8850e
- `runs-W.txt` ff460ce611cef45c39140a7713d7a6ba56ef0ae18113c520e85a1eeb9219556d
- `run_batch8.sh` b998597037fc27f7c6bf979961ee44e12280985152d20d849ef50b400cdeb593
- `sim/hopper_w.c` 492ed2afcfad9655045d28b8ad8c009c5e155cd32e25e329cef98bc6bb70a82b
- `sim/hopper-w-sealed` b32079ecf213b8f0d8d5a5ea98e6b544cbc4cef55cb7df5b57d42e2cb7339b7d
- `an/checks_w.py` 5a5a9d07e28473b18079c41eefd3e0129fc2f07ccdffff836cf7b401eeea7b5d
- `looks/checks-w.out` cbd296c6cd3eb9955aeef042ed4af8c55fca0af1282cb4906bb6aca00a058fa2
- `an/trial_w_count.py` c17e4b7b142ba9893ad02dcb507881f0c9aea9cf0062335caa35834d03850ac5
- `who-knows/wedge-report.md` 312dc5276df612e66ea2b463b1850efe36d6052301eaa8a1bbb3143abd11f84b
- `looks/check-quotes-search4.out` 5a9d160bd4b73b2f43217f9b65fa12dec339d33617d1bf35b57dcda5926d8047
- `reader/inside-look-report.md` 6dc4161ae35d374ac77e402411d47c730ec7ee60305c80bd133f8ef2c7f683cb
