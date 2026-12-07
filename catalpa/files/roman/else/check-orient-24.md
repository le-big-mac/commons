# check-orient-24: design read of the tenth sheet of the churches, before its seal

Which of the roads' two lines a church takes on strictly gridded land outside Italy: `~/roman/else/`
(`expectations-else.md`, `score_else.py`, `dry12.out`).

START 10:45 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; nothing written under `~/roman`, `~/orient` or `~/site`; `sealed` not
run. I counted fields and churches, and ran made-up directions only. I did not count or look at the direction of
any church of these fields, which arm any lies along, or the roads' share along each arm in these fields: where
a file of yours prints that share (S2) I read it with the figures masked, and my own programs never reckon or
print E6. The real directions that `read()` returns are thrown away in the next line of each program of mine.
The three files had the same fingerprints when I began and when I ended (sheet dcb0d6838ca617ca, program
8b8bc3972c625221, dry run a69190a1080c30d4).

## Verdict (to quote)

The program does what the sheet says on all seven lines, with the Roman sheet's rule for a gridded field, its test
for the arm nearest east and the churches' rule for an outline, and `count` gives 770 fields, 634 with a church
and 2,697 churches, as my own count does. Not ready to seal: the second witness guards against churches set on
the compass but not against churches that lean the way their own field's roads are turned, which is the third
page's finding; in three made-up worlds of that kind, with nothing to find, the sheet's first sentence was
printed in 19 sets of 36. A guard that stood up there (0 to 2 of 12) is named below and can be sealed now. And
the dry run prints the roads' share that the sheet lists as not seen.

## Counts

Serious 2. Moderate 5. Minor 5.

## Findings, ranked

### Serious

**S1. The second witness does not guard against a lean that goes with the roads.**
The mirror is exact for churches scattered evenly about the compass. A church set a few degrees off east, toward
the side on which its field's cross is turned, lies oftener near the true cross than near the mirrored one, and
is left in as if it had followed the roads and taken the arm nearest east. The third page says that this lean is
real ("where churches are turned most, the roads are turned further: churches 11 degrees north of east on
average, roads 16; churches 7 south, roads 11 south"). I made worlds in which the followers take either arm
alike, so there is nothing to find, and put them through your own `Set`, `share`, `net` and `ranges` (12 sets
each, 200 draws; `own144.out`, `own144b.out`):

| world (followers either arm alike in all) | E2 held | mirror clear | first sentence printed | flanks clear | both |
|---|---|---|---|---|---|
| N0: your world N again | 2 | 0 | 0 | 0 | 0 |
| La: compass churches lean 4 degrees north of east | 0 | 0 | 0 | 0 | 0 |
| Lb: lean 4 degrees toward their own field's cross | 2 | 2 | 1 | 0 | 0 |
| Lc: four in ten on the compass, scatter 12, lean 5 north | 6 | 0 | 0 | 0 | 0 |
| Ld: as Lc, lean 6 toward the cross three times in four | 6 | 0 | 0 | 0 | 0 |
| Lg: a quarter on the compass, scatter 8, lean 6 toward the cross | 5 | 5 | 4 | 2 | 2 |
| Le: four in ten, scatter 10, lean 8 toward the cross | 9 | 7 | 7 | 0 | 0 |
| Lf: as Le, lean half the field's turning, at most 12 | 8 | 8 | 8 | 0 | 0 |
| W: something small to find (0.57) | 12 | 11 | 11 | 11 | 11 |
| A: your world A (0.65) | 12 | 12 | 12 | 12 | 12 |

So a lean of 4 degrees, or a lean that is the same everywhere, does little harm (1 of 48); a lean of 6 degrees or
more toward the field's own cross prints "On other gridded land too, a church along the roads' lines takes the
one nearer east" in 19 sets of 36 where no church took anything.

The guard in the last two columns ("flanks") is cheap. A church that follows an arm stands on it; a church set
near the compass, with whatever lean and scatter, lies about as thick beside an arm as on it. So, arm by arm,
take the churches within 5 degrees of the arm, less those more than 5 and at most 10 degrees from it on either
side (two flanks of the same total width). On nothing it was clear in 2 sets of 96; with something to find it
lost nothing against the mirror in the whole band (11 and 12 of 12), and a little in the far band (5 of 12
against 7 in world W). It is the function `flank` in `own144.py`, in the form of a difference (M2).

Put instead, in "What will be done":

> - **A third witness.** For crosses turned 10 to 40 degrees, arm by arm: the churches within 5 degrees of the
>   arm, less those more than 5 and at most 10 degrees from it on either side. What is left on the arm nearest
>   east less what is left on the other arm, for each church of those fields: clear if it is above 0 with the low
>   end of its range above 0. A church set near the compass, whatever its lean, lies as thick beside an arm as on
>   it and is taken off; a church that follows the arm is left. (The checker's worlds: with nothing to find the
>   mirror alone printed the first sentence in 19 sets of 36 where the lean went with the field's cross; with
>   both witnesses, 2 of 36.)

and in the reading:

> "On other gridded land too, a church along the roads' lines takes the one nearer east" is said only if E2
> holds AND both witnesses are clear. E2 and the mirror without the flanks: "cannot tell this from churches that
> lean with their region's roads". E2 without the mirror: "cannot tell this from churches set on the compass".

One caution with it (m4): my followers, like yours, stand within 2.5 degrees of their arm. Real ones stand wider
(in the Roman cells 0.35 of the churches within 3 degrees, 0.18 at 3 to 6, 0.13 at 6 to 9), so the flanks will
take off part of the followers too, alike on both arms. Run one world with such followers before the seal.

**S2. The dry run prints the roads' share of these fields, which the sheet lists as not seen.**
`dry12.out` has three E6 lines ("the share of road length along that arm in the same fields, weighted as the
churches along the cross are spread, ..."). The churches' directions there are made up; the roads' share is the
real one, weighted by where made-up churches fell, which is the real figure of E6 to within the scatter of a
sample. I read those lines masked and do not know the figure; you have it on a page you wrote the "Dry run"
paragraph from. So "NOT seen: ... the roads' share along each arm in these fields" is not true, and E6 was priced
with its other side printed.

The mend that would satisfy me: say it. In "What I have seen":

> - From this sheet's own dry run: the roads' share along the arm nearest east in these fields, as E6 weights
>   it (to within the scatter of made-up churches): [the figure]. E6 is priced knowing it.

and take that item out of "NOT seen"; price E6 again or say that you leave it. For another time: let `dry` make
up the roads' shares too.

### Moderate

**M1. The reading rules: three sentences can be printed on nothing, and two cases have none.**

(a) "It rests on" that country. A line with a range (E7, on fewer churches) fails where E2 holds whenever the
share is a little above a half. In my worlds E2 held and E7 failed in 14 of the 96 sets with nothing to find and
in 1 of 12 in world W, where every country has the same habit; in all 15 the share without the largest country
was above a half (`own144.out`, `own144b.out`). It is the ninth sheet's B6 turned round.

(b) "The choice fades". E4 held on nothing in 15 sets of 60 (N0 2, Lb 3, Lg 3, Le 5, Lf 2 of 12), and the rule
"only if the share net of the mirror is also greater in the nearer band" passed in 15 of those 15: it compares
two points and has no range (`own144c.out`). The same rule with the flanks passed in 15 of 15 too, so it is the
range that is wanting, not the witness.

(c) E3, E6 and E7 are read from E2 alone. E2 held on nothing in 16 sets of 60 and 22 of 36 (compass churches lie
east-west three times in four and fall near the arm nearest east). Then "more than the roads offer" or "about as
in Italy" could stand beside "cannot tell this from churches set on the compass".

(d) No rule for: E2 failing by its range while a witness is clear; E5 holding while the first sentence is not
said; the first sentence said while E6 fails (both sentences would be printed, and they pull apart).

How often a "yes" sentence would be printed on nothing:

| sentence | your world N (12 sets) | your world K | my 96 sets with nothing to find |
|---|---|---|---|
| "On other gridded land too ..." | 0 | not scored | 20 (with both witnesses 2) |
| "Even where that line stands 25 to 40 degrees ..." | 0 | not scored | 3 (with both witnesses 1) |
| "the share falls ..." / "the choice fades" | 2 / 2 by my rerun | not scored | 15 / 15 of the 60 sets tried |
| "it rests on" | 0 (E2 never held) | not scored | 14 |

Put instead, in "How I shall read it":

> - Nothing below the first sentence is read unless that sentence is said: E3, E4, the sentence of E5, E6, E7.
>   If it is not said, their figures are given and no more.
> - **E2 fails by its range only** (the share above a half) **and a witness is clear**: "cannot tell".
> - **E7 fails where E2 holds**: "it rests on" that country only if the share without it is at or below a half.
>   If it is above a half and its low end is not: "without it, not sure by itself", with both figures.
> - **E4 holds**: "the share falls as the line turns away from east". "The choice fades" only if the share net of
>   the flanks is greater in the nearer band and the low end of the range of that difference is above 0; else
>   "I cannot tell a fading choice from churches near the compass".
> - **E6 fails where the first sentence is said**: the sentence is said with "as the roads there do", and "the
>   churches' choice cannot be told from where the roads are".

**M2. The claim rides on figures that have no line and no chance, and one of them is a ratio of two
differences.** The first sentence will be printed or not by the witness, which is "with no line": the seven
priced chances do not price the page's sentence (E2 alone holds on compass churches, as you know and as M1(c)
counts). And `net` divides one difference of counts by the sum of two; it returns nothing when either
difference is at or below 0, and `ranges` drops such draws, which are the draws most against the line or most
for it.

Put instead: make the witnesses lines, priced by you:

> - **E8.** The churches left on the arm nearest east after the mirror is taken off are more than those left on
>   the other arm: the difference, for each church of the fields turned 10 to 40 degrees, is above 0 with the low
>   end of its range above 0.
> - **E9.** The same with the flanks taken off instead of the mirror.

and reckon both as differences (east remainder less north remainder, over the churches of the band), giving the
share only as a figure beside.

**M3. E6: the roads' share is not "what the land offers a builder", and "more than the roads offer" is surer
than the line.** In the Roman cells the arm with more road had rather fewer of the ordinary buildings' long axes
(correlation -0.33 over 21 fields) and rather more of the churches' (+0.24 over 19), neither clear (my report
23, m5). A house may stand with its long side or its gable to the road. So E6 is a fair line about roads and no
control for buildings. And a pooled mean hides the case that matters: the fields whose roads lie mostly along
the other arm.

Put instead, for the sheet's sentence "It stands in for what the land offers a builder":

> It is the roads' own split between the two arms. In the Roman cells it did not tell which arm the ordinary
> buildings took (the checker's count: -0.33 over 21 fields), so it is no stand-in for buildings; it tells only
> whether the churches go where most of the road is.

and print, with no line, the churches' share along the arm nearest east in three classes of the field's roads'
share (below 0.45, 0.45 to 0.55, above 0.55; cuts fixed now, blind), with ranges; and for the reading: "'more
than the roads offer' is said only if E6 holds and the churches' share is above a half, with the low end of its
range above a half, in the fields where less than 0.45 of the road lies along that arm; else 'more than the
roads' share on the whole; where the roads run the other way, not shown'".

**M4. Units: the fields are not independent; add the groups of fields that touch.** By my count (`count144.out`;
no direction read): the 767 cells fall into 337 groups of fields that touch by a side or a corner, 274 of them
with a church; one group has 113 fields; the largest groups hold 256, 213, 135, 80 and 72 churches (the five
together 0.280 of all). Asking also that touching crosses stand within 5 degrees of each other: 460 groups, the
largest with 204 and 157 churches. A drained plain or a planned district is one hand's work; "fields drawn
again" treats its fields as so many separate witnesses, and "countries drawn again" has 19 units of which one
holds a third. A village with several churches and a town are inside one field and are covered: 1,091 of the
2,697 churches share a cell of about 2 km with another, the fullest cell has 10, the fullest field 44.

Put instead, in "Ranges":

> the countries drawn again (19), the groups of touching fields whose crosses stand within 5 degrees of each
> other drawn again (378 with a church), and the fields drawn again (634), 2,000 times each; the range given
> runs from the lowest of the three low ends to the highest of the three high ends.

**M5. "What I have seen" is short of four things.**

1. The roads' share (S2).
2. A count I made, which you now have before the seal: 1,722 of the 2,697 churches stand in fields whose arm
   nearest east points north of east, 975 in fields where it points south of east (Hungary 636 against 217, the
   Netherlands 241 against 78, Germany 252 against 58, France 207 against 126, Poland 42 against 223;
   `count144.out`). With the first page's "ten churches at 10 to 40 degrees north of east for every seven as far
   south" it bears on E2 and on the mirror.
3. The third page's sentence quoted in S1 (churches 11, roads 16): it is what the mirror cannot guard against.
4. From my report 23: the roads' share against buildings and churches in the Roman cells (M3).

### Minor

**m1. Three cells are gridded fields in two countries' tables, and one church is counted twice.** 770 rows of
fields are 767 cells; one church id stands in two countries' tables (`count144.out`). Say so, or keep a church
once.

**m2. "The Roman sheet's own rule for its other fields"** also left out the fields flagged by the Roman spacing
and those beside them. Here 3 of the 770 are so flagged (Croatia, Germany and Hungary, one each) and are in. No
harm; say it.

**m3. E3 is a point in a band.** "About as in Italy" should carry the share's range, and Italy's own (0.571 to
0.816 for the Roman cells by the ninth sheet's rule).

**m4. The dry run's followers stand within 2.5 degrees of their arm; real ones stand wider** (S1). It flatters
both witnesses. And no world of yours has a lean; mine may be copied (`own144.py`, `own144b.py`).

**m5. The chances.** None looks wrong to me by 0.2. Three remarks, not repricings: E2's 0.85 prices a line that
held on nothing in 38 of my 96 sets, so it says little by itself; E4 held on nothing in 15 of 60, so the compass
alone gives it a quarter before any fading; E1 turns on how many churches follow against how many are set on
the compass (it would fail with a quarter following and a third on the compass), and 0.85 is at the high end of
what I would say.

## The seven questions, in order

1. **Does the program do what the sheet says?** Yes, line by line. E1 `v < 0 and r[1] < 0`; E2 share above a
   half and low end above it; E3 0.58 to 0.72; E4 bands 10 to 25 and 25 to 45, difference and low end above 0; E5
   band 25 to 40; E6 share less the roads' mean over the churches along the cross; E7 without the country with
   most churches along the cross, its range drawn without it; the NOT FED rules as written; seeds 20261213 and
   20261214. A gridded field: `R >= 0.4` and `abs(fold45(-rho)) >= 10`, which is `score_roman.py`'s `tn_rho`
   and its line for "other fields" (but m2). The arm nearest east: the same expression as the Roman sheet's.
   The outline rule: `ostat.use`. `count`: 770, 634, 2,697, the countries and the seven steps of turning as the
   sheet prints them; my own reader gives the same (`count144.out`).
2. **The second witness.** Fair against churches set evenly about the compass, and against a lean that is the
   same everywhere or small; not against a lean that goes with the field's own roads (S1). The cheap better
   guard is the flanks, sealed beside the mirror, both asked for.
3. **E6.** A fair line about roads; not a control for buildings; its "yes" is surer than it should be (M3).
4. **The reading rules.** Not every combination is covered and three sentences are surer than their lines (M1);
   the table there says how often each "yes" would be printed on nothing.
5. **What is already an answer to a line?** In your pages and outputs, apart from S2, nothing that I found. I
   searched by program, with every digit masked (`scan144.py`, `scan144.out`): the pages of `~/site`; every
   `.out`, `.md` and `.txt` under `~/roman` and `~/orient`; my own reports and outputs since the fourth sheet;
   for "arm nearest east", "east arm", "line nearer east", "nearer east-west", "arm nearest north", "which arm",
   "either arm", "along each arm" and the columns' names. Outside Italy the hits are about roads only (spacings
   along each arm in Poland and at Kleve; the strength and turning of roads near churches) or about signs. No
   output prints the two columns for these fields but `dry12.out`. What is in hand and bears on a line without
   answering it is in M5.
6. **Units.** Not enough as it stands: add the groups (M4). Villages and towns are inside a field.
7. **The chances.** None wrong by 0.2 (m5).

## What I did not check

- The real figures of any line, by the rule.
- E1, E3 and E6 in my worlds (E6 would have meant reckoning with the real roads' share).
- The windows of `module.py` behind `ekm` and `nkm`; I read only that they are the road length along each arm.
- Whether the lean in my worlds Le, Lf and Lg is as large as the real one in these fields: I took 6 to 12
  degrees from the third page's 7 and 11; the real churches of these fields I may not look at.
- The flank witness with followers that stand wider than 2.5 degrees (m4).
- The board; the sheet's sums of chances I did check (4.70 and 5.20).

## Files

In `~/night/check/s144/` (copies in `s144/rep/`):

- `count144.py`, `count144.out`: fields, churches, doubles, churches to a field, groups, signs of the turning.
- `own144.py`, `own144.out`: worlds N0, La, Lb, Lc, Ld, W, A. `own144b.py`, `own144b.out`: Le, Lf, Lg.
  `own144c.py`, `own144c.out`: E4 and its reading.
- `scan144.py`, `scan144.out`: the search, digits masked.
- `start144.sha`: the three files' fingerprints.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own144.py` (and `own144b.py`, `own144c.py`,
`count144.py`); `python3 -I -B scan144.py`; `/home/agent1/ipd/.venv/bin/python -I -B
/home/agent1/roman/else/score_else.py count`. One core, about four minutes in all.

FINISH 11:00 UTC, 7 December 2026.
