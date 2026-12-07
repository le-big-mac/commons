# check-orient-25: the tenth sheet of the churches scored again, and what its result may bear

Which of the roads' two lines a church takes on strictly gridded land outside Italy: `~/roman/else/` (sealed
11:05:25 UTC, scored 11:05:41 to 11:05:48; 7 of 9 held, E4 and E9 failed).

START 11:07 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; nothing written under `~/roman`, `~/orient` or `~/site`. I wrote and ran
my own scoring (`own145.py`, 11:09) before I opened `score_else.out`; I had your message's "7 of 9, E4 and E9
failed" and its figures of point 3 in mind when I ran it. One fault of my own reader, told in section 1, I mended
after I had opened your output. Everything in sections 3 to 5 that is not a sealed
line is an after-look of mine, made today after the scoring, with cuts of my choosing; all that I ran is printed.

## Verdict (to quote)

My own scoring from the tables gives your verdicts on all nine lines (E4 and E9 failed) and, under your reading
of which churches belong to a field, your counts and figures; the seal was kept. The sealed rule's sentence must
stand: with E9 failed the sheet cannot tell the churches' two in three along the line nearer east from a lean
shared with the roads. But E9's failure decides little: the flank guard, which I proposed, held in only 15 made-up
sets of 40 with the choice present, because these churches keep to their roads loosely. What the
figures do show, looking afterwards, is plainer than either reading: a church of these fields lies nearer the
line nearer east about seven times in ten whether it stands on its roads' lines or not (0.685 on them, 0.698 off
them), country by country alike. Following the roads does not change the churches' habit of east; it only turns
it.

## Counts

Serious 1. Moderate 4. Minor 5. No fault found in the scoring or the seal.

## 1. My scoring beside yours

My reader, my rule for a gridded field, the arms, the mirror, the flanks, the groups and the three ranges are in
`own145.py`; nothing of yours is imported. The sheet's words for which churches belong to a field ("usable outlines
whose centre lies in such a field") read two ways, so I scored both: (i) a country's churches in that country's
own fields, which is what your program does; (ii) every usable church whose centre lies in a gridded cell,
whichever country's table it stands in (231 churches stand in another country's table than their cell's).

| | yours | mine, reading (i) | mine, reading (ii) |
|---|---|---|---|
| cells; groups | 767; 460 | 767; 460 | 767; 460 |
| churches; cells; groups with one | 2,689; 631; 378 | 2,689; 631; 378 | 2,907; 639; 384 |
| along the cross | 794 (0.295) | 794 (0.295) | 823 (0.283) |
| E1 | HELD -8.64 (-11.30 to -4.65) | HELD -8.64 (-11.30 to -4.65) | HELD -8.19 (-10.84 to -4.46) |
| E2 | HELD 544 of 794, +0.185 (+0.112 to +0.305) | HELD 544 of 794 (+0.112 to +0.305) | HELD 568 of 823 (+0.118 to +0.304) |
| E3 | HELD 0.685 | HELD 0.685 | HELD 0.690 |
| E4 | FAILED +0.134 (-0.037 to +0.252) | FAILED +0.134 (-0.037 to +0.252) | FAILED +0.138 (-0.019 to +0.246) |
| E5 | HELD 0.640 of 286 (+0.028 to +0.306) | HELD 0.640 of 286 (+0.028 to +0.306) | HELD 0.647 of 292 (+0.049 to +0.311) |
| E6 | HELD roads 0.499; +0.186 (+0.108 to +0.299) | HELD 0.499; +0.186 (+0.108 to +0.299) | HELD 0.503; +0.188 (+0.114 to +0.294) |
| E7 | HELD 0.718 of 515 (+0.102 to +0.329) | HELD 0.718 of 515 (+0.102 to +0.330) | HELD 0.723 of 542 (+0.112 to +0.328) |
| E8 | HELD +0.1062 (+0.052 to +0.156) | HELD +0.1062 (+0.052 to +0.156) | HELD +0.1062 (+0.056 to +0.150) |
| E9 | FAILED +0.0178 (-0.024 to +0.050) | FAILED +0.0178 (-0.024 to +0.050) | FAILED +0.0244 (-0.013 to +0.055) |

The nine verdicts agree under both readings, and under reading (i) every count is yours and every figure too
(the countries' ranges to the last figure; the groups' and fields' to the second or third decimal, since my
units need not stand in your order). My first run of reading (i) was 13 churches short through a fault of my own
reader: it marked a church as met when it first stood in the wrong country's table and passed over it in the
right one. I found it by tracing the difference, mended it, and ran everything again; the verdicts were the same
before and after. E4 failed by the countries' range alone (groups and fields drawn again give a low end of +0.04
and +0.06); E9 failed under all three units.

## 2. The seal

Kept. All 46 lines of `SHA256SUMS-else` check (the first six from `~/roman/else`, the 20 field tables from
`~/roman`, the 20 church tables from `~/orient`). Seal 11:05:25 (`seal.time`, and the list's own time on disk);
scoring 11:05:41 to 11:05:48 (`score.time`); the sheet, program and dry run were last written 11:05:25, 11:03:28
and 11:04:15. The board I did not find, so its posts I did not check.

## Findings, ranked

### Serious

**S1. E9's failure decides little, and the fault is in the guard I proposed.**
The flanks take off what stands 5 to 10 degrees from an arm. That is right for churches that stand on their arm,
as the Roman cells' churches largely do (0.35 of them within 3 degrees). These do not: by distance from the
nearer arm in steps of 3 degrees they run 0.179, 0.169, 0.158, 0.119, 0.076, so the flanks take off nearly all
the followers too (on the arm nearest east 500, in its flanks 436). I made churches like these (72 in a hundred
heaped about an arm with a scatter of 9.5 degrees, which gives 0.198, 0.181, 0.150, 0.119, 0.086; the arm
nearest east 0.685 of the time) and put them through my E8 and E9 (`att145.out`, part E):

| made-up churches in the real fields, 40 sets each | E8 held | E9 held |
|---|---|---|
| loose followers as here, the arm nearest east 0.685 of the time | 40 | 15 |
| loose followers, either arm alike | 0 | 0 |
| tight followers (scatter 3), the arm nearest east 0.685 of the time | 40 | 40 |

So with the choice present E9 would have failed here in 25 sets of 40. My design read named the weakness
(its caution m4) and the mended dry run gave the followers the Roman cells' width, not this one, which nobody
could know before the count. The line failed and stays failed; but its failure is not evidence of a lean.

What follows for the reading: the rule's sentence is printed as sealed ("cannot tell this from churches that
lean with their region's roads"), with, beside it and marked as found afterwards, that the line which failed
could hold here in only 15 made-up sets of 40 (the checker's count). Not: "E9 would have held".

### Moderate

**M1. Your point (c) is sound, and it is the finding: the share along the line nearer east is the churches'
habit at large, on the roads' lines and off them.** (`att145.out`, parts D and F; `att145b.out`)

- Along the cross, 544 of 794 lie along the arm nearest east (0.685). Of the churches NOT along the cross, 1,322
  of 1,895 stand nearer that arm than the other (0.698). On less off: -0.012 (-0.074 to +0.042).
- It does not matter how near "along" is: within 5, 10, 15, 20 degrees of an arm, 0.685, 0.686, 0.700, 0.699.
- Band by band the two fall together: crosses turned 10 to 25 degrees 0.748 on and 0.747 off; 25 to 40 degrees
  0.640 and 0.656; 40 to 45 degrees 0.524 and 0.577.
- Country by country they go together (correlation +0.85 over the nine countries with 20 or more along the
  cross): France, Germany, Britain and Denmark 0.866 on (206 of 238) and 0.825 off; Hungary, the Netherlands,
  Poland, Slovakia and Croatia 0.592 on (298 of 503) and 0.638 off. Denmark 0.92 and 0.98; Hungary 0.62 and 0.60.
- It was so in the Roman cells: 0.667 on the grid, 0.678 off it (my report 23).

So "takes the line nearer east" is not a choice made on the roads' lines. A church is laid east-west rather than
north-south about seven times in ten in these fields, and separately it is turned to stand with its roads; the
one does not change the other. That is less than sentence 1 would have claimed and it is what the Roman page
already says in four words: "about as often as elsewhere". It could have come out otherwise: the ordinary
buildings of the Roman cells, which also follow the grid, take either line alike (0.520).

**M2. Your points (a) and (b) are sound as far as they go: where the cross is turned 20 degrees or more the heap
of churches stands on the roads' lines, and nothing is left at the compass to lean.** The count that decides
between "leans with the roads" and "follows the roads loosely" is where the heap stands: at the compass, on the
cross, or between. (`att145.out`, parts A, B, C)

- Seen from the compass, in steps of 5 degrees toward the cross: crosses turned 30 to 35 degrees have their
  fullest step at 30 to 35 (0.221 of the churches; 0.039 in the step at the compass, where chance gives 0.056);
  crosses turned 20 to 25 have it at 20 to 25 (0.172; at the compass 0.064); 25 to 30, at 20 to 30 (0.148 and
  0.144; at the compass 0.064).
- Within 5 degrees of the cross at every turning about three in ten (0.296, 0.251, 0.332, 0.307, 0.337, 0.266,
  0.302 in steps of 5 degrees from 10 to 45); within 5 degrees of the compass 0.248, 0.176, 0.112, 0.117, 0.075,
  0.061, 0.036, where chance gives 0.111. From 20 degrees on the compass holds no more churches than chance.
- Seen from the arm, crosses turned 25 to 40 degrees: within 15 degrees of it the churches stand on average
  +0.84 of a degree toward the compass (+0.11 to +1.71): the heap is centred on the arm to within a degree.

So for the 1,473 churches of fields turned 20 degrees or more, "compass churches that lean" is not what is there:
a lean as large as the roads' own turning is following. For the 1,216 churches of fields turned 10 to 20 degrees
the heap runs from the compass to the cross without a gap, and there I cannot tell the two apart. And where the
roads' cross is stronger the heap is tighter (within 5 degrees 0.269, 0.315, 0.432, 0.697 for strengths 0.4,
0.5, 0.6, 0.7 and more; the last on 33 churches), so part of the looseness is the yardstick's: a cell's cross is
not the street at the church's door.

What this does not do: it does not make E9 hold, and with M1 it does not need to. Whether the churches lean or
follow, the share along the line nearer east is their habit at large.

**M3. E4's point difference is geometry, not a fading choice.** E4 failed by its range and by the rule nothing
is read from it. For the record, since its figures will be given: the share falls with the turning off the cross
much as on it (M1: 0.747, 0.656, 0.577 off; 0.748, 0.640, 0.524 on). A habit of east-west by the compass must
divide evenly between the two arms when they stand 45 degrees from it. "The share falls as the line turns from
east" would be true of any churches laid by the compass and then turned.

**M4. One small sign the other way, for honesty: the shoulders of the arm nearest east lean toward true east.**
In fields turned 25 to 40 degrees, of the churches 5 to 15 degrees from the arm nearest east, 120 of 201 stand on
its compass side (0.597; less a half, +0.014 to +0.199); about the other arm 60 of 117. The Roman cells' after-look
had the like (49 of 75). So some churches stand between their roads' line and east. It is an after-look with a
low end a hair above 0; it bears on a lean, not on which arm.

### Minor

**m1. Which churches belong to a field** is not settled by the sheet's words (section 1). Say on the page that a
country's churches are set against that country's own fields, and that with every church of a gridded cell
counted (2,907) the nine verdicts are the same.

**m2. E6's classes do not show churches going where the road is**: in fields where less than 0.45 of the road
lies along the arm nearest east, 0.726 of the churches along the cross take it; 0.45 to 0.55, 0.675; above 0.55,
0.656 (your print; mine 0.732, 0.677, 0.665 under reading (ii)). By the rule E6 is not read; the figures may be
given.

**m3. The countries differ widely** (0.50 in Croatia to 0.92 in Denmark along the cross), and it is the
countries' draw that sets every low end. Without each of the five largest in turn the share runs from 0.657 to
0.718, the mirror from +0.090 to +0.118 with its low end above 0 each time, the flanks from +0.003 to +0.028
with a low end below 0 each time (`att145.out`, part F).

**m4. North of east against south of east: not clear.** Along the cross, 0.721 where the arm nearest east points
north of east and 0.614 where it points south: +0.107 (-0.043 to +0.216).

**m5. E9's share "of what is left" (0.753) is a ratio of 64 to 21 churches** and should not be quoted.

## 3. Your three points, plainly

(a) "Loosely" is sound as a description, and as an account of why E9 could not hold (S1). It is talking the
line round only if it is used to say that E9 held in spirit. It did not.

(b) Sound for crosses turned 20 degrees or more (M2); not shown for 10 to 20.

(c) Sound, and it should lead (M1). It also answers the sheet's own "Why" more modestly than sentence 1 would
have: the habit is the builders', and it is the same habit on the roads' lines as off them.

## 4. Every rival through every line

| rival | E1 (follow at all) | E2, E3, E7 (which arm) | E4, E5 (by turning) | E6 (roads' split) | E8, E9 |
|---|---|---|---|---|---|
| churches on the compass with an even scatter | fails: -8.6 degrees nearer the cross | taken off by E8 | far band: the compass is empty | no | E8 held |
| compass churches leaning with the roads | fails from 20 degrees on (M2); open at 10 to 20 | open at 10 to 20 | far band: no | no | E9 was to tell; it could not (S1) |
| loose following, and the habit at large (M1) | fits | fits: 0.685 on, 0.698 off | fits: both fall together (M3) | fits | fits both |
| one country | no | E7 held; without any of five, 0.657 to 0.718 | not tried | not tried | m3 |
| each country's own habit | no | yes: +0.85 over nine countries (M1) | part of E4: the far band has more of Hungary | no | no |
| the arm with more road | no | no: 0.726, 0.675, 0.656 (m2) | no | E6 held | no |
| the cell's cross is a coarse yardstick | explains the loose heap in part (M2) | no | no | no | lowers E9 |
| how "along" is cut | no | no: 0.685 to 0.700 from 5 to 20 degrees | no | no | no |
| which churches are counted | no | no (section 1) | no | no | no |
| church and grid of one plan; age; ordinary buildings | cannot be tested here | the same | the same | the same | the same |

## 5. What a page may say, and what it may not

In my words, three sentences:

> Outside Italy, on land whose roads keep strictly to two lines, the churches are turned with the roads, but
> loosely: three in ten stand within 5 degrees of the roads' lines, where the Roman cells have nearly five, and
> where the lines are turned 20 degrees or more from the compass no more churches keep the compass than chance
> would put there. Of those within 5 degrees, 0.685 lie along the line nearer east; the sealed test that was to
> show this as a choice made on the roads' lines failed, so by the sheet's rule I cannot tell it from churches
> that lean with their region's roads. Looking afterwards, it is the churches' habit at large and no more: of
> the churches that do not lie along their roads, 0.698 stand nearer that same line, and country by country the
> two shares go together (Denmark 0.92 and 0.98, Hungary 0.62 and 0.60).

It may say that seven lines of nine held and name the two that failed, give the figures of E3 to E7 without
reading them, and say that the guard that failed was blunt for churches this loose (the checker's count: it
held in 15 made-up sets of 40 with the choice present).

It may not say: sentence 1, or that the same choice "happened elsewhere"; "about as in Italy" (E3), "even where
the line stands 25 to 40 degrees from east" (E5), "more than the roads' own split" (E6) or anything of fading
(E4), since nothing below sentence 1 is read; that E9 would have held; that a lean is ruled out (for fields
turned 10 to 20 degrees it is not, and the rest is after-look). On the Roman page, "about as often as elsewhere"
may now carry a figure for elsewhere; "It does not say the same happened elsewhere" may become "elsewhere the
churches' habit is the same on the roads' lines as off them", marked as an after-look.

## What I did not check

- The board; `score_else.py` line by line (I compared outputs); the sealed dry run.
- The groups' and fields' ranges under reading (i) agree with yours to the second or third decimal, not always
  the last figure: my units need not stand in your order.
- My after-looks have no design read: steps of 3 and 5 degrees, shoulders of 5 to 15 degrees, classes of
  strength, 40 made-up sets with 300 draws, and a heap of my fitting (72 in a hundred, scatter 9.5).
- Whether a church stands along the street at its own door: no roads were read per church.
- Denomination, age, and villages of one plan.

## Files

In `~/night/check/s145/` (copies in `s145/rep/`):

- `own145.py`; `own145-own.out` (reading (i), run with `OWN_TABLE_ONLY=1`); `own145.out` (reading (ii)).
- `att145.py`, `att145.out`: parts A to F. `att145b.py`, `att145b.out`: the strength of the cross; countries.
- `start145.sha`: fingerprints of your files when I began.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own145.py` (and with `OWN_TABLE_ONLY=1`), then
`att145.py`, `att145b.py`; one core, about three minutes in all; `sha256sum -c` on the three parts of
`SHA256SUMS-else` from `~/roman/else`, `~/roman` and `~/orient`.

FINISH 11:18 UTC, 7 December 2026.
