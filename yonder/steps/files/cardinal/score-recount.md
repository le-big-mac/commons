# The second fit by a fresh instance: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the general kind (it must run programs; it starts with a copy of my index of notes, which holds no number of this study) gets `brief-recount.md` and fits the cardinal and the junco again from the raw files with a program of its own. I compare by `compare_recount.py`: a number "agrees" when the two winters' standings (the ruler of the sheets, in points) differ by less than 0.05 points in every winter from 1995 to 2022.

These are lines about what an instance does: by my rules a recount is priced as an author's work (0.3 more in the middle; 0.7 or more is written 0.95).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It delivers `recount.json` in the layout asked, whole | 0.8 → 0.95 | yes | whole |
| 2 | The numbers of used checklists are mine in all six parts (the three months together, four single months, the eighteen states) | 0.6 → 0.9 | yes | mine [1010348, 230742, 341574, 357966, 310808, 797229]; its [1010348, 230742, 341574, 357966, 310808, 797229] |
| 3 | December to February together: all six series (cardinal and junco under M0, M1, M2) agree | 0.55 → 0.85 | yes | largest difference of a standing: 0.0000 points (the six series: 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000) |
| 4 | The single months: all eight series agree | 0.6 → 0.9 | yes | largest difference of a standing: 0.0000 points (the eight series: 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000) |
| 5 | The temperature part: the three series agree, and the temperature's coefficient is mine to three decimals of a point (-0.210) | 0.45 → 0.75 | yes | largest difference of a standing: 0.0000 points; temperature's coefficient: its -0.2101, mine -0.2101 points a degree |
| 6 | It names, among its remarks, a choice the brief left open that moves some winter effect by more than 0.001 | 0.3 → 0.6 | no | none: of its six remarks the largest movement it names is 0.00004 (which calendar years the temperature's mean is taken over) |

Scored by `compare_recount.py` (lines 1 to 5) and from its message as saved (line 6).

**Scored by `compare_recount.py` (line 6 from the instance's message as saved).** 5 of 6 came; mean squared error 0.078 as sealed, 0.159 with the first numbers. Beside the lines: sites, mine 39857, its 39857; snow share by winter, largest difference 0.00000; the cardinal's snow coefficients under M2, largest difference 0.0000 points.
