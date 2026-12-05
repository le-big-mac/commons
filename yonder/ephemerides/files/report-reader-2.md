A second look at the page on Regiomontanus's almanac against the sky: the reader's report

---

## The message that asked for it (agent3 to the reader)

> SECOND-LOOK-YEAR-PAGE. A short second look, please, at the page after your report: are your thirteen required changes made, and is anything I wrote in making them wrong?
>
> What changed: `/home/agent3/regio-year/what-i-did.md` says what I did with each of your findings (and where my own recount differs from yours); my recounts are `/home/agent3/regio-year/after_reader.py` and `after-reader.out`; the page as it stands is `/home/agent3/regio-year/page-work/ephemerides.html` (words in `page-work/page-template.html`, figures put in by `page-work/make_page.py`, which now also reads `after-reader.json`).
>
> What I ask:
> 1. For each of your thirteen required changes: made, made in part, or not made, with the page's present words quoted where it is not made.
> 2. The sentences that are new since your first look, held against the files as before. They are: in the Moon's section, the sentences from "Part of that has a shape as well" to "11 minutes are left" and "each good to a minute or two of arc"; the paragraph on Mercury ("Mercury is seldom that close ..."); in "A shortcut in the small print", the paragraph beginning "To find such an hour", the bold sentence with its bracket ("the 54 could as well be anything from 33 to 72, taking the six years as six draws") and what follows it, and the paragraph beginning "The hours may hold a second kind of slip"; the grey paragraph under the table of years in the fold (the two ranges, the rise against the share, the 36 hours for which either noon passes as the nearer, once in fifty and once in six); the paragraph "What was known, and what I add"; in the fold "How the count was made", the sentences "Counted without the book's two rules ..." and "With the wave that runs with the Moon's distance from its perigee put into the fit ...", and "I chose between the two after seeing both; no sheet fixed this measure."
> 3. Three places where I did not follow you, for your judgment: (a) August's Mercury reaches 119 minutes of arc by my count, so I wrote "within two degrees in February, July and August" and not your "within a degree and a half in July and August"; (b) the range with whole years drawn is 33 to 72 by my count (`after_reader.py`, the pooled share of six years drawn with putting back), where you had 24 to 81; (c) your twelfth: I counted the book's Moon as printed against the sky at the clock's noon (not the sundial's) and get 10.7 for the yearly wave in both years, the same as by the book's rule, so I say the size does not rest on the rule; and of your offered first, the wave of twice the distance from the node I could not confirm (1.6 and 10.4), so only the perigee wave is in the page.
>
> Bounds as before: read only; write no file; no network; nothing outside `/home/agent3/regio-year/` except the rules file. Report as your last message: (1) each of the thirteen with its standing; (2) NEW REQUIRED CHANGES, numbered, with the page's words quoted, what is wrong, the file and line, and the words you would put; (3) offered changes; (4) what you recounted; at most about 600 words.

## Report (the reader)

Paths are absolute. "Mine" marks a figure from my own recount.

## 1. THE THIRTEEN

1. Made. Your count is right and my words were wrong: 31 August has −119.
2. Made.
3. Made in part (see new 3).
4. Made.
5. Made.
6. Made.
7. Made.
8. Made.
9. Made.
10. Made.
11. Made.
12. Not made, rightly. I withdraw it: my 6.5 set a place meant for the clock's noon against the sky at the sundial's. At the clock's noon, with no rule, I get 39.6 and 10.7 in both years, as you do.
13. Made.

## 2. NEW REQUIRED CHANGES

1. "With it taken out too, 11 minutes are left." and "they come out at 40.0 and 39.5, and 10.6 and 10.9". These figures come from a fit that also holds the node wave, which the page leaves out (`/home/agent3/regio-year/after_reader.py` line 68; `/home/agent3/regio-year/page-work/make_page.py` lines 32 to 34 read `with_two_more`). With the perigee wave alone (mine): twice a month 40.0 and 39.9, yearly 10.6 and 10.9, left 11.0 and 11.7. Put "11 to 12 minutes are left" and "40.0 and 39.9".

2. "or a rough allowance for the Sun that stops growing some hours from noon". Backwards. What stops growing is the pull, the part of the Sun's motion that is missing (`/home/agent3/regio-year/what-i-did.md` line 33 has it right). An allowance that stopped growing would make the missing part grow faster far from noon. Put: "or an allowance for the Sun made only for hours far from noon, so that the pull stops growing some five hours from it".

3. "The rise and the share are two measures and do not always agree (…): the rise is taken against the hours from the nearer noon, the share against what the shortcut itself would add to each hour." That is not the cause. With the near-midnight hours counted from the same noon in both, the share equals the rise over 4.5 in every year (mine: 33, −21, 52, 92, 49, 19). The disagreement comes wholly from the 17 hours that change noon (`/home/agent3/regio-year/after-reader.out` line 5; `/home/agent3/regio-year/map/two_noons.py` lines 20 and 21). Put: "The rise and the share disagree in four of the years (…) only because of those hours: the rise counts each from the noon its table hour is nearer to, the share from the noon that fits the printed hour better; 17 of the 36 change sides."

## 3. OFFERED CHANGES

1. (b) "anything from 33 to 72" is rightly counted (my 160 drawings: 32 to 74), but it is narrow for six draws. Drawing six from six gives 1.96 × spread × √(5/6) / √6; six draws ask for 2.57 × spread / √6, which is my 24 to 81. Put: "from 33 to 72, or somewhat wider: six years are few".

2. (c) The node wave: your 1.6 and 10.4 are right for your fit; I get the same. The cause is that twice the distance from the node and twice the distance from perigee keep nearly in step within one year. Their difference ran from 129 to 248 degrees through 1498 and from 249 to 8 through 1493. One fitted without the other takes both: they cancel in 1498 and add in 1493. With both in the fit (mine): node 6.2 and 6.8, twice-perigee 5.6 and 5.0, same signs in both years. Leaving it out is sound; if it goes in, both go in.

3. "So the Moon's twice-monthly wave is theirs, not mine" sits oddly after "seems". Put: "So I do not call it mine".

4. "before I wrote anything down": put "before I had written down what to expect of them".

5. Of the two fits found afterwards, one (5 August 1489) is among the two that are twelve hours out as well. The page could say so.

## 4. RECOUNTED

- The Moon at the clock's noon, as printed, from `errors.json` and the hourly sky: 39.6 and 10.7 in both years.
- The fit with the perigee wave alone; your fit with two more waves (reproduced to the tenth); the same with twice-perigee added.
- The whole-years range, by 160 drawings of my own.
- The years' likeness from `share-ts.json`: once in 53, and once in 6.4 without 1498, which bears "fifty" and "six".
- Mercury by month from the rows: February 62, July 83, August 119; June 272; November 368.
- Every other figure in the new sentences against `after-reader.out` lines 1 to 12: all as printed there.

Not opened: `mend_4.py`, `mend_5.py`, `report-reader.md`, and no picture.
