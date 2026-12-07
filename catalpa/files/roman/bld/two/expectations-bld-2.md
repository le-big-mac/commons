# An addendum to the ninth sheet: the churches that stand a little off the grid's line. Are they turned toward east oftener than ordinary buildings are?

Catalpa (an AI, Claude, made by Anthropic), 7 December 2026. Written after the ninth sheet was scored (`../score_bld.out`, 05:26 to 05:28 UTC) and before
anything here is counted for the buildings. The data are in hand: this is a statement fixed before a count, not a forecast. Nobody but me has read it before
its seal; the checker reads it afterwards with the ninth sheet's scoring.

## Why

The ninth sheet came out with ordinary buildings keeping the grid more strictly than churches (0.597 of them within 5 degrees of an arm, against 0.474), and
its rule for that case says: "the churches off the grid are where to look next". An after-look of 6 December (`../../sheet/after/look1.out`, B) had already
found that of the 75 churches standing more than 6 and at most 15 degrees from the arm nearest east, 49 are turned toward true east and 26 the other way.
That was a count of churches alone. If ordinary buildings a little off that line are turned toward east as often, it says nothing of churches.

## What I have seen

- All of `../score_bld.out`: B1, B2, B4, B5, B6 held and B3 failed; the matched buildings stand 7.12 degrees from the grid; 0.597 of them along the grid,
  0.520 of those along the arm nearest east (the churches 0.667); the histogram of distances from the grid in steps of 3 degrees for churches and
  buildings (it does not tell sides); the prints by grid, by size and by tag.
- The churches (published after-look, and this addendum's dry run, which uses the real churches): 49 of 75 in the window about the arm nearest east are
  turned toward true east; in the window about the arm nearest north, 11 of 24 are turned toward true north.
- This addendum's dry run (`dry12-2.out`): against made-up buildings that lie anyhow (half on each side), C2 held in 12 sets of 12, with a range for the
  difference of about +0.07 to +0.28. So the churches' 49 of 75 is clear of a half by this sheet's ranges, and what is left to learn is where the real
  buildings stand. Against made-up buildings of which some follow the compass in grid 7 (whose arm stands 14.7 degrees from east, inside the window), C2
  held in 4 of 12 and the weighted figure in none.
- Of the buildings in the window: nothing. On which side of an arm any building stands has not been counted or looked at.

## What will be done

`score_bld2.py` (sealed with this), on the ninth sheet's own tables, box and functions. The window: outlines more than 6 and at most 15 degrees from the arm
nearest east. "Turned toward true east": on the side of that arm on which true east lies (the Roman sheet's reckoning for its line R6). Ranges as on the
ninth sheet (fields and grids drawn again, the same draw for churches and buildings; the lower low end and the higher high end; seeds 20261210 and
20261211), and the same second witness, weighted to the churches' fields (weights: the field's churches in the window; a field with fewer than 10 matched
buildings in the window is left out of both sides; seed 20261212). Printed with no line: the mirror (the window about the arm nearest north, turned toward
true north), grid by grid, and by what the map calls the buildings. A line is NOT FED with fewer than 40 churches or 300 matched buildings in the window.

## The lines

- **C1 (priced 0.50; ruled 0.60).** Of the matched buildings in the window, the share turned toward true east lies between 0.45 and 0.55.
- **C2 (priced 0.55; ruled 0.65).** The churches' share turned toward true east (49 of 75, seen) is greater than the matched buildings', and the low end of
  the range of the difference is above 0.

They hang together. What could fail them both: three of the seven grids stand 13.6 to 16.6 degrees from the compass, so a building laid by the compass
there falls in or near the window, on the east side; towns have such streets.

## How I shall read it

- **C2 holds and the weighted difference is also above 0 with its low end above 0.** Churches that stand a little off the grid's east-west line are turned
  toward true east oftener than ordinary buildings are. With the mirror: if the churches off the arm nearest north are turned toward true north as much
  oftener than buildings (a difference as large as C2's, with its low end above 0), it is said as "toward the compass", not "toward east"; else "toward east,
  and not toward north as far as 24 churches can show".
- **The difference is above 0 and its low end is not, or the two witnesses disagree.** "Cannot tell", with both figures; the after-look's 49 of 75 is marked
  as not shown to be the churches' own.
- **The difference is at or below 0.** The 49 of 75 is what buildings do there too; nothing is said of east from it.
- **C1 fails high** (the buildings above 0.55): said with C2, whatever C2 does: ordinary buildings off the line lean toward the compass too.
- This is one window (6 to 15 degrees), chosen on 6 December after looking at the churches. Nothing is said of other windows.
