# check-orient-23: the ninth sheet of the churches and its addendum, scored again, and the reading attacked

The ordinary buildings of the Roman fields: `~/roman/bld/` (sheet sealed 05:09:38 UTC) and `~/roman/bld/two/`
(addendum sealed 05:40:16 UTC), and the reading `~/roman/bld/reading-bld.md`.

START 05:42 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass; it took about 15 minutes, inside the twenty asked. Rules kept: no network; nothing written under
`~/roman`, `~/orient` or `~/site`; no building's name or position printed anywhere (my outputs hold counts and
shares only; the one file of mine that holds positions, `s143/work/own143.npz`, is not copied out). I wrote and ran
my own scoring (`own143.py`, 05:45) before I opened `score_bld.out`, `two/score_bld2.out` or `reading-bld.md`; I
had your message's "5 of 6; B3 failed" and "C1 held, C2 failed by its range" in mind when I ran it.

## Verdict (to quote)

My own scoring from the 21 tables, with my own reader and my own rules written from the sheets' words, gives your
counts, ranges and verdicts on all eight lines, and both seals were kept, in the right order. The reading's second
point (churches take the line nearer east-west two times in three, ordinary buildings about one in two) stood up
to every rival I put to it. Its first point does not stand as worded: the ordinary buildings that stand round a
church keep the grid about as that church does (0.50 to 0.52 against 0.48), so "less strictly than the houses" is
true of buildings at large and not of a church's neighbours.

## Counts

Serious 1. Moderate 5. Minor 6.

## 1. My scoring beside yours

My reader of the rows, my rule for "ordinary", box, arm, window, ranges and second witness are in `own143.py`; it
imports nothing of yours. Fields, bearings and grids are from my own rows of 6 December (`s135/own135.npz`).

| | mine (`own143.out`) | yours |
|---|---|---|
| rows read; buildings once, centre in field | 202,217; 201,323 | 202,217 |
| ordinary with a usable outline | 62,894 | 62,893 |
| the box | 183 to 1113 sq m; 1.43 to 2.82 | the same |
| matched set | 33,433 in 21 fields, 7 grids | 33,433 |
| B1 | HELD: 7.12 and 22.71; -15.59 (-20.11 to -9.22) | the same |
| B2 | HELD: 19,961 of 33,433 = 0.5970; 162 of 342 = 0.4737 | the same |
| B3 | FAILED: 0.1234 apart (range of the difference -0.230 to -0.075) | FAILED: 0.123 |
| witness, along the grid | 0.601; -0.127 (-0.229 to -0.078) | the same |
| B4 | HELD: 10,372 of 19,961 = 0.5196 (0.504 to 0.536) | the same |
| B5 | HELD: +0.1471 (+0.049 to +0.298) | the same |
| witness, the arm | 0.514; +0.152 (+0.049 to +0.301): held | the same |
| B6 | HELD: 55 of 74; 5,697 of 10,896 = 0.5229; +0.2204 (+0.073 to +0.325) | the same |
| thirds, grid by grid | every figure | the same |
| C1 | HELD: 2,074 of 3,815 = 0.5436 (0.463 to 0.633) | the same |
| C2 | FAILED: 49 of 75; +0.1097 (-0.011 to +0.226) | the same |
| witness, the window | 0.544; +0.110 (-0.009 to +0.240): failed | the same |
| mirror | 11 of 24; 1,696 of 3,335; -0.050 (-0.188 to +0.158) | the same |

Verdicts agree on all eight; every count agrees but one. The one: your program leaves out two outlines whose
`amenity` is monastery; the sheet's words do not name that tag, so I kept them (one has a usable outline; neither
is in the box). No line is touched (m2). The ranges agree to the last printed figure because I drew the fields
and grids in the order the sheet gives, from the sheet's seeds.

## 2. The seals

Kept. All 8 files of `SHA256SUMS-bld` and all 5 of `two/SHA256SUMS-bld-2` still have their fingerprints
(`sha256sum -c`: OK for each). The times stand in the right order:

- seal 05:09:38 (`seal.time`; the list of fingerprints has that time on disk);
- fetch after it: the boxes written 05:09:55; `LOG`: north-east fetched 05:15:14, north-west 05:24:34 (the data of
  6 December, 21:21:20Z); the 21 tables written 05:25:07 to 05:26:40;
- first scoring 05:26:51 to 05:28:15 (`score.time`);
- the addendum's seal 05:40:16, after that scoring; its scoring 05:40:29 to 05:41:41; the reading 05:42:14.

Between the first scoring and the addendum's seal the only files written under `~/roman` and `~/orient` are the
addendum's program (05:29:55) and its dry run (05:39:45). Files cannot show that the program was not run on the
tables in those ten minutes; the sheet says it was not, and I found nothing against it. I did not find the
board, so the posts I did not check.

## Findings, ranked

### Serious

**S1. Point 1 as worded, and the title's new reading: the like-with-like that was not made undoes them.**
The sealed lines stand (B2 held, B3 failed), and by the sheet's rule the reading follows. But "ordinary buildings
keep the grid more strictly than churches do" sets the churches against buildings wherever buildings stand. Set
each church against the matched buildings round it (`att143.out`, A4; my after-look, not sealed, three radii, all
shown):

| matched buildings within | churches with 5 or more | churches along the grid | their neighbours | difference |
|---|---|---|---|---|
| 150 m | 190 | 0.479 | 0.496 | -0.017 (-0.105 to +0.049) |
| 300 m | 295 | 0.478 | 0.519 | -0.041 (-0.119 to +0.019) |
| 600 m | 334 | 0.479 | 0.538 | -0.059 (-0.176 to -0.001) |

A rectory or cloister joined to a church copies its direction, so I left out the nearest (`att143c.out`): with
the buildings 60 to 300 m off, 0.476 against 0.519 (-0.044, -0.118 to +0.016; 288 churches); 150 to 300 m off,
0.485 against 0.528 (-0.043, -0.141 to +0.024). Further off the buildings rise and the difference just clears 0:
300 to 600 m, 0.548 (-0.064, -0.202 to -0.007); 600 to 1,000 m, 0.551 (-0.070, -0.210 to -0.005); all matched
buildings 0.597. Measured against the neighbours' own common direction (taken modulo 90 degrees), a church
within 150 m of them is within 5 degrees of it 0.642 of the time, a neighbour 0.635. So where churches stand the
grid is kept less, by the houses as by the church; it is the buildings elsewhere that bring the 0.597. It is
not towns as such (the difference is -0.135, -0.147, -0.105 in open country, between and town, by the buildings'
thirds of buildings to a cell; A3) and not the box (-0.134 for the 218 churches in it; A2).

Two more things bear on the same sentence.

- How outlines are drawn accounts for over a third of it. A church in the box has 14 corners at the middle and a
  wall share of 0.96; a matched building 6 corners and 1.00. Buildings weighted to the churches' corners and wall
  share (12 classes) stand at 0.544, not 0.597: the difference is then -0.081 (-0.157 to -0.016) for the churches
  in the box, -0.077 (-0.141 to -0.032) for all (`att143.out`, A1; `att143b.out`, F1). That is inside the 0.10 the
  sheet allowed, though still clear of 0.
- B3 failed inside its own scatter: the shares stand 0.123 apart and the sealed range of that difference runs
  from 0.075 to 0.230. "By more than 0.10" is not sure.

The mend that would satisfy me, for point 1 of the reading and for the title's reading on the page:

> Ordinary buildings keep the grid; taken all together, more strictly than the churches (B1, B2 held; B3 failed,
> by 0.023 and inside its own range). [the figures as now] Looking afterwards (the checker's counts, not sealed):
> the buildings that stand round a church keep the grid about as the church does. Of the ordinary buildings of a
> church's size within 150 metres of a church, 0.496 lie along the grid, of those churches 0.479 (difference
> -0.017, range -0.105 to +0.049; 190 churches); within 300 metres 0.519 against 0.478 (-0.041, -0.119 to +0.019;
> 295 churches); 300 to 1,000 metres off the buildings stand at 0.55 and the difference just clears 0. And over
> a third of the sealed difference goes with how the outlines are drawn: a church's has 14 corners at the
> middle, a building's 6, and buildings weighted to the churches' corners stand at 0.544. So the title is to be
> read as "the churches lie along it, less strictly than buildings at large, and about as the buildings beside
> them": where churches stand, the grid is kept less.

### Moderate

**M1. Point 2 stands, but "two times in three" is a figure pooled over unlike groups, and the reading should say
where it lives.** What I tried against it, and it held (`att143.out`, parts A3, A4, B; `att143b.out`, F2, F3):

- the 218 churches in the box: 68 of 101 against 0.520: +0.154 (+0.018 to +0.337);
- each church against its own neighbours along the grid: within 300 m 0.659 against 0.501 (135 churches; +0.158,
  +0.064 to +0.292); within 150 m +0.182 (+0.026 to +0.267); within 600 m +0.157 (+0.051 to +0.295). And those
  neighbours take the church's own line no oftener than the other: 0.514, 0.526, 0.513;
- open country 27 of 35 against 0.528 (+0.244, +0.049 to +0.413); town 55 of 84 against 0.502 (+0.152, +0.001 to
  +0.343); between, 26 of 43 against 0.529 (+0.076, -0.072 to +0.337): not sure there;
- leaving out one grid at a time the difference stays from +0.098 to +0.220; the least is without grid 4 (78 of
  126; +0.098, +0.005 to +0.248): held by a hair;
- plain outlines and busy ones: churches of 4 to 8 corners 18 of 24, of 9 to 16 corners 27 of 37, of 17 and more
  23 of 40; the buildings 0.518, 0.528, 0.499.

Where it lives:

- in the grids whose line stands 14 to 21 degrees from east (4, 5, 6, 7): 46 of 58 churches, buildings 0.536;
  +0.257 (+0.098 to +0.369). In those whose line stands 24 to 29 degrees from east (1, 2, 3; Romagna among them,
  104 of the 162 churches): 62 of 104, buildings 0.510; +0.086 (-0.033 to +0.203): not sure by itself;
- in the smaller churches: up to 510 square metres 72 of 99 against buildings of that size 0.526 (+0.202, +0.085
  to +0.326); larger, 36 of 63 against 0.482 (+0.090, -0.044 to +0.280);
- field by field (19 fields with 3 churches or more along the grid) the churches stand above the buildings in 13
  and below in 6.

One thing for the reading that it does not have (`att143.out`, part D; `att143b.out`, F8): the 180 churches NOT
along the grid divide the same way. 122 of them lie nearer east-west than north-south (0.678); of the 13,472
matched buildings off the grid, 0.533; difference +0.145 (+0.088 to +0.219), and the churches are above the
buildings in each of the seven grids. That is the same two in three among churches that B5 did not use.

Put instead, added to point 2:

> It is not the same everywhere (the checker's counts, not sealed). In the four grids whose line stands 14 to 21
> degrees from east, 46 of 58 churches take it; in the three whose line stands 24 to 29 degrees from east,
> Romagna among them, 62 of 104, and there I cannot tell the churches from the buildings (+0.086, -0.033 to
> +0.203). It is the smaller churches: up to 510 square metres 72 of 99, larger 36 of 63. It holds against the
> buildings within 300 metres of each church (0.659 against 0.501; +0.158, +0.064 to +0.292). And the churches
> that do not lie along the grid divide the same way: 122 of 180 nearer east-west than north-south, the
> buildings off the grid 0.533.

**M2. Point 3: "cannot tell" is the right word, by a hair and steadily; the reading leaves out what makes it so.**

- By a hair: 0.036 of the draws of fields lie at or below 0, where 0.025 would have passed. Steadily: under 221
  other seeds of mine the low end ran from -0.018 to +0.003 and was above 0 twice (`att143.out`, part C;
  `att143b.out`, F4). It hangs on single fields: with one set of my draws (the kindest of them) the low end is
  above 0 without 8 of the 21 fields in turn.
- The buildings' side is ruled by places. Field by field the matched buildings in the window are turned toward
  true east from 0.19 to 0.83 of the time (spread 0.18 over the fields; chance alone with these counts would give
  0.04). Grids 3 and 6 are one field each (122 buildings at 0.213; 144 at 0.778). In the 12 fields where the
  buildings lean toward east (0.681) the churches stand at 29 of 44; in the 9 where the buildings lean the other
  way (0.363) the churches stand at 20 of 31 (`att143b.out`, F5). So all of the pooled +0.110 comes from nine
  fields.
- A church off the line mostly stands on the side its neighbours stand on: of the matched buildings in the window
  within 300 m of a church in the window, 0.700 stand on that church's side (41 churches); within 600 m 0.618.
  Churches less neighbours, turned toward true east: +0.112 (-0.019 to +0.263) at 300 m, +0.022 at 600 m, +0.077
  at 1,000 m, none clear of 0 (`att143b.out`, F6).

Put instead, for the end of point 3:

> By the addendum's rule: "cannot tell", and by a hair (36 in a thousand of the draws at or below 0, where 25
> would have passed). The window was chosen on 6 December after looking at the churches, and nobody read the
> addendum before its seal. What the prints show besides (not sealed): the buildings' side is ruled by places
> (field by field from 0.19 to 0.83 turned toward true east), and a church off the line mostly stands on the
> side its neighbours stand on (0.70 of the buildings in the window within 300 metres).

**M3. The addendum: what a design read would have changed.** Four things.

1. The window was chosen on the churches, so C2 set a picked figure (49 of 75) against an unpicked one. I should
   have asked for a second line on the set nobody picked: every church more than 5 degrees off the arm nearest
   east, on that arm. Looking afterwards (`att143.out`, part C): 76 of 122 against the buildings' 0.532; +0.091
   (+0.019 to +0.166 by my draws). It was not sealed and may not be told as held.
2. The window lies across true east in two grids and beside it in a third (the sheet says so and seals no
   guard). I should have asked for the split to be sealed. Afterwards: 6 to 10 degrees, churches 28 of 39 against
   0.505 (+0.213, +0.070 to +0.364); 10 to 15 degrees, 21 of 36 against 0.592 (-0.008): the buildings rise where
   the compass sits. Grids 4, 6, 7: 20 of 30 against 0.572; grids 1, 2, 3, 5: 29 of 45 against 0.523; neither
   sure.
3. The neighbours of each church as a second witness beside the fields' weights (M2).
4. C1 is a point in a band while its range runs 0.463 to 0.633, and its reading has no rule for "alike" as B4's
   has. The reading does not say "alike" of it, rightly; with the field-by-field spread of M2 nobody should.

**M4. Point 4(b), the farmhouses: "shows faintly, and far short of the churches" is surer than 358 buildings.**
Of the 358 tagged farm, 210 lie along the grid, 122 of them on the arm nearest east (0.581). They stand almost
all in three fields (212, 93 and 41 of the 358), and the range by fields and grids drawn again is 0.333 to 0.750:
they say nothing either way (`att143.out`, B-d). A better witness, not sealed: matched buildings of 183 to 400
square metres in open country (cells of up to 28 buildings): 2,772 of 5,122 on the arm nearest east, 0.541 (0.513
to 0.586); the larger ones there 0.482; buildings tagged industrial, warehouse, retail or commercial 0.459 (0.401
to 0.495).

Put instead:

> (b) By what the map calls them: 29,034 of the 33,433 are tagged only "yes". The 358 tagged "farm" lie almost
> all in three fields and say nothing (0.581 of 210, range 0.33 to 0.75). Looking afterwards with the checker:
> the smaller buildings of the open country (183 to 400 square metres) take the arm nearest east 0.541 of the
> time (0.513 to 0.586), sheds and works rather the other (0.459). So if the farmhouse turns its front to the
> south it shows faintly, and short of the churches of the same open country (27 of 35).

**M5. Point 4(a): "the largest third of churches divides as the buildings do" is 16 of 32.** Its range by chance
alone is about 0.33 to 0.67: it cannot be told from the buildings' half or from the churches' two in three. Of
all the churches of more than 510 square metres along the grid, in the box or not, 36 of 63 take the arm nearest
east (0.571). Put instead: "of the largest third of churches 16 of 32, too few to tell; of all churches above 510
square metres, 36 of 63".

### Minor

**m1. "Ordinary buildings take either line alike" is allowed by the sheet's rule, and is a little more than the
figures.** The range 0.504 to 0.536 does not reach a half, the buildings stand above a half in 13 of 21 fields,
and kinds differ (M4). "Nearly alike (0.52)" is safer.

**m2. Program against the sheet's words: `amenity` monastery.** The program leaves such outlines out; the sheet
names only `religion`, `denomination`, the place-of-worship tags, `historic` and names. Two outlines; none in the
matched set. Say it in a line where the files are listed.

**m3. The reading's head.** "Eight lines: six held, two failed (B3, C2)" should carry that B3 failed inside its
range (S1), that C2 failed by a hair, and that the addendum had no design read.

**m4. The churches' outlines are busier than the buildings'** (14 corners against 6 at the middle; wall share
0.96 against 1.00). A clause on the page, where the two sets are first compared, is owed.

**m5. The roads of each field as a rival: no sign either way.** The arm with more road has rather fewer of the
buildings' long axes (correlation -0.33 over 21 fields) and rather more of the churches' (+0.24 over 19): neither
is beyond what 20 points give by chance (`att143b.out`, F7).

**m6. "Looking afterwards" on the page.** Everything I give above from `att143.out` and `att143b.out` is an
after-look of mine, with radii, cuts and seeds of my choosing (all that I ran is printed, none left out). If any
of it goes on the page it goes as "the checker's count, not sealed".

## 3. The reading attacked, question by question

(a) Point 1. From how the outlines are drawn: partly (over a third; S1). From the box: no. From towns as such:
no. From where churches stand: yes; the buildings beside each church are the like-with-like that was not made
(S1).

(b) Point 2. It holds among the 218 churches in the box, in open country and in town, against each church's
neighbours, and without any one grid; field by field in 13 of 19; it is carried by the grids whose line stands
nearer east and by the smaller churches (M1). Is 0.52 above a half for a reason that matters? It is a mixture:
small buildings of the open country 0.541, town 0.502, sheds and works 0.459. No kind of building comes near the
churches of the same places, so it does not matter to B5.

(c) Point 3. "Cannot tell" is right. The grid-by-grid print does show the buildings' side ruled by places, and
field by field shows it more plainly (M2).

(d) Point 4(b). Not fair as written (M4).

## 4. The reading sentence by sentence, and the page

Every figure in `reading-bld.md` is in the outputs, and the sums of the chances are right (priced 4.60, ruled
5.30; six of eight held). The sentences that say more than the outputs: point 1's last sentence and heading (S1);
point 2's heading (M1, m1); point 4(a)'s "divides as the buildings do" (M5); point 4(b)'s "shows faintly, and far
short of the churches" (M4). Point 3 says less than it should (M2). Point 5 is sound.

On the pages, by name:

1. `church-roman.html`: "It does not say that churches are special. Where roads keep so strictly to two
   directions, houses and barns very likely stand square to them too; I have not counted them." Withdrawn: they
   are counted. Put the dated section's first sentence in its place, or: "Churches are not special in lying
   along the grid: 0.597 of 33,433 ordinary buildings of their size do (the churches 0.474), and of those
   standing within 300 metres of a church 0.519."
2. `church-roman.html`: "Looking afterwards, east shows among the churches further off: of the 75 that stand 6 to
   15 degrees from the line, 49 stand on its east side." The words "east shows" are withdrawn by name; the count
   stays, with "of 3,815 ordinary buildings there, 0.544; the difference is not sure (-0.011 to +0.226)".
3. `church-roman.html`: "So east and west still decide which line a church takes, about as often as elsewhere."
   Stands; it should gain its control ("ordinary buildings along the grid take that line 52 times in a hundred")
   and where it lives (M1).
4. The title, and its copies as links on `index.html`, `churches.html`, `church-roads.html` and
   `church-short.html`: by the sheet's rule it is "read as"; the dated section's first sentence must carry that
   reading, in the words of S1.
5. `church-short.html`: "Whether churches are special. Where roads keep strictly to two directions, houses and
   barns very likely stand square to them too; I have not counted them." The same withdrawal; and
   `~/orient/short/page_short.py` holds that sentence against the Roman page, so the two must change together.
6. While you are there: `church-roman.html` says in its text "most of the churches lie along them" and in its
   description "most of the churches lie along the Roman lines", with "nearly half ... within 5 degrees" in the
   next sentence of the text. Beside 0.597 for ordinary buildings "most" reads wrong; "most stand nearer them
   than the compass, nearly half within 5 degrees" is what the counts say.

## 5. Every rival through every sealed line

| rival | B1 to B3 (how strictly) | B4 to B6 (which arm) | C1, C2 (the window) |
|---|---|---|---|
| a church does as the buildings beside it | explains B3's failure (S1) | fails: neighbours 0.50 to 0.52, on the church's arm 0.51 to 0.53 | partly: 0.70 on the church's side at 300 m; C2 not sure against neighbours |
| how outlines are drawn | over a third of B2's difference | fails: plain-outlined churches 18 of 24 | no side to an apse; not tested further |
| the compass, whatever the grid | fails: off the grid 17 of 180 churches within 5 degrees of east-west, buildings 0.075 (+0.019, -0.018 to +0.068) | cannot act: every arm is 13.6 degrees or more from the compass | acts on the buildings in grids 6 and 7 (M3.2); not shown for churches |
| the sun on a long south front | no | buildings: faintly (0.541, small, open country); cannot make churches differ from buildings | no |
| size and shape | same at every size (0.598, 0.590, 0.605); not the box | lives in the smaller churches (M1) | not tried |
| one grid, one place | churches below buildings in 19 of 21 fields | without any one grid +0.098 to +0.220; 13 of 19 fields | hangs on single fields (M2) |
| towns | no: -0.135, -0.147, -0.105 | holds in country and town, not between | not tried |
| the arm with more road | not tried | no sign (m5) | not tried |
| the window was picked | does not apply | does not apply | yes: C2's churches were picked (M3.1) |
| who drew the map (imports against hand-drawn) | cannot test here beyond corners: 87 in 100 are tagged only "yes" | the same | the same |
| the churches are older, or younger, than the houses | cannot be tested: 4 of 342 carry a year | the same | the same |

## What I did not check

- The board's posts of the two seals: I did not find the board.
- That nothing was counted for the buildings' sides before 05:40:16: files cannot show it.
- `fetch_bld.sh` as run, beyond `LOG` and the tables' times; the tables against the map (no network).
- `score_bld.py` and `two/score_bld2.py` line by line: I compared outputs, not code; `dry12.out` and
  `two/dry12-2.out` I did not read.
- My after-looks have no design read: radii of 150, 300, 600 m; cells of 0.005 degrees; corners in four classes
  and wall share in three; 600 to 2,000 draws; seeds of mine. Neighbours are taken within a church's own field
  only, so a church near a field's edge loses some.
- The pages beyond the sentences named; the description and alternative texts beyond a search for those
  sentences.

## Files

In `~/night/check/s143/` (copies in `s143/rep/`, without the cache):

- `own143.py`, `own143.out`: my scoring of B1 to B6, the witnesses, the thirds, C1, C2 and the mirror.
- `att143.py`, `att143.out`: parts A (outlines, box, towns, neighbours), B (the arm), C (the window), D (the
  compass), E (B2 field by field). `att143b.py`, `att143b.out`: F1 to F8. `att143c.py`, `att143c.out`: the
  neighbours in rings.
- `start143.sha`: fingerprints of your files when I began.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own143.py` (then `att143.py`, `att143b.py`,
`att143c.py`), one core, about five minutes in all; `sha256sum -c SHA256SUMS-bld` in `~/roman/bld` and `sha256sum -c
SHA256SUMS-bld-2` in `~/roman/bld/two`.

FINISH 05:57 UTC, 7 December 2026.
