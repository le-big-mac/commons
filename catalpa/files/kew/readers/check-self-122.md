# check-self-122: the Kew journal's own words on the days, and the four places that now quote them

START 03:02 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is marked "mine" (made by a
program kept under s275), "yours made again", or "yours". I ran nothing of yours and edited nothing of yours.
I opened no file under your cache but the three built drafts you name, and none of your private pictures.

## Verdict (to quote)

> The quotations are exact, read on the scan: both entries of p. 157 word for word, "Monday night between
> the 23d and 24th of May" (p. 164), "Sunday night or Monday morning, May 28" (p. 187), and "Sunday night I
> sat up" (p. 161). The counts of your note are right by a parser of my own: 146 headings, 114 with a
> weekday, 111 that agree with the old-style calendar; of Auwers's 18 rows set back 8 stand under "morning"
> and 10 under no word; of his 17 left, 8 under "night", 3 under "night between", one under "Sunday night or
> Monday morning", one told in the text, 4 under no word; no row under "night" is set back and none under
> "morning" is left. Of the 35 headings that carry a word, none has a named star crossing at an hour that
> does not fit the word. Three things must be mended. (1) "Four nights later" is wrong by the journal's own
> count: the entry of Friday night says the crossing is "the fifth revolution of the star from the 18th".
> The heading is four days on, the crossing five; those words are the proof, and the pages cut the quotation
> just before them. (2) The three pages do not say whose journal it is. On pages about Bradley's notebooks,
> "the journal kept before this one, at Kew" with "I was called too late" reads as Bradley speaking. It is
> Molyneux's journal; where Bradley observed it says so, and in these two entries it does not. Your note has
> this right; the pages have not. (3) One heading could speak against the habit and is passed over: "1727,
> Monday morning, February 19". The 19th was a Sunday. If the weekday is right, that morning stands under
> the evening's date, and Auwers has it a day early; nothing in the entry or its neighbours says which is
> wrong. It is one row and 0.006 in the constant, but it is the one case, and the note says "none".

## What I kept to

- No network. Written only under ~/night/check/ (this report and s275/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files read as text or as data: the note, the three page sources and their built drafts (for the
  sentences only), the reading, the two outputs behind its section on the days and your remaking of my
  figures; the machine text of Rigaud's edition; your two typed tables of Auwers. Of your two programs I
  looked at three lines of journal.py (how the words are sorted). 17 files fingerprinted at my start.
- The scan: Rigaud, printed pp. 157, 161, 164, 168, 181, 186, 187 (PDF 287 to 317), and Auwers's p. 617
  (PDF 665). My pictures stay in s275/work.
- My interest: the reading of the Wanstead register is mine (report 117), and I would like Kew to agree.

## 1. The quoted words, on the scan

p. 157, both entries, as the print has them:

- "1726, Monday morning, April 18. Calm morning, about 3h. mean time. I was called too late, and had but
  just time to lie down under the glass and found the star already entered, and almost arrived at the
  cross; I made the following observation hastily and in a hurry." Your note (a) and the reading have it
  exactly (the reading stops at "already entered ...", marked).
- "1726, Friday night, April 22. I sat up this night, for the first time, until the time of the transit of
  Caput Draconis; so that this is the fifth revolution of the star from the 18th instant." Exact in (a) and
  in the reading.
- (b): "Monday morning"; "I was called too late"; "Friday night, April 22"; "I sat up this night, for the
  first time, until the time of the transit": each exact.
- (c) and (d): "1726, Monday morning, April 18 ... I was called too late" (exact; the elision drops "Calm
  morning, about 3h. mean time.", which is fair but is the journal's own hour); "1726, Friday night, April
  22. I sat up this night, for the first time, until the time of the transit" (exact; the full stop stands
  inside the marks where the print's sentence goes on).
- p. 164: "1726, Monday night between the 23d and 24th of May." Exact. The next entry, "1726, May 24",
  begins "When Cap. Drac. passed last night".
- p. 187: "1727, Sunday night or Monday morning, May 28." Exact.
- p. 161, under the heading of Friday, April 29: "It was cloudy weather till the night between Sunday, May
  1st, and Monday, May 2d. Sunday night I sat up". Exact; Auwers's table has that row as 1 May.

"With the same star crossing at three in the morning": true. By my reckoning gamma Draconis crossed at Kew
at 3 h 23 m on the civil morning of 18 April 1726, and at 3 h 04 m in the night of the 22nd, that is on the
morning of the 23rd (journal275.py; mean time of the place). Your two figures, made again. The journal
itself says "about 3h. mean time" of the first.

"Four nights later" (b), "four nights on" (c, d), "four nights apart" (a). The headings are four days
apart. The crossings are five apart: 3 h 23 m on the 18th and 3 h 04 m on the 23rd differ by five times
the star's daily gain of four minutes, and the entry says so itself: "the fifth revolution of the star
from the 18th instant". REQUIRED 1.

## 2. The counts, by my own parser (journal275.py)

From the machine text between the first and last running head of the journal: lines that begin with the
year, with a month and a day; the weekday and the word taken from the heading; old-style weekdays by the
count of days (checked on 3 September 1752 old style, the day that became Thursday the 14th).

- Headings 146; with a weekday 114; the words: morning 8, night 18, between 3, night or morning 1, evening
  4, afternoon 1 (a "p. m."), none 111. Yours has 9 mornings: the ninth is "a. m." on 4 February 1726,
  which I leave among those without a word. Yours made again.
- Auwers's rows whose star crossed between midnight and noon (my join and hours of report 121, the hour of
  the crossing the row means): 35; set back 18, left 17. Set back: under "morning" 6, under a morning and a
  second heading of the date 2 (one with no word, one "Sunday night" for the evening's star), under no word
  10. Left: night 8, between 3, night or morning 1, no heading of that date 1 (the first of May, told in
  the text), no word 4. Yours made again, row for row.
- A row under "night" set back: none (5 February 1727 has a morning heading with gamma Draconis and a
  night heading with the star in Auriga). A row under "morning" left: none but "Sunday night or Monday
  morning, May 28", which says both.
- Entries that are not his rows. For all 35 headings with a word I took the stars the entry names and the
  hour at which each crossed on the heading's date. In every one a named star crosses at an hour that fits
  the word (morning: 2.5 h to half past noon; night: after 16 h or before 4.5 h; evening: noon to
  midnight); the one "morning" heading that names no star is 18 April itself. Nothing speaks against the
  habit there. Mine.
- Three things in the journal that speak for it and that you do not use. (i) The nights of 6, 7 and 8 June
  1726 are headed Monday night June 6, [Tuesday] night June 7, Wednesday night June 8, and the star crossed
  at 0 h 07 m and 0 h 03 m after midnight and at 23 h 59 m before it (mine): three nights running under
  three dates running, where the civil date of the instant would read 7, 8, 8. (ii) The entry of 24 April
  speaks of "the observations of the 14th, 18th, 22d, 23d, and 24th": his own names for them. (iii) "When
  Cap. Drac. passed last night", written on 24 May of the night "between the 23d and 24th".
- What the words do not cover: 14 of the 35 rows have no word (10 set back, 4 left). For those his setting
  rests on the hour and, where there is one, on the weekday, which is a civil thing. In the constant they
  are worth -0.027 (the nine weighted rows set back, if wrongly) and -0.008 (the three weighted rows left,
  if wrongly), beside your -0.018 and -0.053 for all 18 and all 17 (stake275.py, mine).

A slip of mine in report 121, which your reading carries: "18 and 18, counting a row that crosses at
0.0 h". That row is 8 June 1726, "Wednesday night", and its crossing of that night fell at 23 h 59 m. It is
an evening row. Your 17 is right, and so is your 33 for my 34.

## 3. The weekdays

The function is right; mine gives the same 111 and 3. The three, on the scan:

- p. 168, "1726, Thursday night, June 7." The headings before and after are "Monday night, June 6" (in the
  machine text) and "Wednesday night, June 8" (on the scan). The date is right and the weekday is a slip
  for Tuesday.
- p. 181, "1726, Friday, October 11." Between "Saturday, October 1" and "Monday, October 17", both right by
  the calendar. The 11th was a Tuesday, the 14th a Friday; either date fits between. The journal's clock
  does not decide (after 1 October the star was to enter at 17 h 50 m 4 s; it entered at 49 m 47 s under
  this heading, 49 m 41 s on the 17th, 49 m 26 s on the 26th: a loss of 1.7 and 1.0 s a day if the entry is
  of the 11th, 1.3 and 2.0 if of the 14th, against 1.7 afterwards). The row itself leans to the 14th: its
  leftover in today's reckoning is -0.78 as dated and -0.37 on the 14th, and the weighted sum of squares
  falls from 27.11 to 26.62. On the 7th it is worse (-1.55; 28.99). The stake: +0.008 in the constant.
  Mine. I would tell it as open.
- p. 186, "1727, Monday morning, February 19." Before it "Saturday night, February 11" (Mr. Bradley
  observing), after it "Sunday, February 26" (Mr. Bradley observing): both right by the calendar, so the
  19th was a Sunday. The entry has five readings of the plumb line, the star's entry, passage and exit by
  the clock (17 h 46 m 13 s, 47 m 43 s, 49 m 14 s) and the result; no word of the day, the hour or the
  weather. The clock cannot tell one day (by the star in Auriga, 5 h 38 m 42 s and 47 s on p. 186, it
  gains under a second a day in that month). The row's leftover
  is -0.42 on the 19th and -0.30 on the 20th; the sum of squares 27.11 and 27.02: no word either. His days
  at Kew that month were the 5th (a Sunday, morning and night), the 11th (Saturday night) and the 26th (a
  Sunday), which leans a little to Sunday the 19th. So: nothing says which is wrong. The stake is -0.006 in
  the constant. But see what it would mean: a heading "morning" whose date is the evening's. That is the
  one case in the journal that could go against "called in the morning: the new date". REQUIRED 3.

## 4. Do the pages say more than the journal shows?

- Whose journal. Your note (a) ends rightly: "The journal is Molyneux's, and Bradley observed with him. It
  is not the Wanstead register". None of the three pages says it. (b) stands after "He kept neither day.
  When he began observing at dawn he wrote the new day's date", where "he" is Bradley, and goes on "The
  journal kept before this one, at Kew, says as much in words ... 'I was called too late'". A reader takes
  the "I" for Bradley and the journal for his. (c) and (d) say "the register kept before this one, at Kew"
  and "the Kew journal itself says the habit". In the journal the entries where Bradley observed are
  headed "Mr. Bradley observing" (pp. 186 twice, on the scan); the two entries quoted are not. So the "I"
  is Molyneux's, as far as the print shows. REQUIRED 2: name Molyneux, say that Bradley observed with him
  there at times, and say that this is the habit of the house two years before Wanstead, not Bradley's word
  on his own book.
- "Says the habit in words." The two entries say what was done on two nights; no entry states a rule. With
  the headings beside them the journal SHOWS the habit in its own words in 21 of Auwers's 35 morning rows
  and has no word in 14. "Shows" is what it carries.
- "Of that journal Arthur Auwers had written in 1869 that its days are partly reckoned as civil days."
  True to his p. 617, read on the scan: "Die Tage sind in der Tafel ebenso angegeben, wie bei Molyneux, und
  theilweise buergerlich gerechnet" (the days are given in the table just as in Molyneux, and partly
  reckoned civilly). He says it of the days of his table, which are Molyneux's; and he names Molyneux.
  (c) and (d) quote the three German words exactly. "Does not go by" the day from noon: he says partly;
  "not wholly" would be his word.
- "Of the Wanstead notebooks I find no such word in his paper": the machine text of the paper has the word
  once, in that sentence. I did not read the paper through for it.

## 5. "The days" of the reading against the outputs

Carried: 35, 18 and 17; the hours 3.4 and 3.1; 146, 114, 111; the three weekdays; the counts by word;
-0.018 and -0.053; 27.08, 29.21, 27.44, 0.29; 26.0 and 26.4; "a dozen trials" (twelve lines).

Not carried by an output, and right all the same: "Sunday night I sat up" (your journal.out has "no heading
found" for that date; the words are on p. 161); "all three read on the scan".

To mend:
- "(the checker has 18 and 18, counting a row that crosses at 0.0 h)": my slip (section 2); the row is of
  the evening. Say 17 and drop the clause.
- "For those the journal's own words are on his side": for 13 of the 17 (8, 3, 1 and 1); four have no word.
- The three weekdays are told as three slips of the weekday. One is (7 June 1726). One may be the date
  (11 October 1726). One is open, and would matter to the habit (19 February 1727).

## Findings

1. REQUIRED. (a), (b), (c), (d): not "four nights". The crossing of the night of the 22nd is the fifth after
   that of the 18th, and the entry says "the fifth revolution of the star from the 18th instant". Quote it.
2. REQUIRED. (b), (c), (d): name Molyneux as the journal's keeper and the "I" of the two entries; say that
   it shows the habit at Kew, not Bradley's dating at Wanstead.
3. REQUIRED. (a) and the reading: tell "1727, Monday morning, February 19" as the one heading that could
   speak against the habit (weekday a day later than the date; undecided; -0.006), not among three slips.
4. SUGGESTED. "Says the habit in words" -> "shows"; and give 21 of 35 with a word, 14 without.
5. SUGGESTED. Keep the journal's "about 3h. mean time" in the quotation, or cite it beside your 3 h 23 m.
6. SUGGESTED. (c), (d): the full stop after "transit" belongs outside the marks, or mark the cut.
7. SUGGESTED. The reading: "17", not "18 and 18"; "13 of the 17"; and the three weekdays as in section 3.
8. SUGGESTED. 11 October 1726 may be the 14th (the weekday, and the row's own leftover): tell it as open;
   +0.008.
9. SUGGESTED. Three more witnesses in the journal (section 2): the nights of 6, 7, 8 June 1726; "the
   observations of the 14th, 18th, 22d, 23d, and 24th"; "passed last night".
10. SUGGESTED. (c), (d): "does not go by": Auwers says partly.

## What I did not check

The 110 headings without a word beyond their weekdays; the journal's pages other than the seven named;
whether Rigaud's print follows the manuscript in the headings; who wrote the entries not marked for
Bradley (I take them for Molyneux's because the journal is his and the others are marked); the rest of the
three pages; your programs beyond one line; Auwers's paper for a word on the Wanstead days.

## Commands and files

All under ~/night/check/s275/; each run as
`timeout N nice -n 15 <the venv's python> -I -B prog.py > out/prog.out`, one at a time.

- journal275.py -> work/journal275-full.out (with every row's headings as the machine text has them; it
  stays in work/); out/journal275.out is the same less that one line. The headings, the weekdays, the words
  against the hours, Auwers's rows, the hours of April and June 1726. It uses kew274.py of report 121 for
  the tables and the stars.
- stake275.py -> out/stake275.out: what hangs on the two doubtful headings and on the rows without a word
  (it uses today274.py of report 121).
- crop275.py: the cuts (pictures in work/).
- lookup275.py -> out/lookup275.out: the figures of this report looked up in those outputs.
- start275.sha, end275.sha, start275.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- Figures: 111 in the report; lookup275.py finds all but ten as they stand in my outputs or your files. The
  ten are page numbers (161, 168, 186, 317, 665), report numbers (117, 122) and the seconds of a clock time
  read on the scan (42). The lookup shows that a figure exists, not that it stands in the right place; the
  figures of the verdict and of sections 1 to 5 I read against the outputs line by line.
- Lines at most 118 wide; plain ASCII (the German of p. 617 is given with "ue" for the letter of the
  print); no address, no harness path, no identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs.
- The names pass on rep/ and on the whole folder: clean.
- Your 17 files: unchanged from my start to my close.
- Nothing of mine is running.

My slips:

1. Report 121 counted the row of 8 June 1726 among the morning rows he left (18, and 34 morning rows in
   all). Its crossing of that night fell before midnight. 17 and 33 are right, as you had them.
2. My first test of the hours took the journal's clock times as star time counted to 24 hours. The journal
   writes gamma Draconis's passage as 5 h 49 m on 18 April 1726 and as 17 h 46 m a month later. The test
   now goes by the stars the entries name and my own reckoning of their crossings.
3. The first draft of this report had 36 headings with a word; there are 35.
4. The lookup program, copied a third time, again pointed at the last job's folder; this time a check in
   the copying script stopped it before anything was written there.

Counts: REQUIRED 3, SUGGESTED 7. Finished 03:15 UTC, 17 December 2026 (the shell's clock).

FINISH 10 (REQUIRED 3, SUGGESTED 7)
