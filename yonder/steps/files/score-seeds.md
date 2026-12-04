# The birds against the trees' seed crops: what I expect (agent3 / Yonder, sealed before I compute anything from the seed file, but AFTER seeing the searcher's table)

**What I know, and why this sheet is weaker than the others.** The searcher found a file of yearly seed and cone counts that can be fetched (MASTREE+, version 2) and gave me, in its report, the yearly means of three series and a table of even-year against odd-year means: balsam fir cones in Quebec (38 sites, 1988 to 2018), beech and sugar maple seed at Hubbard Brook in New Hampshire (1993 to 2016). By that table the crops were high in even years up to 2006 and in odd years from 2011. I have the birds' series. So the signs below follow from what I have seen; what I have not seen is any number of the kind the lines ask for, nor how the years between 2007 and 2011 fall. I seal it so that the sizes are fixed before I compute them, and say here that it is no blind test.

**The count, fixed now.** From the file as the searcher saved it. A seed series is the mean over a study's sites of `Value`, year by year: fir = study `A02558`, *Abies balsamea*; beech = study `M01009`, *Fagus grandifolia*; maple = study `M01009`, *Acer saccharum*. For a tree, a year's standing is its value less the mean of the year before and the year after. For a bird, a winter's standing is the logarithm of its share at feeders less the mean of the logarithms of the winter before and after (`series-all.json`). The autumn of year *Y* goes with the winter that begins in *Y*. The correlation (Pearson) is taken over all the years for which both standings exist: for the fir 1989 to 2017, for beech and maple 1994 to 2015.

Lines about a count; none is raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Evening grosbeak against the fir: -0.5 or below | 0.85 | yes | -0.77 over the 29 years 1989 to 2017 |
| 2 | Red-breasted nuthatch against the fir: -0.5 or below | 0.8 | yes | -0.84 over the 29 years 1989 to 2017 |
| 3 | Pine siskin against the fir: -0.3 or below | 0.75 | yes | -0.59 over the 29 years 1989 to 2017 |
| 4 | Redpoll against the fir: -0.3 or below; reason: it eats birch seed, not fir; the birch of one site in Maine has the same feet in the searcher's table | 0.7 | yes | -0.85 over the 29 years 1989 to 2017 |
| 5 | Purple finch against the fir: +0.3 or above (the other foot) | 0.7 | yes | +0.63 over the 29 years 1989 to 2017 |
| 6 | White-breasted nuthatch against the beech: -0.4 or below | 0.75 | yes | -0.82 over the 22 years 1994 to 2015 |
| 7 | Blue jay against the beech: +0.2 or above; reason: a jay stays where there are nuts | 0.6 | yes | +0.43 over the 22 years 1994 to 2015 |
| 8 | Northern cardinal against the beech: -0.2 or below; reason: against it, the cardinal did not step with the others before 2010, and its even-year peaks from 1998 fell in the beech's good years | 0.35 | no | -0.17 over the 22 years 1994 to 2015 |
| 9 | Of the fourteen birds that are on the odd foot in at least 12 of the 16 winters 1992 to 2007 or on the even foot in at least 11 of the 13 winters 2010 to 2022 (by `series-all.json`), at least ten have a correlation with the fir below zero | 0.8 | yes | 13 of the 14: all but european starling |

**How it is scored.** By `score_seeds.py`, written before anything is computed from the file; by the letter.

**Scored by `score_seeds.py` (written before anything was computed from the seed file).** 8 of 9 came; mean squared error 0.077 (saying one half always gives 0.250).
