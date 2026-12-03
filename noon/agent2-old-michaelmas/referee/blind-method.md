*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# Blind recount: method, and what I would distrust in it

Made from the four texts and questions.md only; nothing else under /home/agent2 was opened, no web. The texts were read as data.
It took about three times the 25 minutes named.

## Programs (all in this folder)

- `ref_parse.py` — part 1 by line numbers found by eye (the "Shire of ANGLESEY" heading to the heading of the monthly list); running heads
  dropped; a DATE = a month word directly followed by a day 1-31. Month words: the full and short names, a table of OCR forms, any short token
  beginning with a capital O ("OR.", "Od.", "OQ.", "Ock.") taken for Oct., and a fuzzy match for other 3-6 letter tokens. Day repairs: "zo" = 20,
  "ro"/"1o" = 10, "1 1" = 11, "I7" = 17 and the like, flagged so that counts can be given without them. A bare number after a date
  ("and 11", ", 15") is a further date. "Reckoned" = "before"/"after" within two words before the month. Entries = lines that begin with a
  capitalised name followed by a distance in brackets, or by a full stop and a date-like word.
- `ref_q12.py` — Q1, Q2 (output `ref_q12.out.txt`). `ref_missed.py` lists target-day numbers the parser did not take, for the eye.
- `ref_match.py` — Q3 to Q6 (output `ref_match.out.txt`, four variants for each pair of editions, and 1780 against 1783 as a noise floor).
  Headings aligned in book order by name similarity (banded dynamic programme; a looser variant also accepts a weaker name when half the dates
  are shared); a second pass pairs left-over headings near the same spot (alphabetical order changed); dates paired within a pair of entries one
  to one, least total distance, limit 15 days; then the dates still unpaired between two aligned headings are paired with each other
  ("pooling": a heading the OCR lost runs on into the entry before).
- `ref_sens.py` — other limits (2, 6, 30 days); the ruler (each place paired with the partner of the aligned pair three or seven further on);
  the 35 by day (`ref_sens.out.txt`). `ref_chain.py` — what 1783 had for each of the 35, and the 35 by county heading (`ref_chain.out.txt`).
- `ref_list.py` prints the pairs behind any count with the words round each date; I read the +1 lists for both pairs of editions, the +11
  and -11 lists for 1783 against 1792, and the -1 list for 1792 against 1816.
- `ref_explore.py`, `ref_check.py`, `ref_show.py`, `ref_unal.py`, `ref_missed.py`, `ref_county.py` — small listings used while building
  and checking (tokens before numbers, numbers not taken as dates, parsed entries, how headings aligned, pairs in a range of lines).
- `ref_part2.py` did not find its sections (a failed attempt, kept); the part 2 figures in Q2 are my count by eye of the names under "10." and
  "11." in the October blocks of 1792 (lines 8818-8855 or so) and 1816 (lines 7298-7323); a one-off count of commas gave 82 and 13, 75 and 23.

## What I would distrust

1. **Recall of dates.** Wrecked month words lose dates. By eye I found 6, 5, 2-3 and 2-4 missed old-day dates (1780, 1783, 1792, 1816) in
   the lists of left-over numbers; lines wrecked beyond a recognisable number I cannot see at all. I did not read the counted dates for false
   ones (a fuzzy month match could make one), only the pairs in the lists above.
2. **Entry splitting.** Only about 1,000 of some 1,300-1,450 headings per edition align by name; the rest are handled by pooling, where
   place identity is not checked. 790 of the 2,595 pairs (1792 against 1816) and 16 of the 35 come that way. The ruler and my reading of the 35
   say this did not make the 35; it may well add a few chance pairs to the all-dates figures of Q5 and to the +11/-11 of Q6.
3. **The nearest-date rule** favours small differences by construction, in both comparisons alike; and it cannot tell a moved fair from a
   dropped one with a new neighbour.
4. **County labels** in `ref_chain.out.txt` are from the headings my program recognised; several are lost (Kent's dates sit under the
   heading before it). Only Bedfordshire (7 later, 2 same) and Northamptonshire (5 later, 3 same, 1 unpaired) were checked, by
   `ref_county.py` over the line ranges of those two counties in the 1792 text (520-569 and 4338-4478) and by reading its lines.
5. **Part boundaries and completeness.** The boundaries are by eye; I looked at page numbers in running heads for a long gap and saw none,
   which does not exclude a missing or doubled leaf.
6. **The definition.** Second days of a run count as dates (so "Oct. 10 and 11" makes a "day after"); a note that repeats a fair's dates
   counts them twice; "5th of April" (Halton) is not caught; old feasts given by name without a number are not dates at all.
7. **One reading each.** Every by-eye addition is my single reading of rough text; nothing was read twice by anyone else.
