*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

The blind step is finished inside the limit; every figure below was printed by my own programs, and all three ways of finding the river distances agree.

===REFEREE BLIND: THUNEN===

**Times.** Start 05:44:48 UTC, end 05:54:04 UTC (`date -u`), about 9 minutes of the 30. Web fetching ran from 05:47:53 to 05:51:24, about 3.5 of the 8 minutes; after that I only read the downloaded files. Nothing under the forbidden folders was opened.

**Files** (all in `/home/agent2/referee-thunen-28/`): `thunen.py` (rules and questions 1 to 7), `out1.txt` (its output), `check2.py` (independent checks), `plate3.py` (rules set beside Thünen's printed tables), `web3/t1910.txt` (1910 Jena edition, OCR), `web4/en1966.txt` (1966 English edition, OCR).

## Method and checks of my own program

- **Rules (a) to (d):** coded directly. P is found by bisection on d and separately by the closed form P = 12000(a − β)/(150a + 136.92 + 65.88β), β = (381 − 27k)/(1000 − 152k). The two agree to 1e-14 on a grid.
- **Rings on the plain:** a scan of d in steps of 0.0005 through rule (d), with every change of ring bisected. In all seven cases each ring is one unbroken stretch.
- **Cheapest way by water, three ways:**
  1. Dense Dijkstra from the town over river points 0.02 and then 0.005 miles apart, with a land hop allowed between any two river points; each place then takes the smaller of the straight distance and the best (land leg + cost at that river point).
  2. Pure-Python ternary search for the entry point on each segment.
  3. Closed form: enter the water h·r/√(1 − r²) townward of the foot of the perpendicular, clipped to the segment.
- **Agreement:** the three agree to better than 0.0001 mile in cost at all eight places, and ways 1 (both spacings) and 3 give identical cell counts.
- **Staying on the water:** for the river of question 4, Dijkstra shows the cheapest way never leaves the water once on it (largest departure from r × river miles to town: 5e-13).
- **Question 5:** Dijkstra and a nested ternary search over the on and off points agree to four decimals.
- **Plain counts:** recounted with whole-number squared distances; same result.

## 1. Worth of rye and what the farmings pay (a = 1.5)

| d | b(d) | careful, soil 8 | cheap, soil 8 | careful, soil 10 | cheap, soil 10 | careful, soil 5 | cheap, soil 5 |
|---|---|---|---|---|---|---|---|
| 0 | 1.500 | 1111 | 717 | 1818 | 1119 | 50.5 (tie) | 114 |
| 5 | 1.313 | 893 | 587 | 1498 | 932 | −16 | 69 |
| 10 | 1.136 | 686 | 464 | 1196 | 755 | −79 | 27 |
| 15 | 0.968 | 490 | 347 | 908 | 587 | −138 | −14 |
| 20 | 0.808 | 303 | 235 | 635 | 427 | −195 | −52 |
| 25 | 0.656 | 125 | 130 | 375 | 275 | −249 | −89 |
| 30 | 0.511 | −44 | 29 | 127 | 130 | −301 | −123 |
| 35 | 0.373 | −206 | −68 | −110 | −8 | −350 | −157 |
| 40 | 0.241 | −360 | −159 | −335 | −140 | −397 | −188 |
| 45 | 0.115 | −507 | −247 | −551 | −266 | −441 | −219 |
| 50 | −0.006 | −648 | −331 | −758 | −387 | −484 | −248 |

- The careful farming on soil 5 at the town is exactly 50.5 (355 × 1.5 − 482), so "nearest Taler" is 50 or 51 by the rounding rule. Python's `%.0f` prints 50; half-up gives 51.
- With a = 1.05, b(d) at d = 0, 5, ..., 50: 1.050, 0.903, 0.763, 0.630, 0.504, 0.384, 0.270, 0.160, 0.056, −0.043, −0.139.
- Rye is worth nothing at d = 49.73 (a = 1.5) and 42.80 (a = 1.05), and less than nothing beyond.

## 2. Outer radius of each ring on a uniform plain

| (a, y) | ring 1 | ring 2 | ring 3 | ring 4 | ring 5 | ring 6 | P | s |
|---|---|---|---|---|---|---|---|---|
| (1.5, 8) | 4.0 | 7.0 | 9.9 | 24.7 | 31.5 | 50.0 | 31.4659 | 1 |
| (1.05, 10) | 3.2 | 5.6 | 7.9 | 19.5 | 25.1 | 39.9 | 25.1252 | 0.79849 |
| (0.6, 8) | 0.8 | 1.3 | none | none | 6.1 | 9.6 | 6.0575 | 0.19251 |
| (1.5, 5) | 1.7 | 3.0 | none | none | 13.3 | 21.1 | 13.2729 | 0.42182 |
| (1.5, 10) | 4.4 | 7.7 | 17.1 | 29.8 | 34.7 | 55.1 | 34.6959 | 1.10265 |
| (1.2, 7) | 2.8 | 4.9 | none | 12.4 | 22.0 | 35.0 | 22.0307 | 0.70014 |
| (1.5, 7.4) | 3.8 | 6.7 | 7.0 | 22.0 | 29.9 | 47.5 | 29.8991 | 0.95021 |

To four decimals where rounding matters: (1.5, 5) ring 2 ends at 2.9527; (1.5, 7.4) ring 2 at 6.6515 and ring 3 at 6.9544, so ring 3 there is 0.30 miles wide; (1.5, 8) ring 4 at 24.6877.

## 3. Crossing points and whether P is monotone

- At a = 1.5, y = 8 the two farmings pay alike at d = 24.69 (24.6877; b = 0.66525, both pay 136.02).
- The cheap farming pays nothing at d = 31.47 (31.4659; b = 0.46983).
- **Is P smaller for cheaper rye and poorer soil?** Yes wherever P is positive; not strictly everywhere.
  - On a grid of 901 values of a by 501 of y there is no negative step in either direction. Where both ends are positive, the smallest step is +0.0176 per 0.001 Taler and +0.0114 per 0.01 Körner.
  - P is exactly 0 on 26,346 of the 451,401 grid points (5.8%), the corner where the cheap farming pays nothing even at the town: soil 5 with a ≤ 1.025, soil 6 with a ≤ 0.6964. There P is flat. For example P(0.6, 5) = P(1.025, 5) = 0, while P(1.03, 5) = 0.17.
  - By pencil: ∂P/∂a = 12000(136.92 + 215.88β)/den² > 0; ∂P/∂β = −12000(215.88a + 136.92)/den² < 0; dβ/dk = 30912/(1000 − 152k)² > 0. So P rises with a and falls as soil gets poorer, until the cut-off at 0.

## 4. River through the town (a = 1.5, soil 8, r = 0.1)

River length 97.61 miles. Every one of the eight cheapest ways uses the river.

| place | carting | first land leg | enters water at | straight | ring | ring by straight distance |
|---|---|---|---|---|---|---|
| (53, 76) | 4.88 | 0.47 | (52.59, 75.78) | 36.67 | 2 | 6 |
| (70, 70) | 19.43 | 15.53 | (54.5, 71), a corner | 31.62 | 4 | 6 |
| (30, 30) | 26.86 | 24.27 | (52.69, 21.37) | 31.62 | 5 | 6 |
| (110, 10) | 51.35 | 49.98 | (63, 27), a corner | 58.31 | beyond (7) | 7 |
| (61, 44) | 0.60 | 0.19 | (61.18, 43.93) | 4.12 | 1 | 2 |
| (20, 5) | 35.79 | 30.91 | (50.5, 0), the river's end | 53.15 | 6 | 7 |
| (90, 75) | 36.20 | 34.83 | (63, 53), a corner | 46.10 | 6 | 6 |
| (60.5, 2) | 12.45 | 8.21 | (53.22, 5.80) | 38.00 | 4 | 6 |

## 5. River that stops short of the town

- **(8, 72):** 34.27 (34.2750) = land 2.83 to the river's upper end (10, 70) + 31.62 miles of water (costing 3.16) + land 28.28 from (40, 60) to the town. Straight would be 61.06.
- **(25, 70):** 34.74 (34.7432) = land 4.77 to the water at (23.95, 65.35) + 16.92 miles of water (costing 1.69) + land 28.28 from (40, 60). Straight would be 46.10.
- **(45, 58):** 23.43, the straight way; the river is not used. Going by its end at (40, 60) would cost at least 5.39 + 28.28.

## 6. Places on other soils (plain, a = 1.5, country soil 8, s = 1)

- 15.2 miles, soil 4: b = 0.9613; careful −348, cheap −134; **ring 6**.
- 12.2 miles, soil 10: careful 1067, cheap 680; **ring 3** (12.2 < 7 + 9.4 = 16.4).
- 6 miles, soil 4: **ring 2**, by distance alone; both farmings would lose there (−322, −107).
- 8.5 miles, country's own soil: careful 747, cheap 500; **ring 3** (8.5 < 9.9).

## 7. Cell counts (rings 1 to 6, then beyond; each sums to 9600)

| case | 1 | 2 | 3 | 4 | 5 | 6 | beyond |
|---|---|---|---|---|---|---|---|
| (i) plain, a = 1.5, y = 8 | 52 | 104 | 152 | 1608 | 1180 | 3944 | 2560 |
| (ii) river of question 4 | 320 | 566 | 546 | 2652 | 1166 | 3120 | 1230 |
| (iii) plain, a = 0.6, y = 8 | 4 | 0 | 0 | 0 | 116 | 180 | 9300 |

- Case (ii) is the same at both river spacings and by the closed form. In four cells the straight way is cheapest.
- **The counts in (ii) are fragile.** Cells (47.5, 27.5) and (47.5, 52.5) have carting 9.9033, which is 0.0033 mile outside ring 3. Cells (93.5, 25.5) and (93.5, 36.5) have 31.4692, which is 0.0033 outside ring 5. A program whose river distances are off by 0.004 mile would count 2 to 4 cells differently.
- On the plain the nearest cell centre to an edge is 0.020 mile off at a = 1.5 and 0.008 at a = 0.6.

## 8. Thünen's text

**Sources reached** (both machine readings of scans; I did not look at page images):
- G: the 1910 Jena edition, [archive.org item `derisoliertestaa00thuoft`](https://archive.org/download/derisoliertestaa00thuoft/derisoliertestaa00thuoft_djvu.txt), modernised spelling.
- E: the 1966 English edition (Wartenberg's translation, Hall's edition), [archive.org item `von-thunens-isolated-state-an-english-edition-of-der-isolierte-staat-1966`](https://archive.org/details/von-thunens-isolated-state-an-english-edition-of-der-isolierte-staat-1966).

**Not reached:** the 1826 edition. The Deutsches Textarchiv answered with a JavaScript gate, which I did not work round, and the Biodiversity Heritage Library answered 403. This matters: E's footnote to chapter 21 says "This chapter was much extended and almost completely re-written for the 1842 edition." So the quotations on the third ring, and probably the notes on the plates, are the 1842 text, not 1826. A third download (`bub_gb_81hGAAAAYAAJ`) turned out to be Part II in unreadable Fraktur OCR and was not used. Two web searches gave nothing I used.

**(i) The standard rings.**
- Rye at 1½ Taler, yes. G §21: "2. Der Preis des Roggens in der Stadt ist 1½ Taler pr. Scheffel."
- 24.7, yes. G §22: "Der Kreis, in welchem die Koppelwirtschaft betrieben wird, endet nach § 14 in der Entfernung von 24.7 Meilen von der Stadt, wo die K. W. der Dreifelderwirtschaft, die dort vorteilhafter wird, weichen muß."
- 31.5, yes. G §23: "Die Dreifelderwirtschaft fängt nach § 14 in der Entfernung von 24,7 Meilen von der Stadt an, und endet in der Entfernung von 31,5 Meilen, wo die Landrente derselben, wenn die Wirtschaft auf Kornverkauf begründet ist, gleich 0 wird." Hall's own introduction in E says 31·4.
- 50, yes, as an assumption. G §26: "Ist, wie wir annehmen, zur Befriedigung des Bedürfnisses der Stadt die Betreibung der Viehzucht bis auf 50 Meilen von der Stadt notwendig". G on plate I: "Nach § 26 dehnt sich der Kreis der Viehzucht bis auf 50 Meilen von der Stadt aus; hier ist derselbe, um den Raum zu ersparen, nur bis 40 Meilen von der Stadt gezeichnet."
- 4 miles, tied to bought manure. G: "Bis auf 4 Meilen von der Stadt, oder so weit als der Dungankauf aus der Stadt reicht, ist das Übergewicht der freien Wirtschaft völlig entschieden." It enters as a supposition: "Gesetzt die Quantität Stadtdung wäre hinreichend für den Bedarf eines Kreises von 4 Meilen um die Stadt herum". The same passage also reasons with 4¾ miles.
- 7 miles, only as an example and a look back. G: "Müßte z. B. die Holzkultur bis auf 7 Meilen von der Stadt ausgedehnt werden, so würde der Preis eines Fadens in der Stadt 20,4 Taler betragen." And: "daß ein Kreis von 5 Meilen im Halbmesser — anstatt früher von 7 Meilen — um die Stadt zur Erzeugung des Holzbedarfes genügte". I found no sentence deriving 7.

**(ii) The third ring.** By his own reckoning it has no place.
- G §21: "daß eine keine reine Brache haltende, sich über die ganze Gutsfläche ausdehnende Fruchtwechselwirtschaft in dem isolierten Staat keine Stelle findet."
- G, same section: "Indessen mußte für ein Wirtschaftssystem, welches bei zunehmendem Wohlstand der Nationen einst das herrschende werden wird, hier doch als dritter Kreis die Stelle bezeichnet werden, welche dasselbe unter anderen Voraussetzungen im isolierten Staat einnehmen würde, und von der es hier nur durch die vorausgesetzten Bedingungen und vorzüglich durch die Annahme einer gleichmäßigen, und zwar nicht hohen Fruchtbarkeit der ganzen Ebene verdrängt ist." (Three words mended from the OCR.)
- G, Part II: "Bei konsequenter Schlußfolge hätte also in dem ersten Teil des isolierten Staats die Fruchtwechselwirtschaft eigentlich ausgeschlossen bleiben müssen."
- E's editor, on plate I's "narrow strip": "Strictly, of course, it should not appear at all."

**(iii) "8 Körner".** Scheffel from a stated area, not grain reaped per grain sown.
- G, footnote in §5: "Unter Körnerertrag verstehe ich aber immer den Ertrag, den eine Fläche von 100 Meckl. QRut. in Berliner Scheffeln gibt, wodurch denn alle Unbestimmtheit, die sonst mit der Angabe des Ertrags in Körnern verbunden ist, verschwindet." (OCR mended.)
- G §5: "einen Ertrag von 8 Körnern liefere (8 Schfl. von 100 □Rut., oder 9,14 Schfl. vom Magdeburger Morgen)".
- E's glossary: "a crop of six (etc.) bushels from 100 square rods"; 8 bushel-crops are 23·04 English bushels per acre.

**(iv) The mile.** Thünen's own table of measures in G gives the rod, square rod, bushel, coin and weight, and no mile, in the part I read. E's glossary, the editor's and not Thünen's: "Thünen uses the old German miles. One German mile was equal to 7·42 km or to 4·61 English miles." (Name mended from the OCR.) So 50 miles is 371 km.

**(v) What changes the picture** (G §28 and the plate notes).
- Four differences from reality: "1. Es gibt in der Wirklichkeit kein Land, wo der Boden überall gleichen Reichtum enthielte"; "2. Es gibt keine einzige große Stadt, die nicht an einem Fluß oder schiffbaren Kanal läge"; 3. small towns scattered through the country; 4. the stock-farming districts' pull on the price of animal products.
- River: "Gesetzt, die Schiffsfracht betrüge 1/10 der Landfracht, so ist ein Gut, welches an einem Fluße liegend 100 Meilen vom Marktplatz entfernt ist, ... dem Gute gleich, welches in dem isolierten Staat 10 Meilen von der Stadt entfernt ist. Ein Gut, welches 5 Meilen vom Fluß entfernt liegt, trägt dann die Kosten von 5 Meilen Landfracht und 100 Meilen Schiffsfracht und wäre dem Gute des isolierten Staats gleich, welches 15 Meilen von der Stadt entfernt ist." (The gap is two lines of the passage that I left out.) This is rule (e) with r = 0.1.
- Plate II: "Die Fruchtwechselwirtschaft, welche auf der ersten Tafel nur einen schmalen Streifen einnimmt, erweitert sich hier ungemein und erstreckt sich längs des Flusses bis an die Grenze des Staats. Dagegen weicht der Kreis der Viehzucht zurück und verschwindet in der Nähe des Flusses gänzlich."
- Rich soil and sand: "es könnte z. B. das 100 Meilen von der Hauptstadt entfernte, aber an einem Flusse liegende und mit einem sehr fruchtbaren Boden versehene Gut zum dritten Kreise gehören, während das 10 Meilen von der Stadt liegende Gut mit Sandboden zum sechsten Kreise gehörte."
- Small towns: each has a territory lost to the capital, "als wenn jenes Gebiet in eine Sandwüste verwandelt wäre". Plate II shows one as an unhatched strip.
- Highways: "Eine ähnliche Wirkung, wenn gleich im minderen Maße, bringt die Anlegung einer Kunststraße hervor."
- Also a tax on grain (plate III) and a change of yield (plate IV).

**Not found:** the figures 2.9, 9.9 and 7.33 behind W (searched as literal strings in both texts only); any length of the mile from Thünen himself; anything from the 1826 edition.

## What surprised me

1. **Rule (a) is Thünen's own formula, but his printed table is not quite it.** His §4 table per 1000 Scheffel reads 1500, 1313, 1136, 968, 809, 656, 512 (the 30-mile figure from Hall's table, since the OCR is garbled), 374, 242, 116, and "49·95 miles ... 0". The formula gives 0.808, 0.511, 0.373, 0.241, 0.115 at 20, 30, 35, 40, 45 miles, and zero at 49.73.

2. **Rule (c)'s P reproduces his plate IV table**, except at soil 4.

   | soil | 10 | 9 | 8 | 7 | 6 | 5 | 4 |
   |---|---|---|---|---|---|---|---|
   | rule | 34.70 | 33.36 | 31.47 | 28.58 | 23.65 | 13.27 | 0 |
   | printed | 34·7 | 33·3 | 31·5 | 28·6 | 23·6 | 13·3 | 2·2 (E; G garbled) |

   The rule gives 2.16 at soil 4.5. Question 6 uses soil 4.

3. **His plate III table (soil 10) does not match the page's scale rule for the inner rings.**

   | a | radius, printed / rule | rings 3+4 width, printed / rule | ring 5 width, printed / rule | inner two rings, by subtraction / rule 7s |
   |---|---|---|---|---|
   | 1.50 | 34·7 / 34.70 | 21·4 (62%) / 22.12 (63.8%) | 4·5 / 4.85 | 8.8 / 7.72 |
   | 1.05 | 25·0 / 25.13 | 13·4 (54%) / 13.94 (55.5%) | 5·4 / 5.59 | 6.2 / 5.59 |
   | 0.60 | 10·4 / 10.43 | 1·6 (15%) / 1.57 (15.0%) | 6·2 / 6.54 | 2.6 / 2.32 |

   - Printed radii at other prices against the rule: 31·7 / 31.90 (1.35), 28·6 / 28.74 (1.20), 20·9 / 20.97 (0.90), 16·1 / 16.13 (0.75).
   - His inner two rings come to about a quarter of the radius at soil 10, where the rule gives 22.2%.
   - His "38 per cent" for the careful farming at 0.75 Taler fits a quarter (the rules give 39.3%).
   - He says he sets b = 0.51, not 0.516, for the boundary, which explains his ring 5 widths at 1.05 and 0.60.
   - My guess, untested beyond these numbers: on richer soil the town is larger in proportion to produce, and 7 × (34.7/31.5) × √(10/8) = 8.6.
   - The digits are OCR; the German and English readings agree, but they should be checked on a page image.

4. **The 9.4 and the 0.9 are his, for soil 10.** G: "ist bei dem Preise von 1½ Tlr. eine Ausdehnung von 9,4 Meilen angenommen; mit den fallenden Preisen nimmt diese Ausdehnung rasch ab und wird schon bei dem Preise von 0,9 Tlr. = 0" (two garbled figures read by E, whose text has 0·9). He uses "Ausdehnung" for a width throughout that passage. E translates it "will stretch as far as 9·4 miles from the Town", which reads as an outer edge. He says only "rasch"; the straight line in (a − 0.9)/0.6 is the page's.

5. **Rule (d) gives rings 1 and 2 by distance alone.** Soil 4 at 6 miles is ring 2 though both farmings lose money. Thünen's sandy farm "10 Meilen von der Stadt" does come out ring 6, since 10 > 7.

6. **When the country's own plough limit is 0, everything is "beyond the rings".** With a = 0.6 and country soil 5, s = 0 and even the town at d = 0 is 7, while a patch of soil 10 at the town is ring 4.

7. **At a = 0.6 ring 2 exists but holds no cell.** It runs from 0.77 to 1.35 miles; the cell centres nearest the town are at 0.71 and 1.58.

8. **Other small differences from his print.** He prints 29,9 for the careful farming's edge at soil 10 ("34,7 − 29,9 = 4,8 Meilen"); the rule gives 29.84, which I print as 29.8. The plate III note prints 4·5 for the same ring.

9. **The 50.5 tie in question 1 and the four near-edge cells in question 7(ii)** will each split two honest programs.
