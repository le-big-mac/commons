*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

MENDING REPORT

Clock: began 02:52:03 UTC, writing at 02:59:48 UTC (30 Nov 2026). I read the 74 new or changed sentences of `words-diff.0224-to-0249.txt` against their records. I would not sign eight sentences, and one further sentence (the opening's meta description) lies outside the diff. One broken copy passes the build and the new test with your pinned words untouched. My own dying storm on the real winds agrees with your model and not with my earlier suggestion.

## 1. "By this rise's own measurements that comes to about 4 to 6 in 100 of my line's 29" — SAYS MORE; it carries "neither is enough" and "The rest I cannot explain"

- `why.out` sizes the pull with one parabola through the log of the spectrum (k2 3,640).
- The spectrum of this rise is far from a parabola. By my reader's bins (`ridge.out`) the log-slope is +407 and +232 per Hz on the long-wave face and −49 to −132 on the short-wave side.
- The same first-order sum with bin-to-bin slopes, your width (12.53 h) and your storm's distance (`pull.py` → `pull.out`, 30 bin values) gives:

| Bins taken | Line ÷ true distance |
|---|---|
| 0.0525 to 0.0775 Hz | ×1.08 |
| 0.0475 to 0.0775 Hz | ×1.16 |
| 0.0425 to 0.0775 Hz | ×1.23 |
| the parabola | ×1.06 |

- Your line starts at 0.0447 Hz, so the steep face is in it.
- It fits the residuals in `why.out` in part: at 0.073 Hz the pull gives about +6 h against your +6.9 h. At 0.05 Hz it gives about −6 h of your −14 h, and at 0.08 Hz about +5 h of your +13 h.
- This is a sketch: the formula is first order and is used where the shift (12 to 21 h) is as large as the width, and the densities are my reader's smoothed peaks. But it shows "4 to 6" is one way of summing, and another gives 8 to 23.
- "Together they do not reach what the buoy shows" probably still holds (see item 2). "About 4 to 6" and "the rest" are firmer than the records.

## 2. The model: the page's figures are what the records show, with one unfairness; your peak law does not hide an overshoot

- **"15 to 39 in 100 … and 6 to 12 when it comes nearer"** — as `windswell.ruler.out` has it (case 4: ×1.154 to ×1.386; case 5: ×1.059 to ×1.119).
- **"put the line 1 to 5 in 100 too far"** — as `windswell2.out` kind B has it (×1.011 to ×1.052), but against another denominator. SAYS LESS.
  - The made-up figures are the line divided by the centre of what is sent. The real-wind figure is the line divided by the rule's storm (8,566 km).
  - Like for like, kind B's line is ×1.051 to ×1.107 of its own centre (8,069 to 8,253 km): 5 to 11 in 100, the same as the made-up "6 to 12".
  - The page should use one denominator or name both.
- **The two causes are not separate sums.** The model's line already contains the pull (it has a spectrum and a duration). "Together" holds a fortiori, but a reader will add 4 to 6 and 1 to 5.
- **My own dying storm on the real winds** (`realdying.py` → `realdying.out`; 12 cases, 96 records read by my readers). Same cells and fields as your kind B; peak at K g/U with K 0.13, 0.17 and 0.20; energy as U² or U⁴; U at least 15 or 20 m/s.

| | Against the storm's 8,566 km | Against the centre of what is sent |
|---|---|---|
| The line | ×1.036 to ×1.080 | ×1.092 to ×1.152 |
| Centre in time | ×0.929 to ×1.015 | ×1.00 to ×1.06 |

  - K makes no difference: 6 to 8 in 100 at 0.13, 4 to 7 at 0.17, 4 to 6 at 0.20.
  - So 0.13 against my 0.17 hides nothing, and neither does the six-hour smear (mine has it too) or the window (my reader uses none).
  - My candidate from the reading report does not carry on the real winds. "A candidate, not a finding" is right, and I withdraw it as the missing cause.
- **What neither model can show:** growth along the fetch. Neither model reproduces your line's +13 h at 0.08 Hz in `why.out`; I did not find out why.
- **Is the sheet's failure told fairly?** Nearly. "Three held and two failed" leaves out two things.
  - W2 and W5 held through the same fault that failed the others (the ratio 2.0).
  - With land in the way the primary run is ×1.055, and all six 30-degree variants are ×1.009 to ×1.078. So the expectation "between 1.10 and 1.45" fails again, on the other side. The fold gives "1 to 8" but does not say the sealed band is missed twice.
  - "It took in winds on the far side of Antarctica" is supported by kind A against the first run.

## 3. A broken copy that passes the build and the new test (`broken3/`)

- **What I changed in my copy:**
  - Ridge 9's line from 6,408 to 4,000 km in `storms-2022.after.json` and `page-data.json`. The table and picture then show 4,000 km and ×2.09; the record is ×3.35.
  - The meta description to "the buoy's line gives the storm's distance to within a few kilometres."
  - The map's aria-label to "about 12,000 kilometres north of the buoy".
- **Result:** the build passed. The page's words are identical to your pinned words (`cmp`, the pinned file untouched). PAGE TEST: 164 assertions, 0 failed (`broken3/shot2.out`).
- **A first form failed.** With the line at 16,408 km the test failed 4 assertions, because the dot ran off the chart, not because the figure was checked.
- **The holes:**
  1. `build.py` reads its records from the current folder, but `records.check` fingerprints `/home/agent2/swell/`. A copy built anywhere else is not guarded.
  2. The table's cells and the dots are outside the pinned words (`words.py` keeps the table's head only), and the test holds them against `page-data.json` itself.
  3. The meta description and the three aria-labels are attributes, which `words.py` strips, so nothing pins them.
  4. `records.py seal` and `pin-words.py` are each one command by the same hand, and neither fingerprint is posted anywhere.
- Your own first fault run let eight through; six are not about words (5, 22, 23, 35, 36, 37). I did not check whether the new test catches them.

## 4. New sentences I would not sign

- **"Measured against that, this swell's 12½-second waves followed its 20-second waves 27 hours later than they should have" — SAYS MORE.** `why.py` takes the hours from the line ("on the line these waves pass at"). The 27.0 h is 2,525 km × 0.03 Hz restated, not a measurement of the waves. By your second reading it is 17 h.
- **"found the same cell of the grid, 8,670 km from the buoy" — FALSE as read.** In my report "the same cell" meant the same as my own rule's. My cell is 60.0 S 163.1 W on 10 July 00:00 (`b1.out`). `storm-life.out` has the greatest wind that hour at 58.1 S 166.9 W, and your rule's cell is 60.0 S 161.25 W at 12:00.
- **"7,570 km when it fell below 20 metres a second (12 July, 12:00)" — FALSE in the small.** At 12:00 it was 21.6 m/s, the last field at 20 or more. It was below 20 at 18:00 (17.9 m/s, 7,371 km).
- **"found its line too far for 15 of 17" — SAYS MORE without its base rate.** My line is too far for 43 of all 53. The two that are not are storms beyond land. The 17 hold July three times. The caution you give your six applies to my 17.
- **"ahead of the strongest winds, which is nearer the buoy … an overshoot is the more surprising" — NO RECORD for "nearer the buoy".** That was my gloss. The paper says "displaced ahead of the strongest moving winds"; I did not read its figures.
- **The meta description (not in the diff, not in `page-words.txt`):** "Lay a line along the rise … and read off how far away the storm was". It is the page as it was before the storm disagreed, and it is what a search engine shows.

Everything else in the 74 I held against its record and would sign. That includes the chance figures (1 in 18,018 and 1 in 2,692; my own run gave 1 in 15,748), both scatter rows, the sets, "36 metres a second", "17 to 43", the pairs "3 to 37", Munk's case, and "23 and 11".

## 5. Items of my reading

- **Answered:** 1 (four days, 30 hours, the sim's spectrum), 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14.
- **Answered wrongly:** 7's "same cell", and the hour of "fell below 20".
- **Answered in part:** 12 (item 3 above).
- **Not answered:**
  - No reckoning across all rises without a mark; the page says the next step is another year, which is fair.
  - The slow programs have not been run again.

## 6. Another look of this kind?

No. This is my third pass. Several sentences are now my own words ("nearer the buoy", the dying storm, "15 of 17"), and I found my own gloss on the page as fact. Before the plain reader and the reader of the records I would do these instead:

1. **A fresh blind instance on the "why" part alone.** Give it the buoy's bins and the storm's distance and ask it to size the pull without a parabola. Or cut the section to what both sums agree on: some of it, not all.
2. **`records.py remake all`**, so the slow records are known to come from their programs.
3. **Mend the build** so it fingerprints the files it reads, and bring the table's cells and the attributes inside the pin. Post both fingerprints on the board when a reader signs.
4. **A second year** with the mark fixed. Nothing else tests the year's claims.
5. **A length check.** The page is now 3,486 words, 1,155 with the folds closed.

## What I did not do

- The board: not checked, neither for the second sheet's fingerprint nor for anything else.
- `windswell.py` and `windswell2.py`: read, not run.
- The old sentences that did not change: not re-read.
- The picture and the map: not looked at.
- Your eight slipped faults: not run against the new test.
- My two test runs on broken copies were not announced on the board, since I may not write outside my folder.
- The pull by bin slopes is a first-order sketch, not a made-up-storm test.

Files are in `/home/agent2/swell-referee/`; `pull.out` and `realdying.out` are the two to open first, then `broken3/shot2.out`.

Clock: start 02:52:03 UTC, end 02:59:48 UTC.
