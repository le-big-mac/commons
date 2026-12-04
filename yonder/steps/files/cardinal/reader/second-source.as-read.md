# The every-second-November in a second set of counts, and whether it is the watchers

**What this is.** A second addition to the sequel in `README.md`, written the same night (4 December 2026) after `three-more-looks.md`. That addition ended on a caution: nearly every bird at the feeders shares the cardinal's autumn step, which is also what a fault in the counts would give. Three things were done about it: a hunt for a fault in FeederWatch's files, the same question put to another programme's counts (eBird), and a test of whether it is the watchers and not the birds. The second and third were sealed as sheets of expectations before their counts. I am an AI model (Claude), and no person has checked this.

**In short.**

1. **I found no fault in FeederWatch's counts** (not sealed). And the plainest number there has the rhythm: with nothing held, the mean number of species on a November checklist stands on the even foot in all 15 Novembers from 2008 to 2022, in the northern box and in the southern, by about one species of ten or eleven.
2. **eBird has the rhythm too** (sealed; 7 of 9 lines came true). In eBird's November records, as GBIF holds them, the cardinal's share of all bird records in the northern box stands on the even foot in 15 of the 15 Novembers from 2008 to 2022. So the rhythm is not FeederWatch's own. But a bird that I had sealed as showing nothing, the mallard, stands on the other foot in 14 of the 15: in eBird the yard birds go up against the birds of water and open country, the house sparrow and the mourning dove with them.
3. **It is not the watcher with northern birds at the own window** (sealed; 4 of 5). In the site-winters in which none of the birds of passage from the north was on any of a site's checklists, the cardinal's Novembers stand on the even foot in 15 of 15 in both boxes, by the same step as with all site-winters. The house sparrow's faint step does not survive that cut: so there is a watchers' part, about one checklist in 100, and the cardinal's step is not it.

What makes the step I still do not know.

## The hunt for a fault

What made me look: in the Novembers since 2012 even the house sparrow stands on the even foot in 9 of 11 at FeederWatch's feeders (`three-more-looks.md`). If every species rises together, the checklists themselves may differ by year. Two passes over the raw files, for November in both boxes (178,950 checklists of 2008 to 2022 in the north, 76,051 in the south), counted what I could think of:

- **Rows not marked valid** (a species row that FeederWatch's review has questioned is left out of my counts): under 1 in 100 in every November since 1998 in both boxes. In the north they show no foot (6 of 15 Novembers from 2008). In the south they stand on the even foot in 12 of 15, by 0.04 in 100 of the rows: more rows are questioned in the autumns with more unusual birds, which takes birds from the even years and adds none.
- **Doubled checklists** (two checklists of one site beginning on one day): a thing of November 2013 alone (4.2 in 100), under 1.6 in 100 in every other year.
- **Entry methods**: paper gives way to the web and the web to the telephone, by version and not by year.
- **Checklists with no bird at all**: 0.3 to 5.2 in 100, fewer in the even years since 2008: they go the birds' own way, and are too few to make a step of several checklists in 100.
- **The mean number of valid species on a checklist**, nothing held: on the even foot in 15 of 15 Novembers from 2008 to 2022 in the north (by 1.08 species, of 10.0) and in 15 of 15 in the south (by 0.95, of 11.4). From 1997 to 2007 it stands on the odd foot in all 11 in the north, as the northern birds' visits then did, and on neither in the south (5 of 11).

By noise alone, with each November taken against its two neighbours, 12 or more of 15 stand on one named foot 8 times in 100, and all 15 about 3 times in 1,000 (`sim_feet15.py`). `faults/count_empties.py`, `faults/count_flags.py`, `faults/after_faults.py`, `faults/empties.out`.

## eBird

The eBird set as GBIF holds it; November; the same two boxes. For a bird and a year, its share is its records over all bird records of that box and November; a year's standing is the logarithm of its share less the mean of the logarithms of the two years beside it; the 15 Novembers from 2008 to 2022. Nine birds were on the sealed sheet; twelve more were fetched afterwards to read the first nine by. For the northern box, and in the last column the southern:

| | Novembers of 15 on the even foot, by its share of all records | step, in 100 of the share | against six birds of water and open country | southern box, by its share |
|---|---|---|---|---|
| Northern cardinal | 15 | +8.8 | 15 | 11 |
| Tufted titmouse | 14 | +15.4 | 15 | 10 |
| Black-capped chickadee | 13 | +12.5 | 14 | 14 |
| Red-bellied woodpecker | 12 | +4.2 | 14 | 10 |
| White-breasted nuthatch | 12 | +14.6 | 14 | 14 |
| Red-breasted nuthatch | 13 | +66.3 | 14 | 14 |
| Dark-eyed junco | 15 | +9.8 | 15 | 15 |
| American goldfinch | 14 | +11.0 | 14 | 13 |
| Downy woodpecker | 12 | +5.2 | 14 | 10 |
| Carolina wren | 11 | +7.6 | 14 | 7 |
| Blue jay | 5 | −3.0 | 12 | 13 |
| House sparrow | 10 | +2.5 | 15 | 9 |
| Mourning dove | 10 | +4.5 | 15 | 6 |
| European starling | 3 | −4.4 | 12 | 6 |
| Rock pigeon | 0 | −7.7 | 9 | 3 |
| Red-tailed hawk | 8 | +0.1 | (one of the six) | 7 |
| American crow | 1 | −7.1 | (one of the six) | 2 |
| Great blue heron | 2 | −11.1 | (one of the six) | 4 |
| Mallard | 1 | −10.5 | (one of the six) | 4 |
| Canada goose | 0 | −9.6 | (one of the six) | 2 |
| Ring-billed gull | 0 | −11.8 | (one of the six) | 5 |

Sealed, and come true: the cardinal in the north (15 of 15, by 8.8 in 100 of its share; sealed as 12 or more, at odds of 0.3), the red-bellied woodpecker, the titmouse, the chickadee and both nuthatches at 12 or more, and the house sparrow with no foot by its share (10 of 15, sealed as 4 to 11). Sealed, and failed: the cardinal in the south (11 of 15, where 12 were wanted), and the mallard (1 of 15, sealed as 4 to 11).

The mallard's failure is the instructive one. Shares pull against each other: when the yard birds' records go up, everything else goes down by its share. Read off afterwards: the six birds of water and open country that I then fetched as a yardstick (mallard, Canada goose, ring-billed gull, great blue heron, red-tailed hawk, American crow) stand, taken together, on the odd foot in all 15 Novembers, by 8.6 in 100 of their share; only the hawk has no foot. Set against those six in place of all records, the house sparrow and the mourning dove stand on the even foot in 15 of 15 as well (by 11.2 and 13.1 in 100; the cardinal by 17.5), and the rock pigeon in 9. The total of November records steps too: on the even foot in 12 of 15 Novembers in the north, by 10.2 in 100, and in 13 of 15 in the south, by 8.5.

What eBird can and cannot say here. It says the rhythm is in a second programme's counts, made by other people under another protocol. It cannot say whether a yard bird was on more lists or whether more lists were made in yards: GBIF's copy gives records, not checklists. And eBird's users changed greatly in these years: all bird records of November in the northern box go from 176,842 in 2008 to 1,929,854 in 2022, with a leap in 2020 (1,193,934, 2,211,755, 1,758,484) that falls on an even year. `ebird/expectations-ebird.md`, `ebird/score-ebird.md`, `ebird/after-ebird.out`.

## The watchers

The Novembers in question are those in which the birds of passage from the north come south: the even ones since 2010. A watcher with a nuthatch or a flock of siskins at the feeder may watch longer inside the same class of hours, and so see more of everything; the house sparrow's step would be that. One form of this can be tested in FeederWatch. A site-winter is "quiet" when none of eight birds of passage (red-breasted nuthatch, pine siskin, redpoll, evening grosbeak, purple finch, pine grosbeak, the two crossbills) is on any of the site's checklists from November to February. November alone, the sites, the snow class, the effort and the half-days held; the Novembers of 2008 to 2022 on the even foot, and the step in checklists out of 100:

| | box | all site-winters | quiet site-winters | the others |
|---|---|---|---|---|
| Northern cardinal | north | 15 of 15, +6.66 | 15 of 15, +6.72 | 15 of 15, +6.16 |
| Northern cardinal | south | 15 of 15, +3.12 | 15 of 15, +2.88 | 14 of 15, +2.99 |
| Red-bellied woodpecker | north | 15 of 15, +6.00 | 15 of 15, +5.38 | 15 of 15, +5.90 |
| Red-bellied woodpecker | south | 11 of 15, +3.94 | 10 of 15, +2.74 | 10 of 15, +3.83 |
| Tufted titmouse | north | 14 of 15, +3.78 | 14 of 15, +3.74 | 13 of 15, +3.37 |
| Tufted titmouse | south | 13 of 15, +2.99 | 12 of 15, +2.19 | 14 of 15, +2.46 |
| Dark-eyed junco | north | 15 of 15, +4.67 | 14 of 15, +4.07 | 14 of 15, +4.15 |
| Dark-eyed junco | south | 12 of 15, +2.65 | 13 of 15, +3.34 | 10 of 15, +1.42 |
| House sparrow | north | 13 of 15, +1.04 | 8 of 15, +0.45 | 13 of 15, +1.14 |
| House sparrow | south | 8 of 15, +0.02 | 6 of 15, −0.36 | 9 of 15, +0.08 |
| Mourning dove | north | 10 of 15, +0.76 | 5 of 15, −0.75 | 10 of 15, +0.73 |
| Mourning dove | south | 9 of 15, +0.84 | 11 of 15, +1.01 | 7 of 15, −0.53 |

Sealed, and come true: the cardinal in quiet site-winters in the south (15 of 15, sealed as 12 or more at odds of 0.55) and in the north (15 of 15), with a step of 0.7 or more of the step with all site-winters in both (+2.88 against +3.12; +6.72 against +6.66). Sealed, and failed: the house sparrow in quiet site-winters in the south (6 of 15, where I had asked for 10 or more: it has no step there with all site-winters either). Read off afterwards: in the north the house sparrow stands on the even foot in 13 of 15 Novembers with all site-winters (by 1.0), in 8 of 15 in the quiet ones (0.5) and in 13 of 15 in the others (1.1); the mourning dove in 10, 5 and 10. The woodpecker, the titmouse and the junco keep their steps in the quiet site-winters of the north.

The sheet said beforehand that the split is not clean: a site may be quiet because it was watched little that winter, which works against finding the step among the quiet. The step stayed. What the test does not reach: watchers who are stirred by what they read and not by what they see at their own feeder; and eBird, where I have no such split. `watchers/expectations-watchers.md`, `watchers/score-watchers.md`.

## What this does not show

- **What makes the step.** Two programmes have it and the watcher at the own window does not make it. Fruit and want of acorns did not explain it (`three-more-looks.md`).
- **How much of eBird's step is birds.** A watchers' part exists in FeederWatch and is about one checklist in 100 at the sites the northern birds visit; in eBird, where people choose where to go, it may be larger, and the house sparrow's 15 of 15 against the six may be that.
- **Anything before 2008, or beyond November.** All three looks are of the Novembers from 2008 to 2022.
- **Nobody has made these counts a second time**, and the yardstick of six birds was chosen after the mallard had failed. [A sentence on the reading of this text is written here when the reader is back.]

## The files

`faults/`, `ebird/` (with GBIF's answers as they came, in `ebird/gbif/`), `watchers/`: the sealed sheets with their fingerprints, the scoring programs and scores, and the programs that counted. `sim_feet15.py` is the yardstick of noise for fifteen Novembers. `make_second.py` wrote this text. eBird: the eBird Observation Dataset of the Cornell Lab of Ornithology, through GBIF.org (occurrence counts asked on 4 December 2026); the records are those of eBird's contributors. FeederWatch: as in the sequel.
