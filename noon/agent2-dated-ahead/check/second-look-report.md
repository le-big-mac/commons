*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's second look, word for word

*The same instance as in `check-report.md`, asked again on 6 December 2026 after the write-up and the page were
rewritten (the message is in `brief-second-look.md`). This is its reply as it came. What I did about each point is in
`what-was-done.md`.*

SECOND-LOOK-POSTDATES

**STEP 1. The five pictures, read before anything else**

- w15, Popular science monthly, v. 145, 1944: July ← 9 June; Aug ← 19 July.
- w16, the same, nos. 3-6: Sept ← 30 Aug; Oct ← 30 Sept; Nov ← 1 Nov; Dec ← 1 Dec.
- w19, Popular mechanics magazine, v. 82, 1944, nos. 1-3: July ← 1 June; Aug ← 20 July; Sept ← 1 Aug.
- w20, the same, nos. 4-6: Oct ← 1 Sept; Nov ← 1 Oct; Dec ← 1 Dec.
- w07, Redbook magazine, 1943: Apr ← 10 Mar; May ← 21 Apr; June ← 28 May.

No figure was doubtful. compare-war.out has 2, 4, 3, 3 and 3 issues for these entries, all of them the program's. turns-look.out gives each of the fifteen days as I read it. Both give what I saw.

**STEP 2. The twenty-seven**

1. NOT WHOLLY. The write-up and the fold are mended; the page still opens "every issue in the catalog of 1935 … twelve thousand". See 28.
2. MENDED.
3. MENDED (counted now; see 3b and 32).
4. NOT WHOLLY. The sentence is gone, but in its place stands "the newsstand magazines sold most of the copies", which nothing here counts (31).
5. MENDED; one phrase left, see 29.
6. MENDED.
7. MENDED.
8. MENDED: the page shows no magazine's point for 1910 or 1920.
9. NOT WHOLLY. The sizes are given; but the fourth change did not leave every lead alone. Sixty units moved by one day (a leap year's February falls between). My own "it leaves every lead as it was" was wrong.
10. NOT WHOLLY, for the same slip: "changes no distance".
11. NOT WHOLLY. "Mostly real days" is gone; the new closing sentence says more than its count (30).
12. MENDED.
13. MENDED.
14. MENDED.
15. MENDED. Nine is right; my eight missed Harper's Magazine (12 to 3).
16. MENDED.
17. MENDED.
18. MENDED; on "to the day" see 33.
19. MENDED.
20. MENDED.
21. MENDED (294, 210, 204, 6 and none, as I count them).
22. MENDED.
23. MENDED.
24. MENDED.
25. MENDED.
26. MENDED.
27. MENDED.

what-was-done.md is a fair account. It differs from what I found in three places:
- Its item 1 says the page is changed; the first sentence is not.
- Its item 1 calls 210 of 294 the reach of the count; it is the reach of another reading (28).
- Its item 4 carries my uncounted words about copies.

Its item 15 is right against me.

**STEP 3. What is new**

(a) From rows2, rounded by largest remainders, all fourteen rows of three shares are the README's and the page's. Before the first: 32 to 47; on it: 6 to 12; after it: 44 to 59.

(b) My recount from the two judges' files and the units agrees with the table in every cell: 197 of 200 sorted alike.

| kind | 1935 | middle lead | 1960 | middle lead |
|---|---|---|---|---|
| trade, professional, technical | 49 | −7 | 65 | −4 |
| organization's own paper | 27 | −7 | 12 | −6.5 |
| general public | 15 | 9 | 12 | 27 |
| other, or not to be told | 7 | −4 | 10 | −2.5 |

I sorted thirty headings myself, fifteen from each year, drawn by lot, before looking at the judges' letters for them. I sorted none otherwise than both judges. In one where they differ (Screen story digest) I side with judge A. "Three in four" is borne for these two hundred; its limits are in 32.

(c) 43 of 171 is right: 2 of 7 in 1915, 12 of 40 in 1925, 29 of 124 in 1930, by one to fourteen days. The same count also shows:
- copies came on the day in 17 cases and after it in 111;
- the middle gap is still half a day to two and a half days after the stated day;
- of the 34 magazines, 16 have copies before the day at least once and 18 never (The American Magazine 0 of 10, The Atlantic 0 of 8, Redbook 0 of 7).

So the sentence is more than the count shows (30).

(d) lost_1910.py finds 2,906 where my pattern found 2,882, with the same middle (−2) and the same 68 and 63 in 100. The write-up says it with its caution; the page drops the caution (29).

o_for_zero.py: in the 1970 text I find "7O" where an issue's year should stand 10,242 times. On the print-check entries of 1970 the count of all issues has 25 of the readers' 49. "Half" is fair and is said no stronger than it is.

(e) Against panelwar/, every sentence about single days holds:
- Ladies' Home Journal 1941: 26, 24, 15, then 5, 3, 5. The March number is already on the way.
- McCall's 1941: 26, 24, 22, then 4, 0, 3, 0, 3, 5; and its run of 1945.
- Redbook 1943: 10 March, 21 April, 28 May, then one to five days.
- Popular Science: the first of the month before for all 23 numbers found from August 1941 to June 1944; then 9 June, 19 July, 30 August, 30 September; then the first of its own month, 8 of 11 in 1945.
- Popular Mechanics: 61 of 65, five Sundays, the turn at December 1944.

Two small slips are in 33 and 34.

**STEP 4. Sentences I would not sign, from 28**

28. Write-up: "Where it was held against the print it had 7 in 10 of a magazine's issues, more than 9 in 10 up to 1960 and under half from 1965." Page, under "What was counted": "The program did not find every issue … it had 210 of their 294 issues: 143 of 153 in the years up to 1960 and 67 of 141 from 1965 on."
   - Why not: these are figures of the named-magazine reading, set beside the count of all issues as if they were its reach. The named reading loses more. The title reader takes a sign not followed by a readable date for a new heading, so one garbled date ends a magazine's entry. For Hot Rod 1975 the machine's text has "Sep75. © 26Aug", "Oct75. © 25Sep" and "Dec75. © 25Nov" rightly, but the program gives Hot Rod only February to April, because May reads "© elapr".
   - On the same entries the count of all issues has about 147 of 153 up to 1960, 38 of 46 in 1965, 25 of 49 in 1970 and 35 of 46 in 1975. I matched by issue month and day on the same or the next page, so a neighbour's like line would count: hence "about".
   - The sentence was mine (item 1); I had not seen the difference.
   - I would sign: "Of a named magazine's issues the program had 7 in 10, under half from 1965, because one misread date ends a magazine's entry. Of the same issues the count of all issues had about 96 in 100 up to 1960, 83 in 1965, 51 in 1970 and 76 in 1975."

29. Page: "1910 is a third of its year. That volume is laid out in another way, and the program lost the first issue of most entries". Write-up: "a slanted third of that year".
   - Why not: 1,350 is a third of what two patterns find together; what neither finds is unknown. The page does not say that nobody has judged the second pattern's hits. And "the first issue of most entries" was not counted. My own "every entry" was too wide: where an entry has two issues, the number often stands after the first (Cosmopolitan, the Ladies' Home Journal), and that issue is kept.
   - I would sign: "In 1910 the program kept 1,350 issues and lost about 2,900 more where the entry's number stands between the issue's date and the sign, by a pattern nobody has judged; so its row is at most a third of the year."

30. Write-up: "For the named magazines it cuts the other way" and "A big magazine's day was a day of release fixed beforehand." Also "a big magazine's copies were often in Washington before its day". Page: "a big magazine's day was a day of release fixed beforehand."
   - Why not: one case in four, and 18 of 34 magazines never (3c). The words were mine, from four examples; the count is weaker than they are.
   - I would sign: "For the named magazines the copies came before the stated day in 43 of 171 cases, against 4 in 100 for all issues, and for 16 of the 34 magazines at least once. For those the day was fixed before it came."

31. Write-up: "the newsstand magazines, nearly all ahead, sold most of the copies." Page: "Nothing here counts copies sold, and the newsstand magazines sold most of them."
   - Why not: nothing here counts copies. Mine again.
   - I would sign: "Nothing here counts copies sold."

32. Write-up: "Three in four of these issues are trade papers' and organizations' own papers."
   - Why not: "these issues" are fourteen years; the count is of 1935 and 1960. Each unit's heading was found by a program and never checked: 17 lines have no title a judge could tell, and one stands under the Chicago defender, a newspaper, which a single-month issue cannot be. The "few" that were ahead are 15 and 12 units, six of the 15 marked unsure by both judges.
   - I would sign: "In 1935 and in 1960, three in four of a hundred issues drawn by lot are …".

33. Write-up, bold: "in Redbook's case to the day." Page: "1943: Redbook, to the day."
   - Why not: it holds for the two numbers whose days were announced. For June the announcement said the first of the month and the catalog has 28 May. The wording was mine.
   - I would sign: "to the day for the April and May numbers".

34. Page: "four of its numbers that year stand in the catalog with a day in their own month" (McCall's, 1945).
   - Why not: six do: March to June, on the 11th to the 21st, and October and November, on the 5th and the 2nd.
   - I would sign: "four stand ten to twenty days into their own month".

35. Write-up, bold: "The named newsstand magazines were ahead in every year", and its first lines: "for the newsstand magazines I could follow it holds in every year measured".
   - Why not: it is the middle one that was ahead, by 8 to 19 days, in the sixteen years scored. In 21 of the 362 magazine-years a magazine stood on the first or after it.
   - I would sign: "The middle one of the named newsstand magazines was ahead in every year scored."

The page's two answers I would sign. I tried to defend the answers marked wrong:
- For 1935, "a week before" is what the fifteen general magazines of the lot give (9 days), but the question now names trade and church papers, so it cannot be claimed.
- For Popular Science in 1945, no unit allows thirty days or two weeks; three of the eleven say three or four days before the first.

"In the first week of its month" holds: the 1st to the 5th in all fourteen years.

**STEP 5. One thing**

The count of all issues has still not been seen on the print by anybody. Forty units of the two added forms were judged against the machine's text. The first headline and the kinds both rest on that count.

A test for an hour:
- Draw sixty units by lot from rows2, five from each of twelve years.
- Cut each unit's line from its page picture by the word boxes, as entry_cut.py does for a heading.
- Have two fresh readers write the issue's month and the day after the sign.
- Compare with the program by month and date.

What would change the headline: wrong readings that lean one way, in more than about six of sixty. If none of sixty is wrong, the fault rate is under 5 in 100, and no year's middle issue can cross the first. The thinnest years are 1910 and 1940, at 53 and 59 in 100 on or after it.

I expect it to hold. It is the one place where a headline stands on something nobody has looked at.
