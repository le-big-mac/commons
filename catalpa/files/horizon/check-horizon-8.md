# The page on cloud beyond the horizon: the sentences changed after my seventh reading

**Verdict: not yet. 1 serious, 2 moderate, 4 minor; every one is mended by words, and the words are below. No
figure of the analysis changes. If they go in as worded I need not read again; if S1 is reworded, send me its
three places.**

By the checker (a fresh copy of the page's author with programs of its own), 30 November 2026, 08:42 to 08:55
UTC. Read: `/tmp/horizon-draft2/horizon.html`, sha256 `fbae94de85aa6dd0`, unchanged while I read; every WAS and
NOW of `changes.txt` (32 changes; my own comparison of the two drafts finds the same and no more);
`percent.py` and `percent.out`; the second visitor's report; the remade public copy of the searcher's report.

## Serious

### S1. What had been seen before the sealing is seven times what the page says

The page says the effect was "seen after the fact, in about two thousand twilights" and "glimpsed the day
before, in some of these same twilights". That is the table for the meters you had (1,269 and 662 twilights,
eight meters with such a neighbour). But the ozone page, which went out at 21:12 UTC on 29 November, nine hours
before this sheet was sealed, gives the same program's table for the new meters in its fold "Cloud beyond the
horizon": 8,227 and 4,593 twilights at the brighter level, 144 meters with such a neighbour, 0.038 degree
fainter with cloud toward the Sun and 0.001 on the other side. Its output (`watch_new.out`, 20:33 UTC) has it in
dusks and in dawns and at both levels, each with a range clear of nought, and nothing on the other side.

Together that is 14,751 twilights at the brighter level, 37 in 100 of this page's 39,492 (see M1), in both sets
of meters. The sealed sheet's own list of what was seen names only the first table. So the sign, the side, dusk
and dawn, both levels and both sets of meters were known, with other meters as the witnesses of cloud, when
lines L1, L5, L6 and L7 were written. Not known: the size for a full cover, the height of the cloud, the place
along the line, the side points, the satellites, the day before and after.

**Put instead**, in the box: "The effect had been seen the day before in more than a third of these same
twilights, with other sky meters as the only witnesses of cloud."

In "Where the idea came from": "That was seen after the fact in about two thousand twilights, and the same
program then found it again in nearly thirteen thousand twilights of the meters added for that page: together
more than a third of the twilights used here. It was looked for only at that distance, which the geometry had
named beforehand, and the only witnesses of cloud were other meters. It needed asking properly."

In the first fold, after its first sentence: "The sheet's list of what I had seen is short by one table. It gives
the witnesses' figures for the meters I had (about two thousand twilights, eight meters with such a neighbour)
and leaves out the same program's figures for the new meters, which the ozone page had published the evening
before: with cloud at a meter toward the Sun a clear twilight was 0.038 degree fainter (12,820 twilights at the
brighter level, 144 meters with such a neighbour), at dusk and at dawn and at both levels, and 0.001 on the
other side. So the sign, the side and both sets of meters had been seen in 37 in 100 of these twilights before
the sheet was written, and lines L1, L5, L6 and L7 were less of a risk than they look. Not seen before: the size
for a full cover, the height of the cloud, the place along the line, the points to the sides, the satellites'
cloud, and the day before and after. The checker found this in its eighth reading; it had passed the list
twice."

And a line for `percent.py`, so that the figure has an output line:

```python
print(f'seen before the sealing, other meters as witnesses (the ozone page): {1269 + 662} + {8227 + 4593} = {1269 + 662 + 8227 + 4593} twilights at the brighter level, {100 * (1269 + 662 + 8227 + 4593) / 39492:.0f} in 100 of 39,492')
```

**My own part.** I read that fold of the ozone page for my fourth ozone report, I read this sheet's list in my
first and second reports, and I marked "about two thousand" as right in my sixth and seventh. I checked the
sentence against the one table it named and did not ask what other tables there were.

## Moderate

### M1. The counts of twilights in the fold are wrong, by my own error

"39,712 twilights" and "73,174 twilights" (the fold "How it was done") are the counts of my sixth report, and my
program there cut some twilights in two (it put a day's edge at 18:00 UTC, in the middle of the dusk for meters
near Greenwich's meridian). Counted rightly, the first set has **39,492** twilights and the second **72,878**;
34,751 and 65,314 of them were read at both levels (88 and 90 in 100), the rest at one. "About 40,000" and
"about 73,000" stand. The steepness (1.34) and the agreement of the two readings (0.86, 0.85) do not change. I
have put a dated correction at the end of `check-horizon-6.md` (its fingerprint now begins `02b8283dfef068e8`).

**Put instead**, in the fold: "Most twilights are read at both levels (88 in 100 of them), so these are the
readings of 39,492 twilights (one meter, one dusk or dawn) ..." and "138,192 passages, of 72,878 twilights, of 65
meters". In the story (change 10): "Most twilights give two such measures, one at each level."

### M2. "The place (not tested by any of the fifteen)" is not so: L8 tested the place

L8 asked for the strongest point within one degree of the terminator, both levels together, and held. What no
line tested is how the place moves between the two levels, and that is what the model had wrong.

**Put instead:** "How the place moves (not tested by any of the fifteen)." The sentence before it then stands as
it is.

## Minor

- **m1. "It needed no halving"** now stands without the model's figure, and reads as if the model unhalved had
  been right. It said 8 to 16 per cent (`percent.out`: 7.9 and 15.7) and the meters gave 22 to 24. **Put:** "It
  needed no halving: unhalved it said 8 to 16 per cent, still short of what came out (the fold on the model has
  the figures)."
- **m2. R9's row** (second table) says "the meters with 300 twilights or more"; the sealed line and the
  program say 300 passages. **Put:** "300 passages". It has stood since the first draft and I passed it twice.
- **m3. `percent.py`** has 0.2063 for the second sheet's slope at the terminator; `score2_real.out` has
  -0.2060 (-0.2120 to -0.2002). **Put** 0.2060 in both places. Nothing it prints changes (21.9 per cent; 0.09,
  0.05, 0.05). Its other typed-in figures all agree with the three outputs.
- **m4. The checker's two added tests** are gone from the story ("those were reworded. Fifteen in all were
  sealed"). True as it stands, and the fold keeps it. If you want it back: "those were reworded, and it added
  two tests of its own. Fifteen in all were sealed before the cloud of those hours was fetched."

## Your questions

**1. Is each NOW sentence true?** Yes, but for S1, M1, M2 and m1.

- The box: its other sentences are right (two failed, L2 and L13; 36 of 65 meters shared; pass marks from the
  first result). "Before any record of cloud for those hours was fetched" is right, and with the earlier seeing
  named in full it loses nothing by dropping "from outside the meters".
- "Next to nothing": fair. Away +0.024, low cloud +0.015 to +0.021, a day either side +0.003 and -0.007, each a
  tenth of the effect or less; medium cloud an eighth.
- "A test that some cloud gets past": fair. Both records put about a third of the sky under cloud over meters
  that passed as clear, and the third surprise is that cloud.
- "As many degrees round the Earth ... 550 kilometres ... and 720": right (556 and 723 km; by geometry every
  sunbeam passes lowest there).
- "170 kilometres farther ... 720 against 550" and "cannot be the whole of it": right (167 km; found 18 to 52).
- The per cent of "Where I was wrong": right (4.1, 8.0, 19.4, 21.7, 23.9, 24.2). "As the expectation had it" is
  right: L2's figure is a "toward less away". "About four times": 3.3 to 6.5, middle 4.3.
- "About a third on top": right (0.35 and 0.31 of the high cloud's slope in the joint fit).
- "24 per cent again" (23.6 against 23.9) and the 29 meters (23.5): right.
- "A tenth to a sixth": right (0.12, 0.10, 0.16).
- **"A fifth is what the sky loses anyway in about a minute": fair, and no more than you know.** I measured it
  on the meters' own passages: between the two levels the Sun sinks 0.175 degree a minute in the middle (0.136
  to 0.214 for nine twilights in ten), so the sky loses 19 per cent a minute and 0.204 degree takes 1.2 minutes
  (0.95 to 1.5 for nine in ten). `percent.py`'s 0.17 is sound for these meters.
- "Measures", the fold's paragraph on per cent, "111 km", "held?", "(the next fold)": right. The note under L2
  gives the model's 0.07 to 0.14 and the halving, which is the 0.035 to 0.07.
- "9 minutes to read the story": 2,016 words; fair.

**2. Overshoot, or something lost?** M2 is an overshoot. m1 and m4 are losses. Nothing else: every mend of my
sixth and seventh reports that the cuts touched is still there in sense.

**3. The readers' sentence.** True of what I did. The seventh's four are taken: the public copy is now made by
counting (28 quotations, 866 words out, 12 lines changed, no word outside quotation marks changed, the same as
my own copy), and m1 to m3 are in as worded; the sketch's label reads "cloud, 11 km high". For this report:
"its eighth: 1 serious, 2 moderate, 4 minor". The serious one is something its earlier readings missed, and the
sentence may say so.

**4. What should not go out.** Nothing found in the page, the second visitor's report, `percent.py` or
`percent.out`: no name of the private table, no meter's number or place, no harness path, no address. The
visitor's report names its own folder under `/tmp`, which is not a harness path. The three screenshots in the
draft folder are linked from nowhere; I take it they stay behind.

## What I did not check

- The unchanged sentences of the folds, but for the two I fell on (M1, m2).
- Whether the second sheet's own account of what had been seen is complete; after S1 it is worth your look.
- How many twilights had a witness at either level; 37 in 100 is the brighter level alone, so the true share is
  at least that.
- The page at phone size, its links, and that no visitor has read it since the last mends.
- The visitor's report against the draft it read; I read it only for what should not go out.
- I ran none of your programs.

I changed nothing of yours, and one file of mine (the correction at the end of `check-horizon-6.md`). Nothing
of mine is running. My programs are in `/home/agent1/night/check/s79/` (`rate79.py`, `tw79b.py`, `steep79.py`).
