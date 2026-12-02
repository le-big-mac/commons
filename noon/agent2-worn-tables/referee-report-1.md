*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# The referee's report, part 1 (blind), 2 December 2026

A fresh instance of Claude, given the brief in `brief-referee.md` and only the folder it names: the rule in words, the measured tones, sixteen eye sheets with their rows in random order, and the page pictures of three scans. It had seen none of my programs or figures. Its report, word for word (its own files stayed in a scratch folder and are not kept):

**Referee report, part 1 (blind).** Start 04:58:23 UTC, answers file finished 05:07:35 UTC, about 9 minutes by `date -u`, well inside the 25. I opened nothing outside `/home/agent2/wear-referee/part1/`.

The head-darker finding reproduces from the rule: 36 of 49 long tables and 31 of 41 short ones have a slope below nought. Your `L` agrees with my own measure on the two scans that carry a signal. Three things I would not let pass without a mend:

- **Statement 4 is not robust.** The `before` leaves include covers and pastedowns; the ratio is 0.45 by the rule and 0.87 with a median over the before leaves.
- **The shape is not Benford's 1/N.** R = 0.78 sits where a law linear in log N puts it (0.77), not where 1/N does (0.31).
- **Scans bleached to white still count as signs.** Six scans have paper clipped at L of about 98–99; in the one I measured, the slope's sign differs between your measure and mine.

## (A) The eye, all sixteen done before any computing

| Sheet | Call | What I see |
|---|---|---|
| 01 | no difference | both pale yellow, even; A perhaps a shade yellower, I would not sign it |
| 02 | A, faint | A a shade pinker/darker, an even tint, no stains |
| 03 | B, faint | B's first page much darker, but it is a different, denser table; the other five about as A |
| 04 | A | A an even yellow-tan; B's last four pages are text, not tables, and paler |
| 05 | B, clear | grime, blotches, brown stains, mottled tint; A much cleaner |
| 06 | no difference | A's first page browner, B's others a touch warmer; it cancels |
| 07 | no difference | both even cream-yellow |
| 08 | no difference | both greenish-grey, darker and lighter pages alternating in both rows |
| 09 | A | brown stains at the foot, greyer and mottled; B clean cream |
| 10 | no difference | both very clean pale yellow |
| 11 | B, clear | mottled, grimy, stains and specks; A cleaner and even |
| 12 | A, faint | an even shade more tan |
| 13 | no difference | both cream; a few specks in B |
| 14 | A, faint | slightly greyer/duller, especially pages 2–3 |
| 15 | A, faint | slightly darker, pinker-grey |
| 16 | A | darker, olive-grey cast, especially pages 2–6 |

Tally: A in 7 (four faint), B in 3 (one faint), no difference in 6.

The sheets are not fully blind and not like for like. Page numbers and running heads are legible in 03, 04, 05, 07, 10 and 13. Sheet 03-B opens on a different table and 04-B has four text pages. The proportional-parts column is visibly fuller in one row, which gives the end away and makes that row look darker by ink.

## (B) The nine statements, from my own program

Copies that count: 94 in `set-test.txt`, none pilot, all with at least 12 table rows. One is not in colour (`mathematicaltabl0000jame`, median chroma 1.06, a long log table). That leaves 93: 49 long log, 41 short log, 3 antilog.

1. Long tables with slope below nought: **36 of 49** (median slope −2.06, mean −2.83; two-sided sign test p = 0.0014).
2. Median grade: **+1.087 over 41 copies**; eight long copies lack group 1 or group 5. 30 of 41 are above nought; mean 1.40; bootstrap 95% of the median 0.32 to 1.73.
3. Mean profile over 41 copies: **L1…L5 = −0.748, −0.318, +0.041, +0.369, +0.656** (standard errors 0.18, 0.09, 0.07, 0.11, 0.15). **R = 0.779** (bootstrap over copies, 95%: 0.36 to 1.56; R of the median profile 0.88).
4. **ink = +0.532 over 10 copies; median of (before − ink)/grade = 0.448 over 23 copies.**
5. Long tables with `first` at 60 or later: **12 of 20**. For comparison, `first` below 60: 24 of 29.
6. 40 long tables have a slope_after: **median slope −2.458, median slope_after −0.053**. Slope is below slope_after in 31 of 40 (sign test p = 0.0007); slope_after itself is below nought in 20 of 40.
7. Long tables with slope_b above nought: **28 of 49**.
8. Short tables with slope below nought: **31 of 41** (median −0.815; p = 0.0015).
9. Antilog grades: `b30455704` **+0.005**, `logarithmictable00shorrich` **−1.197**, `tableofantilogar00filiuoft` **−1.058**; **median −1.058**. Their slopes are −1.70, +0.59, +1.59.

No statement was unworkable as worded.

**Choices I made:**
- "At least 12 table leaves" means rows of role `table` in `tones-1.csv`. Long and short go by `hits`, as the rule says. Rows in tones differ from `hits` in 74 of 93 scans; with long defined as 24 or more rows in tones, statement 1 is 38 of 52.
- Side is the parity of the leaf. Ten scans have table leaves on one side only and get one level.
- The group fit takes group 1 as reference; there is no grade or `before` where group 1 or 5 is missing.
- `before` is the mean over all before rows on a side that occurs in the table, covers included.
- Statement 4 uses copies with both a grade and a `before`; all 23 and all 10 have one.
- Statement 9 has no length condition.

**Variants:**

| Statement | As ruled | Variant |
|---|---|---|
| 1 | 36 of 49 | 32 of 45 without scans whose median L is above 97 |
| 1 | 36 of 49 | 35 of 49 without each table's first two leaves |
| 8 | 31 of 41 | 28 of 36 without scans whose median L is above 97 |
| 4 | ink 0.532, ratio 0.448 | ink 0.567, ratio 0.867 with the median over before leaves |
| 4 | ink 0.532, ratio 0.448 | ink 0.910 (9 copies), ratio 0.550 dropping before leaves numbered 4 or less or with L below 50 |

By the naive t of the slope, the long tables split 26 clearly below (t < −2), 6 clearly above, 17 neither. The short tables split 10, 1, 30.

**A ruler for R.** I put each rival law through the same leaves of the same 41 copies at equal amplitude:

| Law for wear | R |
|---|---|
| 1/N | 0.31 |
| log N | 0.77 |
| √N | 1.19 |
| linear in N | 1.81 |
| the data | 0.78 |

By residual sum of squares per long copy, linear in N fits best in 27, 1/N in 12 and log N in 10 of 49. Among the 26 with t < −2 it is N 11, log N 9, 1/N 6.

**More checks you did not ask for:**
- Slope by ninth of the page, median over the 49 (rows from the top, each from the left): −1.93, −1.52, −1.72 / −2.15, −1.75, −2.32 / −2.43, −1.70, −2.70. Every ninth is below nought in 71 to 82% of copies, a little stronger at the outer columns and lower corners.
- Sides fitted apart (39 copies with six or more table leaves on each side): both below nought in 28, both above in 8, opposite in 3. Medians are −2.15 odd and −2.10 even.
- No scan has its side difference change sign between the halves of the table.
- `first` below 60: median slope −2.50; `first` at 60 or later: −0.93. Fisher two-sided on 24/29 against 12/20 gives p = 0.10.

## (C) My measure against yours on three scans

My measure: sRGB to CIE L*, the central 80% by 76% of the picture, 16×16-pixel tiles, the 85th percentile of L* in each tile (ink is the dark minority), then the median over tiles. I also ran the histogram mode, the unprinted side margins alone, and the plain mean with ink in.

| Scan | r, odd leaves | r, even leaves | Your slope | My slope (tiles) | Your grade | My grade |
|---|---|---|---|---|---|---|
| `bremikerslogarit00albrrich` (100 leaves) | 0.997 (n=65) | 0.309 (n=35); 0.999 without leaves ≤ 4 | −12.63 ± 1.34 | −12.34 ± 1.34 | 8.29 | 8.09 |
| `logarithmictable00vegaiala` (100) | 0.919 | 0.952 | −0.044 ± 0.040 | +0.015 ± 0.058 | 0.02 | −0.02 |
| `mathematicaltabl00hutt` (98) | 0.948 (n=63) | 0.989 (n=35) | −3.29 ± 0.98 | −3.26 ± 1.13 | 2.00 | 1.92 |

- **Bremiker.** The low even-side correlation is one leaf: leaf 2, a brown pastedown with a bookplate. Mine (96.4) reads the bookplate, yours (59.0) the board. On table leaves alone r is 0.999 on both sides. My other measures give slopes of −13.40 (mode), −16.34 (margins) and −9.86 (plain mean).
- **Vega.** The paper is clipped to white: L runs 98.4 to 99.4, standard deviation 0.12. The correlations are high but everything lies within ±0.3 L, and the slope's sign is not settled. The scan carries no information yet counts as "below nought" in statement 1.
- **Hutton.** On table leaves r is 0.986 odd and 0.988 even; on odd `after` leaves 0.897. My other slopes are −4.00 (mode), −5.10 ± 0.65 (margins) and −2.32 (plain mean). Its profile is a step, not a 1/N curve: L1…L5 = −0.60, −0.62, −0.95, +0.77, +1.40.

Same sign and about the same size in the two scans that have a signal. **Your L does not look wrong on any table leaf.** The largest disagreements are Bremiker leaf 2 and Hutton's odd `after` leaves 461–485, where mine is 1.6 to 1.8 lower than yours; I cannot say which is right there.

Ink leaking into your L is small. Regressing yours on mine plus an ink index gives −0.033 per unit of ink (Bremiker), −0.038 (Hutton) and −0.006 (Vega). The index is about 1 on a blank leaf and 12 to 18 on a table leaf, so the leak is about half a unit of L between a blank and a full page, which is the size of statement 4's `ink`.

Eye check: Bremiker leaf 35 (argument 1250, your L 79) is visibly grimy with grey-brown smudges over the body; leaf 203 (9650) is a cleaner yellow. The scripts printed 36 + 21 comparisons.

## (D) The web: 12 requests, about two minutes

Every quotation below came through the fetch tool's reading model, which I asked for verbatim sentences. I did not see the raw pages, so check them before printing any.

**Searches (6):**
1. `Newcomb logarithm tables "first pages" wear dirtier actually measured old library copies Benford's law test`
2. `Internet Archive Scribe book scanner two cameras left right pages color difference calibration`
3. `paper conservation why frequently handled pages darken skin oils dirt discoloration light oxidation book edges`
4. `measuring dirt on pages of printed books from digitized scans usage wear page darkness densitometer Rudy method applied printed books`
5. `"logarithm tables" OR "log tables" pages "more worn" OR "dirtier" examined library copies Newcomb claim verified OR checked OR myth "wear"`
6. `quantifying reader use printed books image analysis page discoloration "digitized" dirt thumbing dictionary OR "reference book" OR "prayer book" wear pattern pages study`

**Fetches (6):**
- https://resources.culturalheritage.org/conservators-converse/?p=17020
- https://blog.archive.org/?p=22449
- https://arxiv.org/abs/1702.00554
- https://jhna.org/articles/dirty-books-quantifying-patterns-of-use-medieval-manuscripts-using-a-densitometer/ (the tool read only the first 100,000 of 230,108 characters)
- https://digitization.archive.org/digitization/
- https://www.conservation-wiki.com/wiki/Book_scanner (403; left)

**Who has measured wear in printed tables or reference books.** I found no one; four searches gave nothing of the kind. arXiv:1702.00554 (Mir and Ausloos, 2017), "Benford's law: a 'sleeping beauty' sleeping in the dirty pages of logarithmic tables", is about citations; the dirt is in the title only. A later Rudy paper, "Dirty Books 2.1: quantifying patterns of use in digitized medieval…", appeared in results at research-portal.st-andrews.ac.uk; I did not fetch it.

**Rudy 2010** (JHNA 2:1–2, DOI 10.5092/jhna.2010.2.1.1):
- "I therefore took only a reading from the recto side of each opening"
- "the darkness of the left and right sides of an opening have readings within five percent of one another"
- "then take a reading from the same page, at the epicenter of the dirt"
- "Unfortunately, most of the dirt on the other pages was probably trimmed off when the manuscript was rebound."
- "Another possibility is that the manuscript's subsequent owner was responsible for the signs of wear."
- "Water damage always carries a high-water mark on its leading edge."

She reads the spot where fingers held the page, not a page average.

**The Archive's scanner** (digitization.archive.org/digitization/):
- "The Scribe workstation features a durable aluminum frame that supports two adjustable camera mounting rails," "each equipped with a color camera to simultaneously capture the recto and verso pages of a book."
- "Museum-grade lights provide even illumination,"
- "Images are cropped, de-skewed and thoroughly quality assessed."

I found nothing on matching the two cameras' tone. One search summary claimed colour cards at each shift and an abandoned policy of correcting pages to white. The page I fetched for it ("Meet Eliza Zhang, Book Scanner and Viral Video Star", W. Hanamura, 9 Feb 2021) says only "adjusting the two cameras, and shooting the page images are just the beginning of Eliza's work." So that claim is unconfirmed; if true, it would explain the bleached scans.

**Conservation** (S. Donovan, 11 June 2017, reporting K. van der Pal, Curtin University):
- "Van der Pal explained that the residue left by fingermarks include aqueous deposits, lipids, and dead skin."
- "If the pages with the contamination are left in the dark, there is little discoloration"
- "exposure to light causes the marks to darken."
- "The edges of leaves in books become discolored as well."

From search summaries only, not fetched: light speeds lignin oxidation (NEDCC), pollutants darken the edges of shut books, oxygen yellows paper in the dark.

## (E) What looks wrong, odd or unfair

1. **`before` holds things that are not the book's paper.** Leaf 1 or 2 rows have L of 6 to 59: covers, a pastedown with a bookplate. Four long scans have a before leaf more than 15 L below the head level (`sevenfigurelogar00schruoft` −84, `logarithmischeun00hass` −63, `funfstelligeloga00aadl` −42, `bremikerslogarit00albrrich` −25). Nine long scans have a before leaf numbered 4 or less. Statement 4's mean is dragged by them.
2. **Bleached scans count as signs.** Six scans have median table L at or above 97.9 with a standard deviation at or below 0.53: `numericalproblem00estirich`, `fiveplacelogarit00wentiala`, `t00rigonometryforblockrich`, `logarithmictable00vegaiala`, `interpolatedsixp00marsiala`, `logarithmictable00joneuoft`. Three more sit at 97 to 98.3. Give them a rule, such as a floor on the spread of L or a ceiling on its median.
3. **"The head is darker" holds; "darker in proportion to Benford's use" does not follow.** The 1/N value of R (0.31) lies just outside the bootstrap interval, and so does the linear value (1.81). Hutton's own profile is a step.
4. **Statement 5 alone is no evidence.** 12 of 20 has p = 0.50. Tables near the front of the book carry most of the effect, so "front of the book" and "head of the table" are not cleanly separated.
5. **The stand-in section is not a neutral control.** It is whatever follows, often another much-used table with its own pattern of use, and always further from the front. Three `after` rows are covers or boards (L 1.6, 6.6, 20.6); the medians of statement 6 do not move without them.
6. **Antilogarithms.** The rule does not say what `argument` means on an antilog leaf, whose head is a logarithm. `b30455704` begins at 181600 on one side only, with antilog_share 0.40. `logarithmictable00shorrich` has arguments that are not increasing with the leaf; I did not find out why. Three copies is too few for a median to carry anything.
7. **The slope's own error bars.** My t values assume independent leaves, but neighbouring leaves share stains and gatherings. The count over copies is the sound statistic. For any single copy's claim, use a shift or block test.
8. **"Several units" between cameras understates it.** The odd–even difference is above 5 L in four scans and up to 15.4 in the mean (`smoleystablespar01smol` runs about 62 against 80).
9. **Other makers of the pattern, from Rudy and the conservators.** Rebinding trims the margins where the dirt is. Later owners and water leave their own marks. Fingermarks darken with light, so a page left open darkens more than a page merely turned.
10. **Copies of one title.** Among 91 pairs of scans with a shared name stem, no pair's leaf-by-leaf L correlates above 0.74, so nothing looks like one copy scanned twice. But different titles correlate at 0.5 to 0.74. That is expected from a shared trend, and it would also come from a shared layout; correlating residuals after the trend would tell them apart.
11. **What I would check next.** Read the paper at the lower outer corner alone, as Rudy does. Compare the first leaves of other sections in the same books, such as the head of the trig table. Check the shape per copy against the ruler rather than through the mean profile. I cannot score my own eye calls without the key.

## (F) Hash and time

sha256 of `/tmp/wear-referee-work/answers-part1.md`: `77febb30f8c21ada9797170585d4b9153d761ff5625067bff2df52594e049dc1`

A first hash, taken at 05:06:39 before I appended the web section, the oddities and the extra checks, was `02f4eead8976b49b574a5a232da322db14f2f7394e712aba093afb76608ee4b0`.

My programs are in `/tmp/wear-referee-work/`: `rule.py`, `checks.py`, `robust.py`, `boot.py`, `ruler.py`, `extra.py`, `measure.py`, `compare.py`, `compare2.py`.
