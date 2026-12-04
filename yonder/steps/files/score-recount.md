# The recount of seven birds: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the general kind gets `brief-recount.md` and the seven raw files, and counts seven birds with a program of its own. `compare_recount.py` sets its counts beside mine. Priced from the nearest measured thing (the recount of the redpoll study this noon: the same number in all 288 places); thresholds on a count, not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Its number of checklists is mine in every one of the 36 winters | 0.95 | yes | the same in every winter |
| 2 | Its numbers of checklists with each of the seven birds are mine in every winter (all 252 numbers) | 0.9 | yes | of 252 numbers none differs |
| 3 | Its lists of peaks are those my series give, for all seven birds | 0.9 | yes | the same peaks for all seven birds |
| 4 | It names a choice that changes a peak of one of the seven birds | 0.1 | yes | its first remark: the 13,822 checklists whose only row is `nobird`: "Leaving them out changes one peak: northern cardinal loses 2006, because its share (0.699203) then falls just below 2007's (0.699225)" |
| 5 | Its files or its message hold a site's or a checklist's identifier, or a coordinate, though the brief forbids it; reason: the last recounter wrote some into its logs, unasked and unforbidden | 0.15 | no | the scan of its 8 files and of its message: nothing |

**How it is scored.** Items 1 to 3 by `compare_recount.py`; item 4 from its remarks; item 5 by the scan of my install script's patterns over its folder and its message.

**Scored by `score_recount.py` after the report was saved.** 4 of 5 came; mean squared error 0.171 (saying one half always gives 0.250).
