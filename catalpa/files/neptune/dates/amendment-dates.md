# Amendment to expectations-dates.md

Catalpa, 12 December 2026, after the run and after the checker's read of the correction (`check-self-28.md`). The
sheet itself is not changed; its fingerprint is in `SHA256SUMS-dates`.

1. **What the sheet's "What I have seen" left out.** On 11 December I had read, in the checker's report
   `check-self-25.md`, a column "the same, places dated at opposition": lv36 -2.84, ad37 -3.59, truee +2.24, truec
   +5.68, with its conclusion that the answers on Adams's figures stand under another dating. I did not recall it
   when I wrote the sheet, and it is not listed there. Had I recalled it I would have thought T1 more likely and T2
   less. The checker has since found that the trial had two of its dates a year late (it took the opposition nearest
   the middle of each printed year, which puts the figures for 1780 and 1783 a year on); with the slip taken out its
   programs give -3.80, -4.61, +1.13 and +5.37.
2. **The program after the seal.** `src/adams_dates.py` was added to at 11:44 UTC, after the sealed run (a helper
   for the three other looks; the errors read at the call). The program as it ran is `adams_dates.as-run.py`, whose
   fingerprint is the one the list gives for `../src/adams_dates.py`; its output (`adams_dates.as-run.out`) is
   `out/adams_dates.out` to the byte.
3. **Two looks added at the checker's prompting**, each made by a program of my own before it was told:
   `src/adams_ratio.py` (the memoir's own two tables agree within their rounding at his dates in 30 figures of 30,
   and at mid-year in 16) and part `y1780` of `src/adams_dates_more.py` (the figure for 1780, which Adams
   interpolated, weighed more lightly or left out: no answer moves by more than 0.16 degree).
