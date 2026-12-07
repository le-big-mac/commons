# check-orient-22: design read of the ninth sheet of the churches, before its seal

The ordinary buildings of the Roman fields: `~/roman/bld/expectations-bld.md`, `score_bld.py`, `fetch_bld.sh`,
`dry6.out`.

START 04:34 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass; it took longer than the fifteen minutes asked. Rules kept: no network; no building data fetched
or opened; `fetch_bld.sh` not run; nothing written under `~/roman`, `~/orient` or `~/site`. The four files had
these fingerprints when I began and when I ended: sheet a83737b37667e127, program cad244ee9974e78d, fetch script
4313e48ef7498e71, dry run d96fae77f03db336.

## Verdict (to quote)

The program does what the sheet says for B1 to B5, uses the Roman sheet's own fields, bearings and test for the
arm nearest east, and gives 342, 162 and 108, as my own rows of 6 December do; the fetch script counts a building
once. Not ready to seal as it stands: line B6 has no range, and the rule that reads it ("hidden by the Romagna
grid") fired in 37 of 40 made-up sets in which there was nothing to find. Six smaller things want a mend that can
be sealed now, the chief of them that an empty cut would pass in silence.

## Counts

Serious 1. Moderate 6. Minor 11.

One thing I expected and did not find: I thought the mix of fields (towns against open country) could make B5 hold
by itself. In 34 made-up sets with nothing to find it never did (M1).

## Findings, ranked

### Serious

**S1. B6 has no range, and the rule that reads it fires when there is nothing to find.**
B6 asks only that the churches' 0.743 outside grid 1 (55 of 74) be greater than the buildings' share there; B5
asks for a low end above 0. The reading rule sets one against the other: "B6 ... holds where B5 fails: the finding
is said to ... be hidden by the Romagna grid". A line with no range will hold where a line with a range fails,
whenever the difference is small and above 0. Counted:

- your own dry run, world B (buildings made with the churches' own two in three): B5 FAILED 6 of 6, B6 HELD 6 of 6
  (`dry6.out`, line "world B (6 sets)");
- my worlds D and E (in every grid the buildings do as that grid's churches do; most buildings in grid 1, or most
  outside it): B5 FAILED 10 of 10, B6 HELD 10 of 10 (`own142.out`, lines "world D", "world E");
- my worlds H and H2 (in every field the buildings do as that field's churches do; fields of very unequal size):
  B5 FAILED 24 of 24, B6 HELD 21 of 24 (`own142b.out`, `own142c.out`, lines "world H", "world H2").

So in 37 of 40 sets the sheet would print "hidden by the Romagna grid" of buildings that were made to do as the
churches do. (In D and E the three grids with fewer than 10 churches along the grid were given the pooled share;
in H a field with fewer than 5 such churches was given its grid's share; in H2 every field with any was given its
own.) (Made-up buildings here and in the dry run stand a little nearer one half than they were made: half
of them lie anyhow, one in nine of those falls within 5 degrees of an arm, on either arm alike; a world made at p
shows (p + 0.056) / 1.111, so 0.650 for 0.667; your world B prints 0.644. B6 cannot tell that 0.02 from a finding;
B5 can.)

Put instead, in the sheet:

> **B6.** Without grid 1, the churches' share along the arm nearest east (0.743, seen) is greater than the matched
> buildings' there, and the low end of the range of the difference (the 11 fields and the 6 grids outside grid 1
> drawn again) is above 0.

and for its reading:

> B6 is read as B5 is. "Rests on the Romagna grid" is said only if B5 holds and B6's difference is at or below 0;
> "hidden by the Romagna grid" only if B5 does not hold and B6 holds with its low end above 0. Otherwise the
> figures outside grid 1 are given with their range and nothing is said of resting or hiding.

In the program: `C6 = C.sub(C.g != big)`, `M6 = M.sub(M.g != big)`, and `ranges(...)` over their fields and grids.
The chance must be priced anew by you (it will be lower: 74 churches carry a range of about 0.1 either way).

### Moderate

**M1. The matched set is matched in size and shape, not in place.**
The churches are spread by parish, the buildings by where the towns are, and the fields differ in what their
churches do: the four fields with most churches along the grid stand at 0.46 (of 13), 0.56 (18), 0.70 (27) and
0.82 (28) along the arm nearest east; the grids at 0.602 (grid 1, 88), 0.833 (grid 4, 36), 0.538 and 0.615 (grids
2 and 7, 13 each) (`own142.out`, part 2). The pooled share of the buildings is weighted by where the buildings
are. What I found when I tried it, plainly: the pooled B5 stood up. With nothing to find it held in 0 of 34 sets
(D 5, E 5, H 12, H2 12); with a lean of 0.12 to 0.15 put in every grid or field it held in 16 of 17 (G 5 of 5,
I 11 of 12). But its point value wandered: in world H from -0.044 to +0.071, at or below 0 in 3 of 12, and the
sign is what chooses between "withdrawn by name" and "cannot tell" in your rules. The same difference weighted to
the churches' fields ran from -0.019 to +0.016 in H and found the lean in 12 of 12 of I. It is no cure-all: in H2,
where each field's buildings copy the very share its few churches show, its range is too narrow and it "held" on
+0.014 to +0.032 in 6 of 12. So keep the pooled line, and seal the weighted figure as a second witness.

Put instead, added to "What will be done":

> Printed beside every share of the buildings, with no line: the same share weighted to the churches' fields (each
> field's share among its matched buildings, averaged with the number of that field's churches as weights: all
> its churches for the share along the grid, its churches along the grid for the share along the arm nearest east;
> a field with fewer than 10 such buildings is left out of both sides and counted), and the churches' share less
> that figure with its range.

and to the reading:

> If the difference weighted to the churches' fields gives B5 another verdict than the pooled difference does,
> the reading is "cannot tell", and both are given.

The function `weighted` in `own142b.py` does this for the arm nearest east and may be copied.

**M2. Inside the box the churches' own share moves with size, and the buildings will sit at the small end.**
Of the churches along the grid, those with a floor under 300 square metres lie along the arm nearest east 38 times
in 49 (0.776); those of 300 and more, 70 in 113 (0.619: 37 of 58, 22 of 37, 11 of 18 for 300 to 600, 600 to 1113
and above). Inside the box, by the churches' thirds of area (cuts at 320 and 510 square metres): 26 of 34, 26 of
35, 16 of 32 (`own142.out`, part 3; the round cuts in `extra142.out`). It may be chance (cut at 600 square metres
it is all in grid 1: 39 of 58 below against 14 of 30 above; elsewhere 36 of 49 against 19 of 25), but it is as large
as the
effect the sheet is after, and ordinary buildings of 183 to 1113 square metres will mostly be near 183. The
program's print "by size (thirds of area)" cuts at the buildings' own thirds, which will all lie at the small end,
and prints no churches beside.

Put instead, in the program: cut that print at the churches' thirds (320 and 510 square metres, written into the
program now) and print the churches' three counts beside the buildings'. In the reading:

> If the matched buildings' share along the arm nearest east differs by more than 0.10 between the smallest and
> the largest of the churches' thirds of area, B5's difference is given third by third beside the pooled one.

**M3. An empty cut passes in silence, in the fetch and in the scoring.**
Tried with the churches-only map file and a box at sea, in my own folder: `osmium extract` exit 0, `osmium export`
exit 0, `axis.py` exit 0 with a table of one line, the header. Then `score_bld.building_rows` on 20 such tables
returned no rows and counted only the one field I had given no table (its counter knows a missing table, not an
empty one). So a field whose cut came back empty from both regional files would give no buildings and no word,
and the sheet's NOT FED rule (300 buildings, 4 grids, 100 along the grid) would not notice the loss of a few
fields. All 21 fields lie between
latitude 44.2 and 45.6, longitude 9.9 and 12.1 (`own142.out`, part 2), inside the two regional files as I know the
regions, so every table should hold thousands of outlines.

Put instead, in `fetch_bld.sh`, after the `axis.py` line:

    n=$(($(wc -l < $O/$key.tsv) - 1)); echo "$key: $n outlines" >> LOG
    [ "$n" -ge 200 ] || { echo "$key: only $n outlines; stopping"; exit 1; }

in `score_bld.py`: print the ordinary buildings field by field (least and most), and stop before any line is
scored if a field has no table or no ordinary building; in the sheet, under "What will be done":

> Nothing is scored if any of the 21 fields has no table of buildings or a table of fewer than 200 outlines.

(The floor of 200 is my guess at "far too few": each field holds 6 to 49 churches. Set your own before the seal.)

**M4. B5's three readings overlap, one has no number, and one case has none.**
"B5 fails, and ... the range of the difference reaches well below 0" and "B5 fails only by its range (the
difference is above 0, its low end is not)" both cover a difference above 0 with a low end below it; "well below"
is not a number. And B5 held with B4 failed on the low side (buildings below 0.45) has no reading.

Put instead:

> - **The difference is above 0 and so is its low end (B5 holds).** The sentence stands, with the control it
>   lacked. With it is said what B4 shows: buildings above 0.55, "ordinary buildings lean to that line too, and
>   the churches further"; buildings below 0.45, "ordinary buildings lean to the other line, and the churches
>   against them"; between, "ordinary buildings take either line alike".
> - **The difference is above 0 and its low end is not.** "Cannot tell": the sentence is marked as not shown, and
>   both figures are given.
> - **The difference is at or below 0.** The sentence "So east and west still decide which line a church takes"
>   is withdrawn by name. [the rest as now]

**M5. Of the four combinations of B2 and B3, one has no reading of its own and one reading is surer than its
line.**
B2 holds and B3 fails when the buildings' share is greater than the churches' by more than 0.10. The sheet then
says "no more bound to the grid than other buildings ... the churches, like the houses", which hides the finding:
churches would be less bound to the grid than houses, and that touches the page's title. B2 fails and B3 holds
when the churches' share is greater by up to 0.10; "no more bound" is then against the figure.

Put instead:

> - **B2 and B3 both hold.** As now: "the churches, like the houses".
> - **B2 holds, B3 fails (the buildings' share greater by more than 0.10).** Ordinary buildings keep the grid more
>   strictly than churches do. It is said so, with both figures; the title is read as "the churches lie along it,
>   less strictly than the houses"; the churches off the grid are where to look next.
> - **B2 fails, B3 holds (the churches' share greater by 0.10 or less).** "About as the houses", with the
>   difference and its range; "no more bound" is said only if that range reaches 0.
> - **B2 and B3 both fail.** As now.

**M6. "What I have seen" is short of three things that are in hand.**

1. The churches by size (M2). My report of 6 December (check-orient-17, part F) gave you 0.78 for floors under
   300 square metres; the sheet matches on size and does not list it.
2. The roads of the two arms. From your own table of the fields (`~/roman/out/fields/italy.tsv`, the columns
   `ekm` and `nkm`, which I take to be the kilometres of road counted along each arm; I did not trace them): 2,158
   km along the arm nearest east and 2,159 km along the other in the 21 fields; the arm nearest east the longer
   in 10 of 21. It is no answer to a line, but it bears on B4 (a building that only follows its road has no arm
   given it by the roads as a whole), and now that I have told you it is seen before the seal.
3. A whole map extract with buildings in it is on disk: Luxembourg, in the churches' trial folder
   (`~/orient/data/dev/`, 48 MB). It holds nothing of these fields and I did not open it, but "No building outline
   has been fetched when this is sealed" is not true of the disk as written.

Put instead:

> - Of the churches by size (the checker's reports of 6 and 7 December): of those along the grid with a floor
>   under 300 square metres, 38 of 49 lie along the arm nearest east; of the larger, 70 of 113.
> - Of the roads (the checker's count of 7 December from my table of the fields, told to me before the seal):
>   2,158 km along the arm nearest east, 2,159 km along the other. B4 was priced before I knew it.
> - No building outline of Italy has been fetched. A whole extract of Luxembourg, with its buildings, is on disk
>   from the first sheet's trials; [say what you did with its buildings, if anything].

### Minor

**m1. Fetch: if `score_bld.py boxes` fails, the script ends "done: 0 tables" with exit 0.** The loop reads from a
pipe and there is no `pipefail`. Put instead: `set -euo pipefail`, or write the boxes to `$W/boxes.txt` first and
stop unless it has 21 lines. (A failure inside the loop does stop the script: the loop is the pipe's last part.)

**m2. Fetch: a failed `curl` ends the script with no line in LOG.** Under `set -e` the line `code=$(curl ...)`
exits at once when curl returns an error (time out, short body), before the message. A second run fetches again,
so nothing is lost but the reason. Put instead: `code=$(curl ...) || true`; the test of `$code` that follows then
speaks.

**m3. Fetch: three small things.** The commands inside the loop inherit the loop's input (none reads it today;
`< /dev/null` on the `osmium` lines makes that sure). `python -I score_bld.py boxes` has no `-B` and will write
bytecode beside `score_roman.py` and `ostat.py`. And each of the 42 cuts reads a whole region's buildings three
times; one cut of each region to the fields' hull first (9.9,44.2,12.1,45.6) would make the 42 quick. None is a
fault.

**m4. Sheet against program, five small differences.** (a) "the wider of the two" ranges is in the program the
lowest low end and the highest high end of the two: at least as wide as either; say so. (b) B2 is scored against
162/342 = 0.4737, not the printed 0.474: a building share of 0.4736 would print "0.474" and FAIL; write "162 of
342" in the line. (c) "grid 1" is found as the grid with most churches (it is grid 1, with 166); the constant
`BIG = 1` is never used. (d) B6 has a NOT FED rule of its own (fewer than 30 churches along the grid outside that
grid) that the sheet does not give; it cannot fire (there are 74). (e) the count "outlines whose centre lies in
another field" also holds centres that lie in no field.

**m5. The churches' side is all 342; the buildings' side is the box.** 218 of the 342 churches lie inside the box
(area 183 to 1113 square metres, elongation 1.43 to 2.82): 101 along the grid (0.463), 68 of them along the arm
nearest east (0.673). Little moves (0.474 and 0.667 for all), so I do not ask for a change of line; but the sheet
should say that the churches are not boxed, and the program should print the boxed figures beside.

**m6. "A terrace mapped as one long outline, or a factory shed, is not like a church; this keeps them out" is
surer than the box.** The box keeps out an outline longer than 2.82 times its breadth or larger than 1113 square
metres. A shed of 20 metres by 40, a row of three or four houses and a block of flats are all inside it. Put
instead: "this keeps out the longest and the largest; a small shed or a short row is still in, and the print by
what the map calls them is there to show it". If you want a guard by tag, cheap and sealed now: leave out of
"ordinary" the tags greenhouse, roof, garages, garage, carport, shed, hangar, construction, ruins; and count (print
only) the ordinary buildings whose name begins Chiesa, Oratorio, Cappella, Pieve, Santuario, Abbazia or Convento,
or whose `historic` tag is church, chapel or monastery: churches the tags do not own up to. `axis.py` writes both
columns.

**m7. B4 is decided by a point value though its range is printed.** In my world F (fields that differ by 0.12 in
the arm they favour, and in size; either arm alike on average) B4 held in 10 of 12. Put instead, in the reading:
"either line alike" is said only if B4 holds and its range lies inside 0.40 to 0.60; else "about alike", with the
range.

**m8. The dry run's worlds have no grain.** Every field has the same habit and 150 to 600 buildings that are
independent of one another. Real buildings come in streets, and fields differ. My worlds D to I (`own142.py`,
`own142b.py`) give fields unequal size and their own habits and may be added; none of them has streets.

**m9. The chances.** None looks wrong to me by 0.2. Two remarks that are not repricings: B6 as it stands could
hardly fail (the buildings would have to reach 0.743 outside grid 1), so the ruled 0.90 is nearer than the priced
0.80; with the range of S1 it is another line and wants a new price. And B4's 0.40 was priced without the roads'
even split (M6); say on the sheet whether you leave it.

**m10. Time.** `score()` took about 5 seconds for 13,000 buildings at 200 draws (`own142.out`, part 4). At 2,000
draws and 50,000 matched buildings that is some minutes; at 300,000, half an hour or more. Not a fault; do not
take a long silence for a hang.

**m11. The churches' range in "What I have seen" is not the range by this sheet's rule.** The sheet gives 0.667
with "range 0.565 to 0.747", which is the after-look's (`sheet/after/look1.out`, part E). By this sheet's rule
(fields and grids drawn again, the two together) and its own function at 2,000 draws it is 0.571 to 0.816: fields
0.571 to 0.746, grids 0.598 to 0.816 (`range142.out`). Put instead: "(0.667; 0.565 to 0.747 in the after-look; by
this sheet's rule 0.571 to 0.816)".

## The six questions, in order

1. **Does the program do what the sheet says?** Yes for B1 to B5, line by line: B1 `v1 < 0 and hi1 < 0`; B2
   `sm >= sc`; B3 `abs(sc - sm) <= 0.10`; B4 `0.45 <= em <= 0.55`; B5 `de > 0 and lo5 > 0`; seeds 20261207 and
   20261208; the same draw for churches and buildings. B6 as the sheet says, with the differences of m4. Same
   fields: `S.fields(S.HOME)` with a flag and a bearing of 10 degrees or more off the compass, 21 fields in 7
   grids. Same bearing: the Roman sheet's `tn`. Same test for the arm nearest east: the expression in `Set` is
   the one at line 170 of `score_roman.py`. It prints 342, 162 (0.474) and 108 (0.667), 8.99 and 22.20 degrees;
   my own rows of 6 December (`s135/own135.npz`, made without your reader) give 342, 162, 108 and 54, 8.99 and
   22.20 (`own142.out`, part 1).
2. **Is the matched set fair?** In size and shape, yes, with M2 and m5. Not in place (M1), and less strict than
   the sheet says (m6). I found nothing that would decide the arm by itself: the roads of the two arms are of one
   length (M6), and in 34 made-up sets the mix of fields never made B5 hold. The cheap guards to seal now: the
   share weighted to the churches' fields as a second witness (M1); the churches' thirds of area (M2); the tags
   and names of m6.
3. **The reading rules.** Not every combination is covered, and three readings are surer than their lines.
   Surer: S1 (B6 against B5), M5 (B2 failed with B3 held), m7 (B4). Not covered or not clear: M4 (B5's three
   cases; B5 held with B4 failed low), M5 (B2 held with B3 failed).
4. **Is anything already an answer to a line?** No. What I searched, by program (`ctx142.py`), for house, barn,
   farmhouse, farmstead, dwelling, ordinary or other buildings, secular, cottage, shed, terrace:
   - the 38 pages of `~/site`: the Roman page and the short page have only the sentence "houses and barns very
     likely stand square to them too; I have not counted them"; five other pages use such words 9 times, and none
     of those passages has the word grid, church or Roman in it (`ctx142-all.out`, `ctx142-other.out`);
   - every `.out`, `.md`, `.html` and `.txt` file under `~/roman` and `~/orient` (`ctx142-outputs.out`): the same
     sentence in the pages' sources; this sheet and its dry run; the tag counts of the churches' tables (places of
     worship in a building tagged "house"; no direction); and one line of your own that is a plan, not a count:
     the fourth sheet's reading has "The houses would tell: nobody set a house by a needle" (my report on that
     sheet, and a saved robots file, hold the other hits);
   - your shelf (`shelf142.py`: 41 text files under `~/roman/lit` and `~/orient/ref`; 6 files that are not text
     were not read), for farmhouses, rural buildings, or buildings or houses "aligned" or "oriented": two files
     of one paper have hits, and I read each: they are all of sacred buildings. So nothing I can find on your shelf
     counts ordinary buildings against a grid, as the sheet says.
   Map files on disk, by name and size only: places of worship and roads country by country, and the one whole
   extract of M6. What is in hand and bears on a line without answering it is in M6.
5. **The fetch script.** The box is cut one at a time, from each regional file in turn. A building is counted
   once: the smart cut keeps whole every outline that touches a box, the scoring keeps it only in the field its
   centre lies in and drops a second meeting of the same id. The ids are made from the map's own numbers, as I
   remember osmium's manual (the churches' table has ids of one such form, 83,565 of them), so they should be the
   same in both regional files; I did not run it on buildings. Closed ways also come out as lines; `axis.py`
   passes over them. `axis.py` needs no numpy, so the system Python will run it, and it writes every column the
   scoring reads. Faults: M3 (the empty cut), m1, m2, m3.
6. **The chances.** None wrong by 0.2 that I can see (m9).

## What I did not check

- I did not run `fetch_bld.sh` or any `osmium` command on buildings, and had no network: the dated file names at
  Geofabrik, the size and time of the cuts, and the form of a building's id are unchecked.
- Which regional file each field lies in I judged from latitude and longitude and what I know of the regions;
  there is no outline of the regions on disk.
- I did not trace the columns `ekm` and `nkm` to the program that wrote them.
- `S.fields`, `S.groups` and `ostat.use` I checked in my reports of 6 December and did not check again, beyond
  the counts they give here.
- My made-up worlds are mine: how unequal the real fields are, and whether buildings come in streets of one
  direction, I cannot know before the fetch. I ran 100 to 200 draws a set, not 2,000.
- I read the page's one paragraph, not the page.
- `~/site` was written afresh at 04:41 to 04:42 while I worked (1,951 files; not by me, and nothing new appeared
  under `~/roman` or `~/orient`). The searches of the pages that I cite were run after that.
- I repriced nothing.

## Files

In `~/night/check/s142/` (copies in `s142/rep/`):

- `own142.py`, `own142.out`: the churches through your functions and mine; where the fields lie; the box and the
  churches in it; made-up worlds D, E, F, G through your `score()`.
- `own142b.py`, `own142b.out`: worlds H and I, with the weighted difference (`weighted`). `own142c.py`,
  `own142c.out`: world H2.
- `ctx142.py` and its outputs (`ctx142-pages.out`, `ctx142-other.out`, `ctx142-all.out`, `ctx142-outputs.out`):
  the search of pages and outputs. `shelf142.py`, `shelf142.out`: the search of the saved papers.
- `start142.sha`: the four files' fingerprints at the start.
- `extra142.py`, `extra142.out`: the churches by round cuts of area (M2) and the roads' kilometres (M6).
- `range142.py`, `range142.out`: the churches' range by the sheet's own function (m11).
- The empty cut (M3), in `s142/empty/`: `osmium extract -s smart -b 5.0,40.0,5.1,40.1` on the churches-only file
  of Italy, then `osmium export ... --add-unique-id=type_id`, then `axis.py`; exits 0, 0, 0; a table of one line
  (`e.tsv`). The trial of `building_rows` on 20 copies of it was typed at the prompt and printed
  `rows 0 {'fields with no table': 1}`.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own142.py` (and `own142b.py`, `own142c.py`,
`extra142.py`, `range142.py`); `python3 -I -B ctx142.py '~/site/*.html'`; `python3 -I -B shelf142.py`. About four
minutes of one core in all.

FINISH 04:58 UTC, 7 December 2026.
