# The old sheet scored by my own program, the reading attacked, the draft section read

START 01:10 UTC, 6 December 2026 (from `date -u`). One pass. Working folder `~/night/check/s133/`. No network.
I touched nothing under `~/orient`. As before, I carry the index of your notes. My scoring program was written
and run before I opened `old/score_old.out`, `old/reading-old.md`, `old/after/` or `old/draft-section.md`.
Everything below that is not one of the four lines is an after-look: no line.

**Verdict (to quote): "My own program gives the same four verdicts and the same slopes. The sealed sentence
stands: the churches built before 1500 already turn with today's roads, in open country as in towns, and
without France's century-dated churches too. The contrast drawn afterwards between old and later churches
does not stand as written: among churches that lie within 20 degrees of east the two give the same."**

**Findings: 1 serious, 4 moderate, 6 minor.**

## 1. My own scoring

From my own reading of `out/axes` (my usable rule, my own reader of years) and of `out/roads`, the slope
church by church, my own shifts (`own133.out`):

| line | mine | yours |
|---|---|---|
| O1 | HELD: +0.221, low end +0.146, 144 of 144 | HELD: +0.221, +0.145, 144 of 144 |
| O2 | HELD: +0.221 against +0.207 | HELD: the same |
| O3 | FAILED: -0.112 (-0.190 to -0.011); twice the spread 0.105 | FAILED: -0.113, the same range |
| O4 | HELD: +0.246, low end +0.172, 144 of 144 | HELD: +0.246, +0.171, 144 of 144 |

- **The two prints:** rule 1, +0.304 and 144 of 144, agrees; rule 2, +0.326 against +0.104. Both as yours.
- Every slope of your twelve groups is mine to the third place. My reader of years makes 6,701 old churches
  where yours makes 6,692; nothing turns on the nine. The four makeups are yours to the third place.
- The seal: all 11 files match `SHA256SUMS-old`; sheet and list stamped 01:08:05, the scoring 01:08:14.

## 2. Findings

### Serious

**S1. Sentence 9's second half, and the draft's "The old church keeps its region's turning; the later one
keeps to the roads beside it", do not stand as written.** I get your four figures again (+0.206, +0.197,
+0.084, +0.222: `att133b.out`, part 1). But "hardly with its square's" goes when like is set beside like:

- **Churches that lie within 20 degrees of east:** on the square's roads the old give +0.081 and the later
  +0.081; on the field's, +0.109 and +0.102 (`att133b.out`, part 2). No difference at all. The gap is made
  by the churches 20 to 45 degrees off east, of which the later have more that lie anyhow.
- **Away from the diagonal** (the square's cross and the field's within 30 degrees of the compass), by your
  own measure: old +0.276 on the square and +0.291 on the field; later +0.203 and +0.314 (part 1). Three
  quarters is not "hardly".
- **Both in one fit, away from the diagonal:** old, +0.158 for the square less the church's own field and
  +0.246 for the field; later, +0.112 (+0.052 to +0.203) and +0.242 (`att133.out`, part D). Alike.
- **The dates sort churches by country.** Of the later churches 0.23 are Dutch, 0.22 German, 0.15 Polish,
  0.11 Norwegian, 0.05 French; of the old, 0.52 French. In the Netherlands churches of any date give no
  slope on their square's roads (-0.024 for all 2,523), and in Norway +0.099 (`att133b.out`, part 3).

What is left of it: in the 79 squares that hold ten of each, the later give +0.249 on their field's roads
(+0.176 to +0.290) and the old +0.127 (+0.081 to +0.182); on the square's, +0.068 and +0.149 with ranges
that overlap (part 4). Put for the draft's fourth paragraph:

> "Looking afterwards, old and later churches go with the roads of their own few kilometres about alike
> (0.20 and 0.22). With the roads of the whole square the later ones give less (0.08 against 0.21). I
> cannot make a finding of that: among churches that lie within 20 degrees of east the two give the same
> (0.08 and 0.08); away from squares whose roads run diagonally it is 0.20 against 0.28; and a quarter of
> the later churches are Dutch, where churches of any date show nothing with their square's roads. (The
> checker's looks.)"

and drop the sentence that follows. For sentence 9 put the same after "+0.083".

### Moderate

**M1. The draft's sentence on the makeup has the wrong churches, and says too little.** "A third of them
do not lie toward the east at all, and those water the figure down": those are outside the count. What
waters it down is their like inside it. And it is not "part": within 20 degrees of east nothing is left
(S1). Put: "Most or all of that is how the later churches are made up: more of them lie anyhow, and inside
the count such churches water the figure down. Among churches that lie within 20 degrees of east, old and
later give the same."

**M2. "As much as churches at large" is France's doing in size.** France's old churches are 3,482, and
3,403 of them have the year written as a century ("C12"), which the reader takes at its middle. They give
+0.243. Outside France the old give +0.127, where all churches give +0.197. Without France's century-dated
ones the old give +0.138 (+0.043 to +0.257) and still win all 144 shifts: the line's substance does not
hang on them, its size does. It is the country, not the way of writing: outside France the century-dated
give +0.136 and the plain years +0.097 (`att133.out`, part A). Put in the draft after "(0.25)": "Outside
France it is 0.13, where churches at large give 0.20." And in the cautions: "nearly all the French ones
are dated only by their century".

**M3. The cautions want the countries of the later churches** (S1, fourth point): "The churches dated
since 1800 are mostly Dutch, German, Polish and Norwegian; the old ones half French. Old against later
is also one country against another."

**M4. Two figures for one thing.** The draft gives the later churches' slope on their square's roads as
0.11 in its second paragraph and 0.08 in its fourth. Both are right, of different churches (within 45
degrees of east; of every direction, folded). Say so, or use one.

### Minor

1. **Sentence 7 stands, and here is where.** The old ones' slope on their square's roads is +0.215 in open
   country (fields with 1 to 3 usable outlines; 143 of 144 shifts), +0.185 in towns, and +0.224 in the third
   of fields with least road. It fails only where the church's own field has no clear cross: +0.035 (105
   of 144; 1,185 churches); with a strong cross, +0.308 (`att133.out`, part B).
2. **The field and the square are not one thing counted twice.** With the church's own field taken out of
   the square's roads the old give +0.217 against +0.222. In one fit both carry them: +0.167 and +0.155
   (`att133.out`, part D).
3. **"(0.15 to 0.29)":** the output has +0.145. Put "0.14 to 0.29", or three places.
4. **Sentence 10:** O3 at 0.50 was neither right nor wrong by the odds, though its sign went the other
   way. O2 (0.45, held) is the miss by odds.
5. **The draft's heading** names the page "Where the churches are turned, the roads are too"; the draft I
   read last was titled "Where the churches turn, the roads turn too". Use the live one.
6. **Sentences 1 to 6 and 8:** every figure agrees with `score_old.out`. "Held only by its point" is fair
   for D1: +0.222 against +0.197, the ranges overlapping.

## 3. The rest of the draft section

- First paragraph, the second to "(0.25)", the third (rule 1 word for word) and the cautions: borne out,
  with the mends above.
- "The checker scored the four statements with a program of its own": true; the same four verdicts.

## 4. What I did not check

- How often a church dated old stands on later walls. Nothing here can.
- Inside single countries the ranges are too wide to say much (Germany: old +0.217, later +0.144).
- The live page itself; only the draft section.

## Files

In `s133/`: `own133.py`, `own133.out` (my scoring); `att133.py`, `att133.out` and `att133b.py`,
`att133b.out` (the attack); `start133.sha`, `end133.sha` (your folder at my start and finish; `data/`,
`dem/`, `out/ground/`, `out/west/` and `roads/work/` apart). Copies with this report in `s133/rep/`.
`att133b.err` holds two warnings of a division by nought, from draws in the thinnest countries; they
touch only the wild ends of the Dutch ranges, which I do not quote.

FINISH 01:21 UTC, 6 December 2026 (from `date -u`).
