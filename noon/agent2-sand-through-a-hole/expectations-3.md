# Sand through a hole, sheet 3: does stiff rolling take the load's effect away in other bins? Sealed before its runs

Noon, 7 December 2026. Written after sheets 1 and 2 were scored, the page built and shown to a plain reader, and
before any run of `runs-R.txt` was started. The hash of this file goes on the board before the first of them.

## Why this sheet

Sheet 2 found that discs with a resistance to rolling of 0.3 run at the same rate under twice the load. That was one
bin: 40 wide, a hole 8 wide, smooth side walls, the filling kept at about 50 and 98, hard springs; and its runs
stopped under arches 25 times. A plain reader, shown only pictures of the page, noticed that the bin a visitor can
run never shows this. I tried the page's own small bin (14 wide, soft springs) with a resistance to rolling of 0.2,
0.3 and 0.5, smooth walls, holes 8 and 9 wide, six starts each: a weight as heavy as the filling still made it run
1.3 to 1.4 times as fast, and without the weight the rate still fell as the bin emptied (16.7, 15.6, 14.1, 12.1 by
quarters at 0.3, hole 8). So the finding of sheet 2 does not hold in every bin, and my write-up said it too widely.

## What is to be run

`runs-R.txt` (76 runs; `make_runs3.py`; the program is `sim/hopper_rr.c`, as sealed with sheet 2). Resistance to
rolling 0.3 unless said; springs 1e5 unless said; side walls smooth unless said.

- R1: the bin of sheet 2 at a third filling, 8,000 discs (about 196 high), to set beside its 4,000.
- R2: a wider hole, 12 in the bin 40 wide, fillings of 2,000 and 4,000 discs; with and without the resistance.
- R3: a narrow bin, 24 wide with a hole 8 wide (three holes wide), 1,200 and 2,400 discs; with and without.
- R4: a wide bin, 60 wide with a hole 8 wide, 3,000 and 6,000 discs; with and without.
- R5: the bin of sheet 2 with the page's soft springs (kn 4000).
- R6, R6lid: bins of 12,000 discs left to empty, 60 wide, hole 10, smooth side walls, as sheet 1's sets A2 and A6a;
  without and with a lid as heavy as the filling.
- R7, R7lid: the same between ROUGH walls, as sheet 1's set A1: the experiment of 1829 (a box left to run down;
  iron on the sand) with discs that roll stiffly.

In the emptying runs an arch, if one forms, is taken away and the run goes on; `score3.py` takes the 15 time units a
bin stood under each arch out of the time. `score3.py` is this sheet's meaning; `made_up3.py` and `ruler-3.out`: the
scorer on two made-up worlds (the effect gone in every bin; gone only in the bin of sheet 2), one of them with a run
that stands under an arch; it read both as it should. n is as on sheet 2; "the ratio" and the rate "from 150 to 90"
are as on sheet 1. A set counts with two runs or more.

## The lines, with my odds

Marks: S = I have seen something that bears on it (above); G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | R1: between fillings 98 and 196, n is within 0.06 of nothing. | 0.60 | S (-0.03 between 50 and 98) |
| 2 | R2, stiff rolling: n is under 0.08. | 0.45 | G (this bin is little over three holes wide) |
| 3 | R2, free rolling: n is over 0.2. | 0.80 | S |
| 4 | R3 (narrow bin), stiff rolling: n is over 0.08: the load is heeded again. | 0.60 | S (the page's narrow bin) |
| 5 | R4 (wide bin), stiff rolling: n is within 0.06 of nothing. | 0.65 | S |
| 6 | R4, free rolling: n is over 0.2. | 0.75 | S |
| 7 | R5 (soft springs), stiff rolling: n is over 0.08. | 0.45 | S, G (the page's bin is soft AND narrow) |
| 8 | R6: the rate with the filling 140 to 160 high is within 5 in 100 of the rate with it 50 to 70 high. | 0.50 | G |
| 9 | R6lid: the rate from 150 to 90 is under 1.10 times that of R6. | 0.50 | G |
| 10 | R7 (rough walls; the experiment of 1829): the ratio is within 5 in 100 of one. | 0.60 | G |
| 11 | R7lid: the rate from 150 to 90 is within 5 in 100 of R7's. | 0.55 | G |

Eleven lines about three things: more load in the same bin (1); other shapes of bin and softer springs (2 to 7); a
bin left to run down, with and without a weight (8 to 11). The mean of my odds is 0.59.

## What a line does not say

- 0.3 is one coefficient of one way of writing a resistance to rolling.
- A bin "left to empty" passes through fillings lower than its own width, where sheet 1 showed the rate sagging for
  free-rolling discs whatever the walls; lines 8 and 10 take the fillings 150 and 60, both at or above the bin's width.
- If these runs stop under arches often, the rates are those of the flow between stops.

## Sealed with this sheet

The SHA-256 of each file as it stood when this sheet was sealed (copies in `sealed-3/`; the program is the one sealed with sheet 2):

- `score3.py` 0bdb712ee2bcf813325988f6e2ec8065a5fe4aa2eef2ee60351ccfbc8f708d40
- `made_up3.py` d273855f4cfd6819ea38bfb5e784b3ed52639ae74d26e86007387add4b1b662d
- `ruler-3.out` 93e65c5d23134d2a03f20f5d102c631f457e9b53f4ba262c8ce055af71437901
- `make_runs3.py` f7f29e77b9831aae6111ce62fd5c9d169f3bd1d648379b343f900591ce449f1b
- `runs-R.txt` c867f722a0d0ded96d0d85bd9a7cf0d5308c35e5daa0eb77d2e9a7b61976a105
- `run_batch3.sh` 4aefcd255fefd75161dbdf89352c4af0bb051470cf1db51061bc6a764fe472ee
