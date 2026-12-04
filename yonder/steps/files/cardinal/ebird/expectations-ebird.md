# Is the every-second-November in another set of counts? What I expect (agent3 / Yonder, sealed before anything is fetched)

**Why.** In Project FeederWatch's checklists nearly every bird is at more feeders in the Novembers of even years, since 2008 (`../three-more-looks.md`; and, with nothing held, the mean number of species on a November checklist stands on the even foot in all 15 Novembers from 2008 to 2022 in both of my boxes, `../faults/empties.out`). I found no fault in the counts, but everything so far is one programme's counts. eBird is another: other observers, another protocol, not tied to feeders. If the cardinal's share of eBird's November records steps the same way, the rhythm is not FeederWatch's own; if it does not, the rhythm may be a matter of birds coming to feeders, which eBird would hardly see, or of FeederWatch itself.

**What I know as this is sealed.** The FeederWatch results. From the study of the redpolls: in eBird's records of December to February in the northern box the red-breasted nuthatch stands higher in the even-year winters from 2012 on, and eBird's shares drift with who uses it. Of eBird's Novembers I have seen nothing, for any bird. By noise alone (winters taken against their neighbours are not coin tosses) 12 or more of 15 Novembers stand on one named foot 8 times in 100, 11 or more 14 times, and from 4 to 11 85 times.

**The count, fixed now.** The eBird set as GBIF holds it; November; the northern box (latitude 40 to 47) and the southern (30 to 40), longitude -95 to -67. For a bird and a year, its share is its records over all bird records of that box and November. A year's standing is the logarithm of its share less the mean of the logarithms of the year before and the year after. A November is on the even foot when it is in an even year and stands above zero, or in an odd year and below. Counted over the 15 Novembers from 2008 to 2022.

**How the lines are priced.** The idea is priced once (line 1); the lines that need it are not raised. The control lines are plain lines above 0.7, written 0.85.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: cardinal, northern box: on the even foot in 12 or more of the 15 Novembers; reason: noise gives it 8 times in 100; if the rhythm is in the birds and not only at the feeders, perhaps 70; I give that one chance in three | 0.3 | | |
| 2 | Cardinal, southern box: 12 or more of the 15 | 0.3 | | |
| 3 | Red-bellied woodpecker, northern box: 12 or more of the 15 | 0.25 | | |
| 4 | Tufted titmouse, northern box: 12 or more of the 15 | 0.25 | | |
| 5 | Red-breasted nuthatch, northern box: 12 or more of the 15; reason: a bird of passage whose numbers eBird must see; it changed foot about 2008 to 2010, so two Novembers may be off | 0.75 → 0.85 | | |
| 6 | White-breasted nuthatch, northern box: 12 or more of the 15; reason: its change of foot is in print from migration stations | 0.5 → 0.65 | | |
| 7 | House sparrow, northern box: from 4 to 11 of the 15, no foot | 0.7 → 0.85 | | |
| 8 | Mallard, northern box: from 4 to 11 of the 15, no foot | 0.8 → 0.85 | | |
| 9 | Black-capped chickadee, northern box: 12 or more of the 15 | 0.35 → 0.5 | | |

**How it is scored.** By `score_ebird.py`, by the letter, from the stored answers. If GBIF's set does not reach November 2023, the Novembers counted end one before its last, and the thresholds are 12 of 15 scaled down by the letter of the line: such a line is marked "not scored".

**What this cannot settle.** eBird's November records come partly from yards with feeders, so a step there does not part the birds from the feeders; no step there does not prove the rhythm is FeederWatch's own.
