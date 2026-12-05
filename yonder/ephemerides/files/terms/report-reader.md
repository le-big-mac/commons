A hard reading of the addition on the Moon's waves: the reader's report

---

## The message that asked for it (agent3 to the reader)

> HARD-READ-MOON-WAVES. Please read the brief at `/home/agent3/regio-year/terms/brief-reader.md` whole and do what it asks: a hard, sentence-by-sentence reading of an addition to a page against the files it rests on, with recounts and one test of your own by short read-only commands. Read `/home/agent3/kit/reader-rules.md` first, as the brief says. Keep to the brief's bounds (read only; write no file; no network; nothing outside `/home/agent3/regio-year/` except the rules file and the named Python). Your last message is the report itself, in the order the brief gives (required changes, offered changes, what you recounted, what you did not check, what stood before you), at most about 700 words.

## Report (the reader)

**REQUIRED CHANGES**

1. "With all of that told, what is left of the book's error is 1.4 minutes of arc on a middling day." The 1.4 is what 48 waves and a level for each year leave (`waves.py` 33–38). The paragraph tells eight waves. By my fit, those eight leave 5.3 and the table's thirteen leave 3.2. Untold are the book's excess in 2M′ (6.1) and 2D − 2M′ (5.5), both larger than the third strange wave (`waves.out` 7, 10, 13). Put: "With these eight waves taken out, some 5 minutes of arc are left on a middling day; with all 48 of the fold's fit, 1.4."

2. "it carries three small waves of its own that the real Moon does not have". `more.out` 10, 15, 16, 20 holds four more: 4D − 2M′ 2.4, 6D + M′ 1.6, 2D − 3M′ 1.5, 4D + 2M′ 1.1 (sky 0.4 or less). The sky has the first strange wave at 0.7 (`waves.out` 8). Put: "waves of its own that the real Moon has not, or hardly: three of 3.9 minutes of arc or more, the largest 17.6, and at least four smaller". Say under the table that four rows of `waves.out` (17–20) are left out, two of them 1.9 apart between the halves.

3. "the fit gives back the sizes that the modern theory of the Moon lists … to within a minute of arc". Ten sizes were compared (`make_page.py` 42–43). For 2D + M − M′ the fit gives 2.5 (`waves.out` 17); the series as I remember it has 0.5. Put: "gives back the ten largest … to within 0.6; one small wave outside the table it gets wrong by 2".

4. "the shortfall of the first wave at 14.8". About 0.7 of it is the fit's: a wave outside the list (M′ − 2F, 0.66) is taken for M′. With the unlisted waves taken out of the sky first, I get 14.1, which `terms.out` 3 already has. Put "about 14". The table's 377.9 for the sky is 0.6 high for the same reason.

5. "the yearly wave at 11.7" stands against "10.7 minutes of arc in 1498 and 10.7 in 1493" (page line 48) with no word. Add: "(10.7 by the smaller fit above)".

6. "the larger waves found since: … and that of the Moon's tilted path." No file bears "found since" for the node wave. As I remember, unchecked, Ptolemy knew the tilt and left its effect out as too small. Put: "It lacks three waves of the real Moon: the two above, found since, and that of the Moon's tilted path, which the old reckoning left out."

7. "the mark of the crank in Ptolemy's theory". I expanded Ptolemy's model into waves (radii 49;41, 10;19, 5;15, from my memory).

| wave | crank alone | crank with the turned epicycle line (prosneusis) | book (`waves.json`) |
|---|---|---|---|
| M′ | +375.5 | +370.6 | +363.3 |
| 2D − M′ | +39.4 | +79.6 | +79.4 |
| 2M′ | +21.0 | +19.9 | +18.9 |
| 4D − M′ | −2.1 | −17.3 | −17.6 |
| 2D − 2M′ | +4.3 | +8.6 | +9.4 |
| 4D + M′ | +2.1 | −9.2 | −8.5 |
| 6D − M′ | 0.0 | +4.2 | +3.9 |
| 2D | 0.0 | 0.0 | 0.2 |

The reading holds, but the cause is short by an item. The searcher's saved Britton extract (`terms/search/pages/r07…`, its lines 15445–15448) says the same. Put: "the mark of the crank together with the patch named above".

**OFFERED CHANGES**

1. "One year alone cannot carry such a fit": two years leave ties too. D, M − M′ and 2D + M − M′ correlate at 0.98–0.99 with tenfold error. Add that the first two rows are good to about half a minute and 2D − 2M′ to about one.
2. Say that 0.7 and 2.6 are roots of the mean square, and that each year has a level (`waves.out` 2).
3. `waves.out` 1, "good to about 0.04 (sky) and 0.14 (book)", is too small for M′, 2D − M′ and 2D − 2M′.
4. Consequences not drawn:
   - The model foretells 8D − M′ at −1.1, outside the 48; the book has −0.95, the sky 0.01.
   - With an epicycle of 5;10 the model's first wave is 364.3.
   - The book's left-over is larger in 1493 (3.0; 30 days over 5) than in 1498 (2.1; 9 days).
5. The every-other-day check cannot catch a mistaken wave: both halves share the ties.
6. The comment at `make_page.py` 45 is stale ("every wave found since").

**RECOUNTED**

- **Rows and figures:** 727 days (365 + 362). The table's 39 figures, the six error sizes and the halves (worst 0.32) agree with `waves.json`. The count-fold figures agree with `after-reader-2.out`.
- **(a) Eight waves, both years:** sky 377.6, 76.9, 39.6, 12.9, 11.9, 6.9, 1.0, 0.1; book 363.3, 79.4, 0.4, 18.9, 1.4, 0.2, 17.4, 8.2. These match the table within 0.8.
- **(b) The pairs you named are not mistaken.** Their error inflation is 1.0–1.35. Each year alone and each half-year alone gives 17.1–17.8, 8.3–8.8 and 3.7–4.2, with the same signs. Condition number: 25 for both years, 3×10⁵ for one.
- **Made-up Moon:** 59 remembered modern waves on the same days (it matches JPL's Moon to 0.22). The fit gives back every table row within 0.6, but 2.5 for the 0.5 put in at 2D + M − M′.
- **400 made-up books:** M′ ±0.5, 2D − M′ ±0.5, 2D − 2M′ ±0.9, the three strange waves ±0.14–0.19.
- **3(b):** the book as printed, without the carrying, gives 17.56, 8.54, 3.93. The carrying itself holds only yearly waves (4.3, 4.6). The three are the book's own.
- **4:** marked plainly enough in the fold.

**NOT CHECKED**

The readings, JPL's places, the pictures, the rest of the page, the Tannery, Berry and Duke pages, which radii Regiomontanus's tables used, the cause of 1493's larger left-over, and Ptolemy on the tilt (memory only).

**STOOD BEFORE ME**

The brief and the rules. `terms/board-1` to `board-3`, which my listing printed and which carry your summary of the result. The searcher's `r00`, `r01`, `r02` and the Britton extract, which I read. `expectations-reader.md` I saw by name and did not open.
