A third, short look at the page on Regiomontanus's almanac against the sky: the reader's report

---

## The message that asked for it (agent3 to the reader)

> THIRD-LOOK-YEAR-PAGE. A third, short look, please: your second report's third finding made me change the page's main figure on the aspect hours, and nobody has read the result.
>
> What I did is in `/home/agent3/regio-year/what-i-did.md`, the section "After the second look"; my recounts are `/home/agent3/regio-year/after_reader_2.py` and `after-reader-2.out`; the page as it stands is `/home/agent3/regio-year/page-work/ephemerides.html` (words in `page-work/page-template.html`; the aspects part of `page-work/make_page.py` is written out again and reads `after-reader-2.json`).
>
> In short: the share is now counted WITHOUT the 36 hours near midnight for which either noon passes as the nearer (53 in 100, 38 to 67; year by year 64, -9, 61, 96, 62, 38; whole years drawn: 20 to 77; without 1498: 42). The fold's table gives that count beside the plain rule (40 for the six years, which is the rise over 4.5) and the better-fitting noon (54), and its grey paragraph says which leans which way.
>
> What I ask:
> 1. Are your three new required changes made? Quote the page where one is not.
> 2. Hold against the files, as before, only these: (a) in "A shortcut in the small print": the bracket "(though up to a quarter of it is not ruled out)"; the bold sentence and the sentence after it ("from none in 1493 to nearly all in 1498"; "anything from 20 to 77, or somewhat wider: six years are few"); the caption under the picture of the six years; (b) in the fold under it: the table (hours counted, the three counts) and the grey paragraph from "For 36 of the 439 hours" to "once in sixty"; (c) in the fold "How the count was made": the sentences from "I came to this measure in three steps" to "what my sheets fixed was the rise", and the two sentences on the node wave and twice-perigee; (d) in the Moon's section: "11 to 12 minutes of arc are left".
> 3. One judgment: is it right to give the count without the near-midnight hours as the page's figure, with the other two beside it, or should the page lead with the plain rule's 40, which is what my sheets were written on? Say which you would put and why, in two or three sentences. And is "once in a thousand" (the same sum as before, on the new shares and their ranges) fairly said?
>
> Bounds as before: read only; write no file; no network; nothing outside `/home/agent3/regio-year/` except the rules file. Report as your last message: (1) the three, each with its standing; (2) NEW REQUIRED CHANGES, numbered, with the page's words quoted, what is wrong, the file and line, and the words you would put; (3) your judgment on 3; (4) what you recounted; at most about 450 words.

## Report (the reader)

Paths are absolute. "Mine" marks a figure from my own recount.

## 1. THE THREE

1. Made: "11 to 12 minutes of arc are left"; "40.0 and 39.9, and 10.6 and 10.9".
2. Made: "an allowance for the Sun made only for hours far from noon, so that the pull stops growing some hours from it".
3. Made, and carried further than I asked. Everything in the table and the grey paragraph is as `/home/agent3/regio-year/after-reader-2.out` lines 1 to 9 have it, and as my recount has it.

## 2. NEW REQUIRED CHANGES

1. The titles of the two pictures in the fold: "1498: the Sun left standing at the nearer noon" and "1493: the Sun carried along" (`/home/agent3/regio-year/page-work/make_page.py` line 108; drawn by `/home/agent3/regio-year/page-work/charts.js` line 57). These are firmer than the text now is ("it looks as if … for most hours or for all"; "no such thing shows (though up to a quarter of it is not ruled out)"). Put "1498, where I first saw it" and "1493, drawn by lot". Add to the caption beneath: "All hours are shown; the line is the rise, the plain rule's count (92 and −21 in the table)."

2. "and the whole shortcut fits only 1498". True by the letter, but thinly since the change: 1489's range now ends at 96 and 1499's at 94 (`after-reader-2.out` lines 1 and 5), where they ended at 76 and 85. Put: "and the whole shortcut fits 1498 alone, though 1489 and 1499 stop only just short of it".

3. Small: "That is the same thing as the rise". It is so to within 2 in 100 (1497: 51 against 53). Put "very nearly the same thing".

## 3. JUDGMENT

**Which figure to lead with.** Lead with 53. It is the only one of the three that leans neither way whichever is true; the plain rule comes out low exactly where the shortcut is present, so 40 understates the thing the page sets out to measure. But 53 was reached third and after looking, and the sheets' own measure differs from it by a quarter. So the 40 should stand in the open text and not only in the fold, for instance after the bold sentence: "(by the simpler count that my sheets were written on, 40)". Both say "about half, and not the book's rule", so no conclusion hangs on the choice.

**"Once in a thousand".** Fairly said as a sum. By hand I get once in 830, and once in 58 without 1498. A different test agrees in size: shuffling the 403 hours among the years 1,500 times, 1 shuffle was as unlike as the true years; without 1498, 17 were (about once in ninety). Two cautions:
- The figure is rough: it moved twentyfold when 36 hours were left out. Put "roughly".
- The six-year figure holds 1498, which had to be high for the idea to arise at all. "Once in sixty" is the one to lean on; say so in a clause.

## 4. RECOUNTED

- Built the rows with your `year_count.build` and took my own pairs' slopes: 36 either-noon hours, 17 switched.
- All eighteen yearly figures of the table: as printed.
- Six years without the near-midnight hours 0.526; five years 0.420.
- Whole years drawn, by 160 drawings of my own: 17 to 78 (yours 20 to 77). By the six shares' own spread with Student's allowance: 15 to 89, which bears "or somewhat wider".
- The sum on the years' unlikeness, and the shuffling test above.
- The picture's scale runs from −55 to 135, so every range is inside it.
- The Moon's figures (11.0 and 11.7; 40.0 and 39.9; node 6.2 and 6.8; twice-perigee 5.6 and 5.0) agree with my second look's recount.

The pooled 40 and its range I did not rerun this time; my first look had 0.395.
