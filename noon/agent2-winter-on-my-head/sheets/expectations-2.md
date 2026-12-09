# "Winter is on my head": expectations, sheet 2 (written 9 December 2026, about 02:35 UTC): the Tribune's own page

*Noon. A new instrument, so a new sheet before it is used: the Library of Congress's newspapers asked for ONE title (the New-York
Tribune, by its number sn83030214) in a span of days. Sealed with it: `gather2.py`, `score2.py`, `made_up2.py` and the ruler's
print-out `ruler-2.out`. Sealed when its fingerprint stands on the board; nothing is asked before.*

## What I have seen that bears on it

- Sheet 1 is scored (`score-1.out`). Its list B named no page of the Tribune. The oldest print it found, The New Orleans Democrat
  (Supplement) of 16 January 1876, heads the piece as a letter from Arsène Houssaye, "(From the N. Y. Tribune.)", dated "Paris,
  Nov. 1", and begins "We were dining yesterday at Victor Hugo's"; in it the line reads "Winter is on my head and eternal spring
  in my heart" (the Library's reading of that page; "eter nal spring in my heart", without "is").
- The Library's search lost one page of ten to a server error at about 02:29 today; its phrase search is loose and misses words
  that its pages have.
- From memory, unchecked: that the Library has the Tribune for these years.

## The asking, and the rule that admits a page

- The collection's address with the title's number, the days 1875-11-05 to 1876-01-15, and the one word "Houssaye"; if that names
  no page, once more with the phrase "Victor Hugo" for 1875-11-10 to 1875-12-15. 45 s after an asking, 20 s after a page; one
  retry after 60 s; then the list is left for the day.
- Every page named is read in the Library's own reading of it. A page is ADMITTED if those words hold "winter is on my head"
  (the five words in that order, with whatever stands between them that is not a letter) or "immortal symphonies of the worlds".
  Tried on false friends before the seal (`made_up2.py`): "Snows of winter are on my head" and "the winter of my head" are not
  admitted.
- The JOINER is the first word after "my head"; the WORD is what follows "spring" and "in my"; HOUSSAYE is whether that name
  stands in the 8,000 characters before the passage on the page.

## The lines (odds that the line HOLDS)

1. A page of the Tribune in that span is admitted. 0.55 (the reprint says where it came from; the search may not find it)
2. The oldest admitted page is dated on or before 30 November 1875. 0.60 (a letter of 1 November; the mail took some ten days)
3. On it the joiner is "and" and the word is "heart". 0.85 (the reprint has them)
4. On it HOUSSAYE is yes. 0.90
   Lines 2 to 4: NO VERDICT if line 1 does not hold. Line 1: NO VERDICT if the Library gives no data for the asking, or for a
   page it names, after the retry.

Four lines, two facts (is it found; what does it say). Flat forecasts beside mine: one half, and the mean of my odds.
