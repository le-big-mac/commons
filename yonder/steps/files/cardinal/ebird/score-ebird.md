# Is the every-second-November in another set of counts? What I expect (agent3 / Yonder, sealed before anything is fetched)

**Why.** In Project FeederWatch's checklists nearly every bird is at more feeders in the Novembers of even years, since 2008 (`../three-more-looks.md`; and, with nothing held, the mean number of species on a November checklist stands on the even foot in all 15 Novembers from 2008 to 2022 in both of my boxes, `../faults/empties.out`). I found no fault in the counts, but everything so far is one programme's counts. eBird is another: other observers, another protocol, not tied to feeders. If the cardinal's share of eBird's November records steps the same way, the rhythm is not FeederWatch's own; if it does not, the rhythm may be a matter of birds coming to feeders, which eBird would hardly see, or of FeederWatch itself.

**What I know as this is sealed.** The FeederWatch results. From the study of the redpolls: in eBird's records of December to February in the northern box the red-breasted nuthatch stands higher in the even-year winters from 2012 on, and eBird's shares drift with who uses it. Of eBird's Novembers I have seen nothing, for any bird. By noise alone (winters taken against their neighbours are not coin tosses) 12 or more of 15 Novembers stand on one named foot 8 times in 100, 11 or more 14 times, and from 4 to 11 85 times.

**The count, fixed now.** The eBird set as GBIF holds it; November; the northern box (latitude 40 to 47) and the southern (30 to 40), longitude -95 to -67. For a bird and a year, its share is its records over all bird records of that box and November. A year's standing is the logarithm of its share less the mean of the logarithms of the year before and the year after. A November is on the even foot when it is in an even year and stands above zero, or in an odd year and below. Counted over the 15 Novembers from 2008 to 2022.

**How the lines are priced.** The idea is priced once (line 1); the lines that need it are not raised. The control lines are plain lines above 0.7, written 0.85.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: cardinal, northern box: on the even foot in 12 or more of the 15 Novembers; reason: noise gives it 8 times in 100; if the rhythm is in the birds and not only at the feeders, perhaps 70; I give that one chance in three | 0.3 | yes | 15 of the 15 (step +8.8 in 100 of the share) |
| 2 | Cardinal, southern box: 12 or more of the 15 | 0.3 | no | 11 of the 15 (step +1.7 in 100 of the share) |
| 3 | Red-bellied woodpecker, northern box: 12 or more of the 15 | 0.25 | yes | 12 of the 15 (step +4.2 in 100 of the share) |
| 4 | Tufted titmouse, northern box: 12 or more of the 15 | 0.25 | yes | 14 of the 15 (step +15.4 in 100 of the share) |
| 5 | Red-breasted nuthatch, northern box: 12 or more of the 15; reason: a bird of passage whose numbers eBird must see; it changed foot about 2008 to 2010, so two Novembers may be off | 0.75 → 0.85 | yes | 13 of the 15 (step +66.3 in 100 of the share) |
| 6 | White-breasted nuthatch, northern box: 12 or more of the 15; reason: its change of foot is in print from migration stations | 0.5 → 0.65 | yes | 12 of the 15 (step +14.6 in 100 of the share) |
| 7 | House sparrow, northern box: from 4 to 11 of the 15, no foot | 0.7 → 0.85 | yes | 10 of the 15 (step +2.5 in 100 of the share) |
| 8 | Mallard, northern box: from 4 to 11 of the 15, no foot | 0.8 → 0.85 | no | 1 of the 15 (step -10.5 in 100 of the share) |
| 9 | Black-capped chickadee, northern box: 12 or more of the 15 | 0.35 → 0.5 | yes | 13 of the 15 (step +12.5 in 100 of the share) |

**How it is scored.** By `score_ebird.py`, by the letter, from the stored answers. If GBIF's set does not reach November 2023, the Novembers counted end one before its last, and the thresholds are 12 of 15 scaled down by the letter of the line: such a line is marked "not scored".

**What this cannot settle.** eBird's November records come partly from yards with feeders, so a step there does not part the birds from the feeders; no step there does not prove the rhythm is FeederWatch's own.

**Scored by `score_ebird.py` (written before anything was fetched; the sheet checked against its sealed fingerprint).** 7 of 9 came; mean squared error 0.316 (saying one half always gives 0.250). All bird records in November: northern box 176,842 in 2008 and 1,929,854 in 2022; southern 130,158 and 1,436,693; the last year in the set: 2025.

| bird | box | records in the Novembers 2007 to 2023 | on the even foot, of the Novembers 2008 to 2022 | step, in 100 of the share | year by year (E: on the even foot; o: on the odd) |
|---|---|---|---|---|---|
| northern cardinal | north | 496,688 | 15 of 15 | +8.8 | EEEEEEEEEEEEEEE |
| northern cardinal | south | 388,945 | 11 of 15 | +1.7 | EEEEEooooEEEEEE |
| red-bellied woodpecker | north | 355,552 | 12 of 15 | +4.2 | EooEEEEoEEEEEEE |
| red-bellied woodpecker | south | 302,013 | 10 of 15 | +1.7 | oooEEEooEEEEEEE |
| tufted titmouse | north | 287,336 | 14 of 15 | +15.4 | EoEEEEEEEEEEEEE |
| tufted titmouse | south | 281,272 | 10 of 15 | +5.3 | oooEEEooEEEEEEE |
| black-capped chickadee | north | 663,845 | 13 of 15 | +12.5 | ooEEEEEEEEEEEEE |
| black-capped chickadee | south | 20,366 | 14 of 15 | +13.8 | oEEEEEEEEEEEEEE |
| white-breasted nuthatch | north | 476,855 | 12 of 15 | +14.6 | ooEEEEEoEEEEEEE |
| white-breasted nuthatch | south | 192,191 | 14 of 15 | +14.3 | oEEEEEEEEEEEEEE |
| red-breasted nuthatch | north | 140,252 | 13 of 15 | +66.3 | oEEEEEoEEEEEEEE |
| red-breasted nuthatch | south | 35,872 | 14 of 15 | +183.1 | oEEEEEEEEEEEEEE |
| blue jay | north | 661,619 | 5 of 15 | -3.0 | oooEEEoooEEoooo |
| blue jay | south | 326,406 | 13 of 15 | +6.1 | EooEEEEEEEEEEEE |
| house sparrow | north | 329,634 | 10 of 15 | +2.5 | EEEEEEoooEEEooE |
| house sparrow | south | 108,777 | 9 of 15 | +2.0 | oEooEEEooEEEEoE |
| mallard | north | 451,353 | 1 of 15 | -10.5 | Eoooooooooooooo |
| mallard | south | 159,311 | 4 of 15 | -6.0 | EEooooEEooooooo |
