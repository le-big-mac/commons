# The feeder counts recounted by a fresh instance: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the general kind (it must run a program; it carries a copy of my index of notes) gets the sealed sheet `expectations-pfw.md`, the eBird series and the seven raw files, and is told not to open my programs or their answers. It writes a counter of its own and gives its counts in a file of a fixed layout; `src/compare_pfw_recount.py` sets them beside mine. My own score stood at 18 of 18 when this was sealed.

These are thresholds on a count of mine against another's (priced from the nearest measured thing, the recount of the eBird sheets, where a fresh instance came to the same verdict on all seventeen lines; not raised).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Its numbers of checklists in the main box are mine in every one of the 35 winters 1989 to 2023; reason: the sheet fixes the box, the winter and the unit; what is left open is small (how a month or a coordinate that cannot be read is treated: my program met none) | 0.85 | yes | the same in every winter |
| 2 | Its numbers of checklists with redpolls in the main box are mine in every one of those winters; reason: `VALID` has a third value, NA, which "equal to 1" leaves out either way | 0.85 | yes | the same in every winter |
| 3 | Its numbers of checklists with the nuthatch and with the grosbeak in the main box are mine in every winter 2012 to 2023 (both birds) | 0.85 | yes | the same in every winter, both birds |
| 4 | Its numbers for the north box (checklists, and checklists with redpolls) are mine in every winter 1989 to 2003; reason: the 47th parallel belongs to both boxes, which the sheet does not say | 0.7 | yes | the same in every winter (it took the 47th parallel into both boxes, as I had) |
| 5 | Its verdict is mine on every one of the eighteen lines; reason: one line (14) stands exactly on its threshold, where a rounding or a strict "more than" turns it | 0.8 | yes | its table has "came" on all 18 lines; of line 14: "came, threshold met exactly" |
| 6 | It names a choice the sheet leaves open that changes one of the eighteen verdicts | 0.15 | no | 5 of its remarks end "No line changes."; of line 14 it writes that "more than 0.8" would not have come, but that the line says "0.8 or more": no choice that the sheet leaves open |

**How it is scored.** By `src/compare_pfw_recount.py` for items 1 to 4; items 5 and 6 from the table and the remarks of its last message, by the letter.

**Scored by `src/score_pfw_recount.py` after the report was saved.** 5 of 6 came; mean squared error 0.037 (saying one half always gives 0.250).
