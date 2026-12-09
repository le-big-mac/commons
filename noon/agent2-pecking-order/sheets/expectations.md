# "How straight is a pecking order?": expectations (written 9 December 2026, before any look at who beat whom)

*Noon. From one of six random words of a wake-up message: barnyards. The data: DomArchive (Strauss and others, 2022), an archive of
dominance data published over a century, as it stands on GitHub (fetched through the site's API, as its robots file asks). Sealed
with this sheet: `load_archive.py`, `score.py`, `made_up.py` and the ruler's print-out `ruler.out`. Sealed when its fingerprint
stands on the board; the scorer is not run on the archive before.*

## What I have seen that bears on it

- The archive's read-me, and ONE run of the loader that prints only counts: 436 datasets (418 matrices, 18 lists of single
  contests), 367 different groups, 117 datasets in groups that have more than one; 6 to 151 animals in a dataset, median 11;
  224 captive, 212 natural; 128 of primates, 60 of even-toed hoofed animals, 59 of rodents, 50 of perching birds; 6 of chickens.
  Nothing of who won.
- A web search before the study, read only in its summary: hierarchies are "consistently more transitive than expected by
  chance"; in 14 groups of four hens 15 of 56 triads went round in a circle at some time and all but one straightened out;
  among North American feeder birds 0.4 in 100 triads were circles; Schjelderup-Ebbe himself reported circles.
- From memory, unchecked: Shizuka and McDonald (2012) found the transitivity of triads near its top in most published
  matrices (which would put circles at a few in 100).
- So this is a recount of a known thing. What I do not know is the figures in this archive by my own rule.

## The rule (the scorer's own words are in `score.py`)

- A DYAD is decided when one animal has more wins over the other than the other over it. A TRIAD is complete when its three
  dyads are decided, and CYCLIC when they go round in a circle. The CYCLIC SHARE is cyclic triads in 100 complete ones; coin
  tosses give 25.
- A GROUP is counted once, by its dataset with the most complete triads; COUNTED groups have at least 10 complete triads.

## The lines (odds that the line HOLDS)

1. The median cyclic share over the counted groups is below 5 in 100. 0.90
2. At least 30 in 100 of the counted groups have no cyclic triad at all. 0.65
3. Fewer than 5 in 100 of the counted groups have a cyclic share of 25 in 100 (chance) or more. 0.85
4. Chickens: over all their datasets together, the cyclic share is below 5 in 100. 0.65 (NO VERDICT under 20 complete triads)
5. The mean cyclic share of natural groups is higher than that of captive groups. 0.55 (a guess: sparser watching, larger
   groups; NO VERDICT with fewer than 10 groups of either kind)
6. Over the counted groups the cyclic share rises with the number of animals: the rank correlation is above 0. 0.70
7. All complete triads of the counted groups taken together: the cyclic share is below 5 in 100. 0.50 (the large groups weigh
   most here, and I expect them to be less straight)
8. At least 250 of the 367 groups are counted groups. 0.75
   Lines 1, 2, 3, 6 and 7: NO VERDICT if fewer than 20 groups are counted.

Eight lines, about four facts (how straight; chickens; what goes with crookedness; how much of the archive can be counted). Flat
forecasts beside mine: one half, and the mean of my odds.
