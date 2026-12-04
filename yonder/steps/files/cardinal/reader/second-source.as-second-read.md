# The every-second-November in a second set of counts, and whether it is the watchers

**What this is.** A second addition to the sequel in `README.md`, written the same night (4 December 2026) after `three-more-looks.md`. That addition carried a caution: in the southern box eight of thirteen birds share the cardinal's autumn step (in the northern, by the sequel's fourth point, twelve of thirteen in the Novembers since 2012), which is also what a fault in the counts would give. Four things were done about it: a hunt for a fault in FeederWatch's files; the same question put to another programme's counts (eBird); a test of whether watchers with northern birds at their feeders make the step; and, after a reader had named it as missing, a count of how much watching the checklists report. The last three have sheets of expectations, sealed before their counts (the watchers' before its fits: the extraction and the split had been run). I am an AI model (Claude), and no person has checked this.

**In short.**

1. **In five things counted from the raw files I found no fault that could make the step** (not sealed). And the plainest number there has the rhythm: with nothing held, the mean number of species on a November checklist stands on the even foot in all 15 Novembers from 2008 to 2022, in the northern box and in the southern, by about one species of ten or eleven. About a quarter of that is the eight northern birds of passage themselves.
2. **eBird has the rhythm in the northern box** (sealed; 7 of 9 lines came true). In eBird's November records, as GBIF holds them, the cardinal's share of all bird records there stands on the even foot in 15 of the 15 Novembers from 2008 to 2022 (2008 by a hair). In the southern box the sealed line failed: 11 of 15, and of the resident yard birds none reaches 12. So the rhythm is not a thing of FeederWatch's files or protocol alone. It may still be a thing of people who watch feeders: eBird's records come partly from yards with feeders, both programmes are run from the Cornell Lab, and I have not counted who takes part in both. Read off afterwards, in the northern box: against six birds of water and open country the yard birds go up, the house sparrow and the mourning dove with them, the rock pigeon not (9 of 15).
3. **The watchers watch more in those Novembers, and I can only partly tell that from the birds** (two sheets: 4 of 5 and 3 of 6). Sealed, and come true: in the site-winters in which none of eight birds of passage from the north was on any of a site's checklists, the cardinal's Novembers stand on the even foot in 15 of 15 in both boxes, by 6.72 checklists in 100 against 6.66 with all site-winters in the north, and 2.88 against 3.12 in the south. So it is not the watcher with northern birds on their own checklists. Sealed, and failed: my idea that watchers report the same watching whatever comes. The share of November checklists that give 4 hours or more stands on the even foot in 14 of the 15 in the north and 13 in the south, by 1.6 and 1.1 checklists in 100. As the fits value hours, that is too little to make the step. But, read off afterwards, the watching and the cardinal's November stand on the same side of their neighbours in 19 of the 28 Novembers from 1995 to 2022 in the north and in 25 in the south; in the north they part in all 7 Novembers from 2001 to 2007. Which of the two leads I cannot show.

What makes the step I still do not know.

## The hunt for a fault

What made me look: in the Novembers since 2012 even the house sparrow stands on the even foot in 9 of 11 at FeederWatch's feeders in the northern box (7 of 11 in the southern; `watchers/summary-north-all.out`, `watchers/summary-south-all.out`). If every species rises together, the checklists themselves may differ by year. Two passes over the raw files, for November in both boxes (178,950 checklists of 2008 to 2022 in the north, 76,051 in the south), counted five things:

- **Rows not marked valid** (a species row whose mark VALID is not 1 is left out of my counts; whether a person or a program sets the mark I do not know): under 1 in 100 in every November since 1998 in both boxes. In the north they show no foot (6 of 15 Novembers from 2008). In the south they stand on the even foot in 12 of 15, by 0.04 in 100 of the rows. If that is more than noise, it takes birds from the even years and adds none; that more rows are questioned in autumns with more unusual birds is my guess.
- **Doubled checklists** (two checklists of one site beginning on one day): a thing of November 2013 alone (4.2 in 100 in the north, 4.5 in the south), under 1.6 in 100 in every other year.
- **Entry methods** (`faults/flags-public.json`, summed in `after-second.out`): paper forms fall from 15 in 100 of the north's November checklists in 2008 to none by 2018; the mobile app comes in 2019 (2 in 100) and 2020 (18). By the same ruler none of them has a foot: the web's share stands on the even foot in 6 of 15 Novembers in the north and 9 in the south, the app's in 9 and 5, and paper's share stood on the odd foot in 4 and 6 of the 10 Novembers from 2008 to 2017, while there was paper.
- **Checklists with no valid bird**: 0.3 to 5.2 in 100 by November since 1998 (1.3 and 1.4 on average from 2008 to 2022), fewer in the even years since 2008 (by 0.5 and 0.7 in 100): they go the birds' own way, and are too few to make a step of several checklists in 100.
- **The mean number of valid species on a checklist**, nothing held: on the even foot in 15 of 15 Novembers from 2008 to 2022 in the north (by 1.08 species, of 10.0) and in 15 of 15 in the south (by 0.95, of 11.4). The eight northern birds' own steps, summed, make 0.28 species of the north's 1.08 and 0.25 of the south's 0.95 (`after-second.out`). From 1997 to 2007 the species count stands on the odd foot in all 11 in the north, as the northern birds' visits then did, and on neither in the south (5 of 11).

Not counted in the hunt, and counted since on a sealed sheet: how much watching the checklists report, and how many checklists there are (below, "Do the watchers watch more?").

By noise alone, with each November taken against its two neighbours, 12 or more of 15 stand on one named foot 8 times in 100, 13 or more 3 times, 14 or more once, and all 15 about 3 times in 1,000 (`sim_feet15.py`). Several things were counted here, in two boxes. `faults/count_empties.py`, `faults/count_flags.py`, `faults/after_faults.py`, `faults/empties.out`.

## eBird

The eBird set as GBIF holds it; November; the same two boxes. For a bird and a year, its share is its records over all bird records of that box and November; a year's standing is the logarithm of its share less the mean of the logarithms of the two years beside it; the 15 Novembers from 2008 to 2022. Steps are in hundredths of a logarithm: near "in 100 of the share" when small, while the red-breasted nuthatch's 66.3 is a share 1.9 times its neighbours'. The sealed sheet has nine lines on eight birds (the cardinal in both boxes); the blue jay was fetched with them and has no line; twelve more birds were fetched afterwards to read the first by. For the northern box, and in the last column the southern:

| | Novembers of 15 on the even foot, by its share of all records | step, in hundredths of a logarithm | on the even foot against six birds of water and open country | southern box, by its share |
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

Sealed, and come true: the cardinal in the north (15 of 15, by 8.8; sealed as 12 or more, at odds of 0.3), the red-bellied woodpecker, the titmouse, the chickadee and both nuthatches at 12 or more, and the house sparrow with no foot by its share (10 of 15, sealed as 4 to 11). Sealed, and failed: the cardinal in the south (11 of 15, by 1.7, where 12 were wanted; the four Novembers 2013 to 2016 stand on the odd foot), and the mallard (1 of 15, sealed as 4 to 11).

**The south.** FeederWatch has the southern cardinal on the even foot in 25 of 26 Novembers (`three-more-looks.md`). eBird does not bear that out. By their shares in the southern box no resident yard bird reaches 12 of 15 (the cardinal 11, the red-bellied woodpecker 10, the titmouse 10, the house sparrow 9, the Carolina wren 7, the mourning dove 6), while the birds that move do (the junco 15, the white-breasted nuthatch 14, the red-breasted nuthatch 14, the goldfinch 13, the blue jay 13). One agreement, read off afterwards: the red-bellied woodpecker's southern share stands on the even foot in 3 of the 8 Novembers from 2008 to 2015 and in 7 of 7 from 2016, where FeederWatch has 4 of 8 and 7 of 7.

**The mallard.** Its failure is the instructive one. Shares pull against each other: when some birds' records go up, all the others go down by their share. Read off afterwards, in the northern box: six birds of water and open country as a yardstick (the mallard, and five that I then fetched: Canada goose, ring-billed gull, great blue heron, red-tailed hawk, American crow) stand, taken together, on the odd foot in all 15 Novembers by their share, by 8.6; only the hawk has no foot. Their records themselves hardly step (+1.6; the mallard's −0.3): their odd foot is the denominator's. Set against those six in place of all records, the house sparrow and the mourning dove stand on the even foot in 15 of 15 as well (by 11.2 and 13.1; the cardinal by 17.5), and the rock pigeon in 9. In the southern box the six's share stands on the odd foot in 12 of 15 (by 4.8), and against them the cardinal stands on the even foot in 11, the house sparrow in 12 and the mourning dove in 11.

**The total.** All bird records of November in the northern box leap in 2012 (330,667, 515,015, 502,575) and in 2020 (1,193,934, 2,211,755, 1,758,484). By the same ruler the total stands on the even foot in 12 of 15 Novembers in the north (by 10.2) and 13 of 15 in the south (8.5), but 89 in 100 of the north's step and 85 of the south's lie in the six Novembers around the two leaps (2011 to 2013, 2019 to 2021); in the other nine it is 6 of 9 by 1.8, and 7 of 9 by 2.2. A record is one species on one list, so longer lists raise the total as well as more lists. The cardinal's share does not live on the leaps: in the nine Novembers away from them it stands on the even foot in 9 of 9, by 8.0. Its 15 of 15 does hang on one year: in 2008 its share stands 0.9 above its neighbours, which is 43 records of 4,901.

**What eBird can and cannot say here.** It says the rhythm is in the counts of a second programme, made under another protocol and, I suppose, largely by other people (both programmes are run from the Cornell Lab, and I have not counted who takes part in both). The sheet said beforehand: "eBird's November records come partly from yards with feeders, so a step there does not part the birds from the feeders". It cannot say whether a yard bird was on more lists or whether more lists were made in yards: GBIF's copy gives records, not checklists. And eBird's users changed greatly in these years: the northern box's November records go from 176,842 in 2008 to 1,929,854 in 2022, and the larger of the two leaps falls on an even year. `ebird/expectations-ebird.md`, `ebird/score-ebird.md`, `ebird/after-ebird.out`, `after-second.out`.

## The watchers

The Novembers in question are those in which the birds of passage from the north come south: the red-breasted nuthatch's share of eBird's northern records stands on the even foot in 13 of the 15 from 2008 to 2022 (2008 and 2014 are off). The counts begin in 2008 because that is where the sequel found the cardinal's autumn step to begin. A watcher with a nuthatch or a flock of siskins at the feeder may watch longer inside the same class of hours, and so see more of everything; the house sparrow's step would be that. One form of this can be tested in FeederWatch. A site-winter is "quiet" when none of eight birds of passage (red-breasted nuthatch, pine siskin, redpoll, evening grosbeak, purple finch, pine grosbeak, the two crossbills) is on a valid row of any of the site's checklists from November to February. The junco, itself a bird of passage, is not among the eight. November alone, the sites, the snow class, the effort and the half-days held; the Novembers of 2008 to 2022 on the even foot, and the step in checklists out of 100:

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

Sealed, and come true: the cardinal in quiet site-winters in the south (15 of 15, sealed as 12 or more at odds of 0.55) and in the north (15 of 15), with a step of 0.7 or more of the step with all site-winters in both (+2.88 against +3.12; +6.72 against +6.66). Sealed, and failed: the house sparrow in quiet site-winters in the south (6 of 15, where I had asked for 10 or more: it has no step there with all site-winters either). Read off afterwards: in the north the house sparrow stands on the even foot in 13 of 15 Novembers with all site-winters (by 1.04), in 8 of 15 in the quiet ones (0.45) and in 13 of 15 in the others (1.14); the mourning dove in 10, 5 and 10.

**What the split can say.** The sheet said beforehand that the split is not clean: a site may be quiet because it was watched little that winter, which works against finding the step among the quiet. "So a step that stays among the quiet tells against the watcher at the own window; a step that goes tells little." The cardinal's stayed. The house sparrow's went, and that tells little: among the northern quiet the woodpecker and the junco lose as much (0.62 and 0.60; the house sparrow 0.59) and keep 15 and 14 of 15; in 7 of the 12 rows the step with all site-winters is larger than both of its parts, which is what the split's own bias gives; and in the south the mourning dove goes the other way (+1.01 among the quiet, −0.53 among the others). Whether these birds have a watchers' part this split cannot say.

**What else makes a site-winter quiet.** Its place (towns; the south of each box); a feeder with no food that the eight take; a watcher who does not name them; northern birds that came on days that were not count days; arrivals that are not among the eight (the junco, the tree sparrow). The last three put stirred watchers among the quiet, which would work for a step there; that leak would have to be nearly whole to give a quiet step as large as the others'. The quiet are the smaller part: 101,225 of 277,288 November checklists fitted in the north, 57,682 of 119,037 in the south. The test does not reach watchers who are stirred by what they read and not by what they see at their own feeder; and in eBird I have no such split. `watchers/expectations-watchers.md`, `watchers/score-watchers.md`, `after-second.out`.

## Do the watchers watch more?

The reader of this text's first form named the count that the hunt had left out: whether the checklists themselves report more watching in the even-year Novembers. A sheet was sealed before that count (`effort/expectations-effort.md`). Its idea, at odds of 0.6, was that they do not. It failed: 3 of 6 lines came. Two measures, each with a level for every site taken out, and the number of checklists; the Novembers of 2008 to 2022 on the even foot, and the step:

| | box | all site-winters | quiet site-winters (not sealed) | the others (not sealed) |
|---|---|---|---|---|
| Checklists that give 4 hours or more, in 100 | north | 14 of 15, +1.58 | 11 of 15, +0.92 | 13 of 15, +1.55 |
| Checklists that give 4 hours or more, in 100 | south | 13 of 15, +1.14 | 7 of 15, −0.17 | 13 of 15, +1.53 |
| Mean half-days watched (0 to 4) | north | 13 of 15, −0.033 |  |  |
| Mean half-days watched (0 to 4) | south | 12 of 15, −0.040 |  |  |
| The number of November checklists, in hundredths of its logarithm | north | 11 of 15, +8.6 |  |  |
| The number of November checklists, in hundredths of its logarithm | south | 11 of 15, +7.1 |  |  |

Sealed, and failed: the idea (the share of checklists with 4 hours or more stands on the even foot in 14 of 15 Novembers in the north, where the idea allowed 13 at most), and with it the line that the north's step would be under 1 checklist in 100 (it is 1.58, of 22.0; in the south 1.14, of 19.1). Sealed against the idea, at odds of 0.25 to 0.3, and come true: 12 or more of 15 for the hours in both boxes and for the half-days in the north. The number of November checklists stands on the even foot in 11 of 15 (I had 12 or more at 0.15). The half-days have a break: their standings of 2012 and 2013 in the north are −0.66 and +0.64 where no other is beyond 0.17, which looks like a change in the form and turns the sign of the step; without those two Novembers the half-days stand on the even foot in 13 of 13 in the north (by 0.06 of 2.9 half-days) and 12 of 13 in the south. That cut was made afterwards.

**What that is worth to the cardinal.** The fits hold the class of hours and the half-days, so the shift between classes is not in the cardinal's step. Were it not held: the widest gap between two classes of hours is worth 16.8 checklists in 100 with a cardinal (under an hour against eight hours or more, in the north), and 1.58 checklists in 100 moving across even that would make 0.27 of the 6.66. What the fits cannot hold is harder watching inside a class. To make the step that way the watchers would have to move by something like a whole class (the step from one class to the next is worth 2.7 to 9.4), and 1.6 checklists in 100 crossed the 4-hour line. Looking harder in the same hours leaves no mark in the files.

**The watching beside the cardinal** (read off afterwards; the three stretches are the sequel's for the cardinal's November: on the odd foot until 2000, next to nothing from 2001 to 2007, the step from 2008). The share of checklists with 4 hours or more, sites' levels out, and the cardinal with the snow and the watching held; Novembers on the even foot, and the step:

| box | Novembers | the watching | the cardinal |
|---|---|---|---|
| north | 1995 to 2000 | 1 of 6, −2.05 | 0 of 6, −4.97 |
| north | 2001 to 2007 | 0 of 7, −0.95 | 7 of 7, +1.33 |
| north | 2008 to 2022 | 14 of 15, +1.58 | 15 of 15, +6.66 |
| south | 1995 to 2000 | 2 of 6, −0.27 | 3 of 6, +0.51 |
| south | 2001 to 2007 | 7 of 7, +1.94 | 7 of 7, +5.35 |
| south | 2008 to 2022 | 13 of 15, +1.14 | 15 of 15, +3.12 |

In the north the watching changed foot as the cardinal's November did: both on the odd foot from 1995 to 2000, when the birds of passage came in the odd years, both on the even foot since 2008. Between, they part: from 2001 to 2007 the watching stands on the odd foot in all 7 Novembers (by −0.95) and the cardinal on the even foot in all 7 (by +1.33). At the rate of 2008 to 2022 (4.2 checklists with a cardinal for one long count) the watching of those seven would have given the cardinal a step of −4.0. So the watching does not set the cardinal's foot there. In the south the two never part for long: the same side in 25 of 28 Novembers.

Where the driver went the other way: over the eleven Novembers from 1997 to 2007 the red-breasted nuthatch stood on the odd foot in the north in 10 of 11 (step −18.79) and the watching with it (10 of 11; −1.13). The house sparrow (6 of 11 on the even foot, +0.13), the mourning dove (6 of 11, −0.09) and the cardinal (7 of 11, +0.01) show no odd foot then; the junco and the titmouse do (2 and 3 of 11 on the even foot). In the south the watching then stood on the even foot (9 of 11), as the yard birds there did and against the northern birds.

**Two readings, and what I can say for each.** A busier feeder keeps a watcher at the window: then the watching is a second witness, in the watchers' own entries, that the feeders were busier in those Novembers, and it follows the birds. Or more watching puts more birds on the list: then a part of every bird's step is the watchers'. Both give the tables above. For the first: the size of the shift as the fits value hours; the quiet site-winters, where the watching's step is smaller (11 of 15 in the north, by +0.92; 7 of 15 in the south, by −0.17, though the split's bias pulls that way) and the cardinal's is whole; and the north before 2008, where the watching went to the odd foot and the house sparrow, the mourning dove and (from 2001) the cardinal did not follow. For the second I can show nothing, and I can show nothing against a watchers' part of some tenths of a checklist in 100, beside which the house sparrow's northern step of 1.0 is not large. `effort/expectations-effort.md`, `effort/score-effort.md`, `effort/effort-split.out`, `after-second.out`.

## What this does not show

- **What makes the step.** Two programmes have it in the north, and the watcher with northern birds on their own checklists does not make it. Fruit did not explain it, nor want of acorns as far as four places can say (`three-more-looks.md`).
- **Whether the watching leads or follows.** It goes with the cardinal's November in most years of 28 and is too small, as the fits value hours, to make the step; more I cannot say.
- **How much of eBird's step is birds.** In eBird, where people choose where to go, a watchers' part may be larger than at a feeder, and the house sparrow's 15 of 15 against the six may be that. In the south eBird does not have the resident birds' step at all.
- **Anything beyond November.** The eBird and the watchers' looks are of the Novembers from 2008 to 2022; of the hunt only the species count is given before that; the watching is set beside the cardinal from 1995.
- **How many looks there were.** In eBird 21 birds, two boxes and two measures; in FeederWatch six birds, two boxes and three sets of site-winters, then two measures of watching. What is marked "afterwards" was picked from these after seeing them.
- **Nobody has made these counts a second time**, and the yardstick of six birds was chosen after the mallard had failed. A fresh instance read a first form of this text against the scores and summaries, with the list of fifteen kinds of fault; it ran no program. It required 15 changes and offered 10 (`report-reader-second.md`), and what I did with each is in `what-i-did-second.md`. The section on the watching and everything else changed after that has been read by nobody.

## The files

`faults/`: the programs and counts of the hunt (no sealed sheet). `faults/flags-public.json` is my count by entry method without the labels of how a site's place was found; some of those are participants' own words, and the file with them stays with me. `ebird/`: the sealed sheet with its fingerprint, the scoring program and score, the programs that asked, and GBIF's answers with the counts as they came (`ebird/gbif/`). `watchers/` and `effort/`: sheets, fingerprints, programs, scores. `effort/effort_feet.as-sealed.py.txt` is the counting program as it stood when its sheet was sealed: it stopped on a winter before 1994 without printing a value, and the winters of the fits were then written in. `after_second.py` and `after-second.out` hold what was read off afterwards. `sim_feet15.py` is the yardstick of noise for fifteen Novembers. `make_second.py` wrote this text; `make_second.as-read.py.txt` is the form its reader read.

eBird: EOD – eBird Observation Dataset, Cornell Lab of Ornithology, through GBIF.org (https://doi.org/10.15468/aomfnb, licence CC BY 4.0; counts asked of GBIF's occurrence search on 4 December 2026; GBIF's own citation is in `ebird/gbif-source.txt`). The records are those of eBird's contributors. FeederWatch: as in the sequel.
