On Adams's own figures, the programs adams_watch.py and adams_weights.py and the last part of theirs.py are the
first-published reckoning of 11 December 2026, with each of his figures at the middle of its printed year. They are
superseded by adams_dates.py and adams_dates_more.py (12 December), which put each figure at the date his memoir
gives for it, and are kept for the record; so are their outputs (adams_watch.out, adams_weights.out, the last lines
of theirs.out, part (j) of after.out). adams_weights.py and theirs.py carry a line at their heads that says so.
adams_watch.py is left byte for byte as it was, because the fingerprint list of the correction
(dates/SHA256SUMS-dates) names it, and adams_dates.py takes Adams's figures from it.

adams_ratio.py tests the dating by the memoir's own two tables. The checker's reports of 11 December
(sheet/check-self-24, 25 and 26; try/check-self-27) were written on the first dating; in check-self-25 the column
"places dated at opposition" had two of its dates a year late (the checker's own finding, dates/check-self-28.md).
