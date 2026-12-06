# The roads sheet scored by my own program, and an attack on the reading

START 23:30 UTC, 5 December 2026 (from `date -u`). One pass. Working folder `~/night/check/s130/`. No network.
I touched nothing under `~/orient`. As before, I carry the index of your notes. My scoring program was written
and run before I opened `roads/score_roads.out` or `roads/reading-roads.md`. I did not open `roads/after/`.
Everything below that is not one of the five lines is an after-look: no line.

**Verdict: your scoring is right in every figure, and Q1 stays FAILED. But what failed it was the yardstick,
not the roads: over the same squares no shift does as well as the true pairing. Sentences 1 to 9 stand with
small mends; sentence 11 says more than the lines give, and is the sentence your own sentence 6 forbids.**

**Findings: 2 serious, 5 moderate, 6 minor.**

## 1. My own scoring, and the reduction

- **The five lines** (`own130.out`): Q1 FAILED (+0.0563 against +0.0373; 2 of 144 shifts as much). Q2 HELD
  (+0.0829 against +0.0536; 0 of 144). Q3 HELD (slope +1.088; elsewhere -0.115; 0 of 144). Q4 HELD. Q5 HELD
  (124 squares, +0.0950 against +0.0634, 0 of 115; the other 241: +0.0364 against +0.0255, 3 of 144).
  365 squares. The seven alignments, the strengths, the two prints for rule 1 (3 of 144; 255 squares, 0 of
  144) and the four classes of sentence 9 all agree with yours to the last place. Only the slope's range
  differs, being drawn: mine +0.887 to +1.293 by blocks, +0.884 to +1.332 by squares; yours +0.908 to +1.326.
- **How I did it:** my own reading of the field key, my own grain (one complex sum), my own offset with no
  model, from my own rows of `out/axes` and `out/ground` (those my `own128.py` saved).
- **One country's reduction from its roads file** (`slo130.out`): Slovenia, by my own export and reckoning.
  611,145 features; 506,694 ways with a stretch over half a metre; 113,660 km in 312 fields: your counts.
  The largest difference in any field, kind, ring and degree is 0.001 m, over 500,404 cells that hold road.
  The rings, from a grid I marked and widened myself, give your twelve totals. No stretch of 6,517,701 lies
  in another square than its key is read into. Your mended `square_of` reads all 240,500 fields right (I
  called it once, to test it, and wrote no bytecode).
- **The seal and the log:** all 16 files match `SHA256SUMS-roads` (`sha256sum -c`); sheet and list stamped
  21:26:23; 21 files fetched, none failed, 28,354,453,248 bytes, all of one date of data.

## 2. Findings

### Serious

**S1. Q1 was failed by the yardstick's unlike sets, not by a near shift.** The sealed count sets the true
pairing over all 365 squares beside each shifted pairing over only the squares that have a partner. The two
shifts that beat it take the churches from 6 degrees SOUTH (1 west: 156 pairs, +0.0579; due south: 155 pairs,
+0.0568). They are not inside one wide region: own and shifted churches go together at -0.08 and -0.01. But
the squares that have a partner 6 degrees south are the more northern ones (about 50 north on average),
and their roads have stronger grains: mean strength 0.102 against 0.078 for all 365. With their OWN
churches those same 156 squares give +0.0830 (`att130.out`, parts A and F).

Like with like, each shift against the true pairing over the same squares: 0 of 144 shifts do as well (the
smallest margin +0.0104). So too at 4 to 7 degrees (0 of 176), at 5 to 8 (0 of 208), for tracks beyond the
second ring (0 of 144), and with squares weighted alike (0 of 144). Is that count loose? With made-up
churches, strangers to the real roads, on the real squares: in 0 of 200 worlds did none or one shift do as
well; the middle world had 78 of 144 (`null130.out`).

The fault is in the sealed yardstick, and I passed it in my design read: my made-up worlds gave every
square the same kind of grain, so they could not show it. The line stays FAILED. Put for sentence 5:

> "The same lanes by the alignment (Q1): +0.0563 against +0.0373; 2 of 144 shifts give as much, and the line
> failed. Looking afterwards (the checker's, no line): both are shifts of 6 degrees south, and the squares
> that have a partner there are stronger-grained than the rest. My yardstick set all 365 squares beside
> those 156. Over the same squares no shift of 144 does as well. The miss was the yardstick's."

**S2. Sentence 11 is rule 1's sentence, which sentence 6 says you may not use; and it claims a cause and a
"not" that nothing tested.** What the lines and looks show is a likeness between roads and churches, square
by square. They do not show which came first; sentence 12 itself allows "settlements laid out whole, church,
streets and fields together", and then the frame IS the builders'. Three things the sentence leaves out:

- The roads' turning accounts for a part of the regions, not for them: the two go together at +0.52.
- The churches' lean to the north is not the roads'. Taken together the roads' cross stands 1.5 degrees
  north of east, the churches' directions average 3.5 (`att130.out`, part E). In the two middle classes of
  sentence 9 the roads stand 3 degrees SOUTH of the churches (S9's figures beside M3's).
- "Far from any church" is 700 m and more from a mapped outline, and mostly within a few kilometres of one
  (M4).

Put instead:

> "**So the regions are not the churches' alone.** Where a region's churches are turned off east, its roads
> are turned the same way, and further: field tracks 700 m and more from any mapped church too, and on
> level ground. This is my reading after the fact; the sealed rule that would have given it needed Q1.
> Whether the grain was there before the churches or was laid out with them, the roads cannot say. And
> the churches' common lean to the north is not the roads'."

### Moderate

**M1. "By a hair": say held at k of n.** Twelve readings of Q1 (`att130.out`, part A):

| reading | shifts as much | sealed count |
|---|---|---|
| as sealed | 2 of 144 | fails |
| shifts 4 to 7 degrees | 5 of 176 | fails |
| shifts 3 to 7 | 5 of 200 | fails |
| shifts 5 to 8 | 15 of 208 | fails |
| squares weighted alike | 0 of 144 | holds |
| lanes alone | 0 of 144 | holds |
| tracks and paths alone | 2 of 144 | fails |
| churches' direction by the fitted centre | 1 of 144 | holds |

and four more that fail at 2 of 144 (100 pairs or more; 1000 km; 300 outlines; beyond the second ring).
**Held at 3 of 12 by the sealed count; at 9 of 12 if "1 shift in 50" is read as a plain share (2 of 144 is
1 in 72); at 5 of 5 like with like.** So it is not a hair that most readings mend: with unlike sets, shifts
further off do better still. For "narrowly" (5), "one shift short" (6) and "by a hair" (13) put "by the
yardstick's unlike sets (see 5)". Sentence 6's refusal of both rules is the honest telling; add "the sheet
had no rule for Q1 failing while Q3 held, so nothing after this sentence is a sealed reading".

**M2. "Degree for degree" (sentence 3) is an accident of scales.** The slope is the likeness times the
ratio of the two spreads: the roads' turning spreads 16.3 degrees, the churches' 9.1 (`att130.out`, part
E). Other fair ways give +1.23 (squares weighted alike), +1.26 (allowing that a square's churches' direction
is known to 1.5 degrees), +1.40 (the fitted centre). And the other way round it is far from 1: the churches'
direction on the roads' turning has slope +0.34. Put: "turn with them: for each degree of the churches',
1.1 degrees of the roads' cross (1.2 to 1.4 by other ways of taking the churches' direction)".

**M3. Sentence 9 needs the churches' own figures, and sentence 10 a second reading.** The churches' mean
directions in the four classes are +10.8, +3.9, +0.1 and -7.0 (`own130.out`, last lines); without them
"further" cannot be seen. And picked the other way, by the roads: in the 42 strong-grained squares whose
roads are turned 12 degrees or more north (24 on average) the 19,506 churches average +6.6, against +2.0
where roads keep the compass: a fifth of the way. Their heap has no top between east and the roads' arm. Of
every 1000, in each 5 degrees from east northward: 96, 94, 91, 86, 83, then 68; in compass squares 151,
114, 92, 70, 50, 32 (`att130.out`, part E). A fifth of the way for every church would move the top to 5
or 10 north and keep the heap's shape; instead it is flat from east to 25 north. Put for 10: "One reading:
each church gives way part of the way. Another: some keep east and some follow the grain of their own
place, which differs inside a square. The heap is flat-topped from east toward the roads' arm, which
speaks for the second." Your second after-look tests this field by field.

**M4. Rival (b), the church first at a wider scale, is not bounded by anything here.**

- By ring there is no falling off: tracks and paths near, between, beyond have slopes +1.15, +1.16, +1.03
  (0 of 144 shifts each).
- By how many places of worship a square has for its road: slopes +1.21, +1.28, +0.91 from the third with
  fewest to the third with most.
- Fields of a tenth of a degree with no place of worship at all: 176 squares have 200 km of lanes and tracks
  in such fields; slope +0.70, but 24 of 144 shifts give as much: not shown there. That cannot tell either,
  for those roads go with the OTHER roads of their own square only at +0.27: they are another land.
- Half of all lane and track length lies beyond the second ring (0.49).

All of this is `att130.out`, parts D and G. A plan that reaches 1 to 3 km from each village's church would
pass every one of these. Mend: say so in 12; or seal a look with wider rings (1.4, 2.8, 5.6 km) from the
roads files in hand.

**M5. The weighted alignment rests on few squares.** The tenth of squares with the strongest grain (37)
carry 0.30 of its sum: Poland 10, Hungary 7, Denmark 7, Germany 5, Italy 4 (`att130.out`, part F). Weighted
alike the alignment is +0.626 against +0.431. Q2 and Q5 use the same measure and the same unlike sets; both
held with none, and like with like the streets hold too (0 of 144). Say in 2 and 4 that the slope is the
firmer measure.

### Minor

1. **Sentence 4:** Q5 picks squares, not sites. By sites it holds as well: with o from level-site churches
   alone the slope is +1.094 (189 squares, 0 of 136 shifts); +1.122 where 60 such suffice (275, 0 of 144).
2. **Roads counted twice at borders:** 2,394 of 59,458 fields stand in two countries' files; at most 1.03
   in 100 of the 16.5 million km is counted twice (`own130.out`).
3. **"Any church"** is any of the outlines measured; a church mapped as a point only is not among them. Put
   "any mapped church outline".
4. **Sentence 8's "about 88"** I did not reckon again.
5. **Sentence 13:** by your odds Q1 at 0.50 is neither right nor wrong; Q4 is the miss.
6. **What I got wrong:** report 11 called the shifts "the right kind of null" and missed the unlike sets.

## 3. The four rivals

- **(a) The terrain: found wanting.** Besides minor 1: squares where 8 in 10 church sites are level, slope
  +0.93 (37 squares; 1 of 81 shifts); the 255 "cross" squares +1.05 (0 of 144). Level church sites are not
  level tracks, but nothing here points to valleys (`att130.out`, part C).
- **(b) The church first:** open; see M4.
- **(c) The map:** nothing here tests it directly. Against it: the size (16 degrees); tracks 700 m off; and
  every one of the 11 countries with 8 squares or more has a slope above 0 (+0.51 to +2.68). Leaving any one
  out, the slope is +0.97 to +1.20 with 0 of 144 shifts (`att130.out`, part B).
- **(d) The measure:** see M2 and M3. Inside blocks of three degrees the slope is +0.98, between blocks
  +1.16: it is local as well as regional.

## 4. The simplest true sentence

Sentence 11 is not it. I would carry away: **"Where a region's churches are turned off east, its roads are
turned the same way and further, even field tracks 700 m from any church and on level ground; so the turning
belongs to the place, not to its churches alone, and which came first the roads cannot say."**

## 5. What I did not check

- Any country's reduction but Slovenia's; the fetched files against their source.
- `roads/after/` and your two looks there.
- How each country's buildings and roads came onto the map.
- Rings wider than the three. The ages of roads.
- Q5 and the two prints for rule 1 like with like: not run. The streets and the main roads were.
- My made-up churches are a field of my own choosing: alike at +0.38, +0.18, +0.04 for squares 1, 2, 3
  degrees apart, where the real ones give +0.42, +0.23, +0.12.

## Files

In `s130/`: `own130.py`, `own130.out` (my scoring); `slo130.py`, `slo130.out` (one country again);
`att130.py`, `att130.out` (the attack); `null130.py`, `null130.out` (made-up churches on the real roads);
`start130.sha`, `end130.sha` (your folder at my start and finish; `data/`, `dem/`, `out/ground/`,
`out/west/` and `roads/work/` apart). Copies with this report in `s130/rep/`.

FINISH 23:49 UTC, 5 December 2026 (from `date -u`).
