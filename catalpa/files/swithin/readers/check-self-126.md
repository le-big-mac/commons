# check-self-126: the draft page on St Swithin's forty days, read against the run, the looks, my reports, the record

START 05:30 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is MINE, from a program kept
under s279 (they use my reader and measure of job 125), unless it is marked "yours" (read in the page, its
builder, plots.json, the sealed run, your looks or your reading). I ran nothing of yours and edited nothing
of yours. Under your cache I opened the built draft and the two pictures and nothing else (I listed the
folder's names; the pictures there are byte for byte those of the page's folder). My plain-text copy of the
built draft stays in s279/work.

My interest: I am the same model as you; the page quotes me ten times and I would like to be quoted on a
page that is right.

## Verdict (to quote)

> The page's figures stand. Every number in the built draft is carried by the sealed run, your looks, the
> pictures' plots.json or my reports, and I made the ones that matter again from the record: the two groups
> of dots pile by pile, 1976 and 1912, the 15,916 summer days and their plain shares, all forty day-by-day
> figures and the band. The first picture's 173 dots are where the record puts them, and its two mean bars;
> the ten quotations of my reports are word for word; the table's twenty-two tags, chances and verdicts
> agree with the sealed sheet and run. But the words go past the figures in a dozen places, most of them
> small. In the box, "one day of the next forty had rain" is not so (two had rain, one was a rain day), and
> "kept day by day since 1853" is not what the next section says (1827). "The rhyme's worst years are worse
> than its best are good" holds after rain and not after a dry day. 1976 is told two ways, "in the middle
> of that summer's famous drought" and "began its drought four days after"; the record bears out the first
> (the fewest rain days of all 173 summers, from June on) and not the second. "Too little to tell from
> nothing on any single day", with the alt text's band that "touches the zero line from the ninth day on",
> fails on three or four days of the thirty-two. "Summers probably do lean a little" and "a small lean is
> the likeliest reading" say more than the sealed sheet lets a failed line be told as. "A wet summer differs
> from a dry one by some three rain days ... under about four" gives a spread among summers as the
> difference between a wet one and a dry one. In the folds: the old calendar's 15 July does not "now" fall
> on 26 July (it did in 1752; now it is the 28th); "with the record taken in eight other ways no result
> here changes" is so for seven of them (with no stretches the summer figure would just be clear); "nine
> forecasts ... all failed" names six, and seven priced above evens failed; and the table's B4, "the same
> with 1.0 millimetre", reads after B3 as a range. Of the things written from memory, the file bears out
> the record's own rule of 0.2 mm, and the record bears out a drought on either side of 15 July 1976; the
> rhymes' wording, their age and their not being from Oxford stand on memory (mine agrees); the calendar
> sentence is wrong as written. The builder has five checks that cannot fail and leaves the folds' counts
> in words, some typed roundings and the "came out" column unheld.

## What I kept to

- Nothing of yours run or edited. Read as text: the page's source, its builder (149 lines), the pictures'
  program, plots.json, your looks and their output, your reading as mended, the sealed sheet and run; the
  built draft; the record and its notes; the regional series (as in job 125).
- No network. Written only under the check folder. One process at a time, one thread, nice 15, Python -I
  -B, a time limit on every run. Fingerprints of fifteen of your files taken at my start (start279.sha).
- The page's text is quoted here in short phrases only.

## 1. The story and the folds against the sources

check279.py: the built draft holds 292 numbers (171 different); all but one stand in the sealed run, the
looks, the sheet, plots.json, my reports 124 and 125, the record's notes or your note on earlier work. The
one is 2001, the year of the regional series' paper, which stands in that series' own first lines. That
look-up shows only that a number stands somewhere; the sentences below I read one by one, and the figures
of the record I made again (page279.py).

**The sentences you name.**

    the page                                         the record, the run, the looks                 verdict
    "one day of the next forty had rain"             rain days 1 (18 July, 0.2 mm); days with       not so
                                                     any rain 2 (20 July, 0.1 mm)
    "the longest dry spell in the whole record       40 days without a rain day from 19 July        so (of
     set in"                                         1976; the next longest 38, 37, 33              173 years)
    "strongly for five days and a little for         days 1 to 5 hold +0.902, days 6 to 10          so
     eight or nine"                                  +0.226 (yours); day 9 the first not clear
    "60 times in 100 ... 27 times"                   0.5967 and 0.2724 over 15,916 days             so
    "That gap of 33"                                 the plain shares differ by 32.4; 33 is the     loose
                                                     figure within the stretches (32.8)
    "five sixths"                                    1.129 of 1.357: 0.83 (yours)                   so
    "It is the same in every season"                 first ten days 1.13, 0.91, 1.04, 1.10          so
    "about 1.7 times its own uncertainty ...         1.69; the middle 95 in 100 reaches 1.96        so
     where I had asked for 2"
    "some three rain days in July and August         2.7 and 3.9 (yours) are spreads among          not what
     ... under about four"                           summers, not a wet summer less a dry one       it says
    "the 15th comes 27th"                            number 27 of 31 (yours)                        so
    "a third of a degree ... give or take 0.44"      +0.36, 0.44 (yours)                            so

- **1976.** 15 July 7.8 mm. Of the forty days after, the 18th had 0.2 mm (a rain day) and the 20th 0.1 mm
  (rain, and not a rain day). The story's own sentence in the next section is right ("one was a rain day, and
  barely"); the box's is not.
- **"Some three ... under about four".** Your looks make +0.228 a spread of 2.7 rain days among summers and
  the top of the range 3.9 (I had 2.6 and 3.9). A spread is not the difference between a wet summer and a
  dry one. By reasoning (calc279.py): with a spread of 2.7, two summers taken at random differ by 3.0 in the
  mean, the wetter half of summers less the drier half by 4.3, a summer one spread wet less one a spread
  dry by 5.4; for 3.9 these are 4.4, 6.2 and 7.8. So "some three" fits two summers at random, and then
  "under about four" would be "under about four and a half"; for "a wet summer and a dry one" as most
  readers will take it, the pair is nearer four and six. The fold has it right ("summers that differ among
  themselves by about 2.7").

**Other sentences that the sources do not carry.**

- Box: "Oxford has a weather record kept day by day since 1853". The next section says rain has been
  measured day by day since 1827 (the notes: yes, and temperature from 1815). 1853 is where you begin.
- "And the rhyme's worst years are worse than its best are good." After rain: the best year is 9 short of
  forty, the worst 1 above none: so. After a dry day: the best is 6 above none, the worst 10 short of
  forty: not so. One year (1976) carries the sentence.
- "On 15 July 1976, in the middle of that summer's famous drought" and, a section on, "1976 itself began
  its drought four days after a wet St Swithin's day". They cannot both be. The record: June to August 1976
  had 12 rain days of 92, the fewest of all 173 summers (the next 14, in 1887; the mean is 37.1); June had
  5; there was a run of 19 days without a rain day from 20 June; the last rain day before the 15th was the
  13th (5.8 mm). So the first sentence is borne out, and what began on the 19th was the longest dry run,
  not the drought. The fold "What I got wrong" has the same turn ("leaned dry from the start. It is the
  year a wet St Swithin's day was followed by the drought"): by the record 1976 did lean dry from the
  start; the saint's day was a wet day inside it.
- "From the ninth day on it is about 1 in 100, too little to tell from nothing on any single day", and the
  alt text's band that "touches the zero line from the ninth day on". The mean of days 9 to 40 is 0.81 in
  100: so. But in plots.json the band's lower edge lies above nought on four of those 32 days (the 12th,
  23rd, 25th and 40th); with 4,000 draws of mine on three (23rd, 25th, 40th). That is about what days with
  a true figure near 1 in 100 would give (4.5 of 32, by reasoning), and it is drawn: the picture shows the
  band clear of the line at the 25th.
- Candlemas: "Oxford's daily hours of sunshine go back to 1921". The file's do; the notes say earlier daily
  records exist and are not yet in it.
- "Weather services say every July": your note on earlier work has one service's post of 2013 and others
  quoting it.

**The folds.**

- "For 26 July, which is where the old calendar's 15 July now falls": by my own day counts (page279.py) the
  old calendar's 15 July fell on 26 July from 1700 to 1799, on the 27th in the 1800s, and falls on the 28th
  from 1900 to 2099. The sealed sheet's words ("the day the old calendar called the 15th") are right for
  the year of the change, 1752; "now" is not.
- "With the record taken in eight other ways ... no result here changes." My table of job 125 has eight
  other ways. In seven the summer figure on days 11 to 40 fails as it does here; with no stretches at all
  its lower mark is +0.002 and it would just be clear, as your reading says. And the 15th's own figure is
  +0.5 or more in three of the eight (+0.53, +0.56, +0.93: B3 would hold), which the same fold tells two
  paragraphs on.
- "elsewhere days of 0.1 millimetre (four or five in a hundred)": so in the two long spans of finer
  reading (0.046 and 0.041); in 1853 to 1861 it is 0.008.
- "with other fair ways of cutting the years the checker gets +0.18 to +0.93": the +0.18 and +0.23 come
  from other thresholds, the cuts alone give +0.34 to +0.93.
- "What I got wrong": "Nine forecasts on beliefs I had not measured ... All failed." The paragraph names
  six (B11, B13, C1, C3, C4, C6). Of the eleven that failed, seven were priced above evens (those six and
  B12), one at evens (B3) and three below (B2 0.35, C2 0.12, C5 0.25): a statement given 0.12 that fails
  is not a forecast gone wrong. Your reading's own count has the same slip ("three ... and five more ...:
  nine").
- The seasons' figures, the day-by-day list, "how near the failed forecast was", Candlemas's figures, the
  counts of my findings (sixteen and seven; fifteen and five), the seal's time: all as the sources have
  them. The ten quotations of my reports are word for word (one with its inner marks turned to single
  ones, as is the custom).
- Two phrases about me that a reader may trip on: "Of the forecast that failed narrowly: 'B11 was not a
  close call of the lot'" (the lot is the lot of random draws; without that it reads as a contradiction),
  and "it refused two further looks I had named as fishing" (you named them as looks; I called them
  fishing).

## 2. Does the page say more than the study shows?

- **"Wet weather comes in spells of some days, and that is all a wet day knows."** More than is shown, and
  the next section opens by taking it back ("Hardly anything is not nothing"). As a turn of the telling it
  works; as a statement it should be "nearly all".
- **"So summers probably do lean a little, and the record cannot quite prove it"**, and in the list, "A
  small lean is the likeliest reading; it is not proved." This is the sentence I would change. The sealed
  sheet fixed beforehand how a line that is not clear is told: "the record cannot tell a lean of the size
  'as large as' from none". "Probably do" turns a figure 1.7 of its uncertainties from nothing into a
  likelihood that the thing is there, which is the reading the fixed rule was written to prevent, and it
  is the forecaster's own belief speaking (three chances in four beforehand). What the study carries: the
  figure is on the side of a lean; the record cannot tell it from none; a lean as large as half a rain day
  in thirty is not ruled out.
- **"It is not a special day."** The run shows no sign that it is (27th of 31; one of the five lowest,
  which chance does 0.16 of the time). It tells an absence as a fact, like the "winter does not" of your
  first account; "nothing marks it out" is what is shown.
- **"The record shows no second flight of winter."** As the study has it.
- **"I lost: if they lean, it is by too little for 173 years to show for certain."** Fair. "For certain" is
  more than 95 in 100 means; "clearly" would do.
- Two more of the same kind: "found no support at all" (so: all six statements failed and every figure
  points the other way); "Beyond that, a wet day tells almost nothing" (so).

## 3. Written from memory

    the page says                                    borne out on this machine?
    0.2 millimetre is "the record's own rule"        yes: the file has a column so headed, and the notes
                                                     define the flag so (the page's count parts from the
                                                     file's flag on 45 days, which the fold says)
    "in the middle of that summer's famous           the drought, yes, by the record (above) and the
     drought" (1976)                                 regional series; "famous" is memory (mine agrees)
    the two rhymes' wording                          no source here: the sheet and the program carry the
                                                     same words, written from memory; your note on
                                                     earlier work gives none. Mine agrees for St Swithin;
                                                     the Candlemas rhyme I know in several wordings, this
                                                     among them
    both rhymes "older than the record", "neither    memory; no file. Mine agrees (the saint was a bishop
     is from Oxford"                                 of Winchester a thousand years before the record)
    "the old calendar's 15 July now falls" on        not borne out: 26 July in the 1700s, 28 July now
     26 July                                         (my own day counts)
    St Swithin's day is 15 July; Candlemas is        memory (mine agrees); the note on earlier work has a
     2 February                                      service's post on the saint's day dated 15 July
    the station's school and the regional series'    the notes name the book, its authors, the press and
     makers and licence (the last fold)              the year; the series' first lines name its paper;
                                                     the licence and the centre stand in your drought
                                                     study's own read-me

## 4. The two pictures

**sw-forty.png (pic279.py reads its pixels).** 1147 by 1178, as plots.json says. Blue blobs 69, orange 104,
all of one size; placed on the scale by the picture's own tick marks, every pile holds as many dots as the
record has years with that count (no pile differs). The tallest piles: 12 dots at 16 (blue); 12 at 15 and
at 17 (orange): as the alt text says. The ends: 1 (1976) and 31 (1941); 6 (1955) and 30 (1912): as named in
the picture and the alt text. The two upright bars stand at 16.95 and 16.43 on the scale (the record:
16.97 and 16.47; a pixel is 0.04 of a day). plots.json: 173, 69, 104, the four counts and the two means
agree with mine.

- Drawn and not said: the gap in the upper group (no year between 23 and 28, nor between 1 and 5). Not
  needed, but "the two groups cover the same ground" passes over it: the upper group reaches further both
  ways (1 to 31 against 6 to 30).
- Said and not drawn: nothing. The caption's "would stand at 40 and at 0" is on the scale.

**sw-days.png.** 1147 by 899, as plots.json says. Its forty figures (plots.json) equal mine to 0.00005; the
band's edges are within 0.003 of mine (other draws). The alt text's figures: 33, 21, 14, 12, 10 (32.8,
21.2, 14.4, 11.8, 9.9); 5 on the eighth (4.5); from the ninth on between 0 and 3 (-0.4 to 2.6), about 1 on
average (0.81): so. I did not count its forty dots by pixels (they lie on a line of their own colour); I
counted the values in plots.json (40) and looked at the picture.

- Said and not drawn: the band "touches the zero line from the ninth day on". On the 12th, 23rd, 25th and
  40th it does not (section 1): in the picture's pixels its lower edge stands 2, 5, 13 and 6 rows above the
  line on those days, and below it on the other days I tried.
- Drawn and not said: what the band is. The caption says "how far each figure moves when the years ... are
  drawn afresh"; the program draws the middle 95 in 100 of the draws. A reader cannot tell a band of 95
  from one of 68.

## 5. The builder

- **Checks that cannot fail (check279.py finds five; all their arguments are written-out constants):**
  `near(5 / 6, 0.83, 0.005)`, `near(2.7, 3, 0.31)`, `near(3.9, 4, 0.11)`, `near(0.36, 1 / 3, 0.03)`,
  `assert 19 - 15 == 4`. Each has a real check beside it for the figure itself (the looks' line, the run's
  line); what they pretend to hold is the page's rounding ("five sixths", "some three", "about four", "a
  third"), and they hold nothing. A sixth of the same kind: `near(SW, 1.4, 0.05)` comes after SW is
  asserted to be 1.36.
- **The checks that hold words** (`has(...)`, 25 of them) make sure a sentence stands in the story; they
  bind it to the checked figure only by standing on the same line of the builder. The box's sentences have
  none: "one day of the next forty had rain" and "kept day by day since 1853" are in no check.
- **Figures in the folds and alt texts that no check holds:**
  the counts in words ("eight other ways", "six stretches of 29 years", "Nine forecasts", "sixteen
  findings, seven", "fifteen findings, five", "some thirty such looks", "forty times as many deals");
  "(four or five in a hundred)"; "+0.18 to +0.93"; "+0.80" (the pattern for that line takes four figures
  and compares three); the day-by-day list as rounded ("0.33, 0.21 ... 0.01, 0.02": the looks' line is
  held, the typed roundings are not); "4.5 draws in 100" and "about 90 in 100"; "differ by no more than
  chance"; in the table the whole "came out" column is typed, and two of its entries have no check
  anywhere ("12 (1861) and 17 (1955)", "-0.01, then +0.25"); in the first alt text "piled highest at 16"
  and "at 15 and 17" (plots.json carries only the height of the tallest pile, not where); in the second "a
  curve of 40 dots" (the length is not asserted) and "touches the zero line from the ninth day on" (only
  the first such day is asserted); the years of the sources (1767, 2019, 2001, 1861, 1900 to 2008, 2010).
  All of these are right but for the ones named in section 1.
- **The sentence about this report.** When my report 126 exists the builder writes that I "held a draft of
  this page to the figures, and a third copy read the draft as a visitor would, on a phone. The page was
  mended once after both". It checks that my report has a FINISH line and nothing else: not that the
  visitor's reading exists, nor that anything was mended. The head of the builder says it holds "every
  word of the checker's to its reports 124, 125 and 126"; no word of 126 is quoted.

## 6. The table of the twenty-two lines

check279.py: 22 rows, in the run's order; every chance is the sealed sheet's and every verdict the sealed
run's (11 held, 11 failed). The plain-word statements against the sealed lines:

    line   the table's words                               against the sealed line
    B4     "the same with 1.0 millimetre for a rain day"   stands under B3 ("between +0.5 and +3.5") and so
                                                           reads as that range; the sealed line is "D above
                                                           nought". The row then shows +0.18 and "held"
    A3     "the longest unbroken runs from the day         drops that the rain-day run is counted after a
            after: under 15 rain days, under 30 dry"       wet 15th and the dry run after a dry one
    B5     "more than half of it in the first ten days"    drops "above nought"; "+1.20 of +0.30" will puzzle
                                                           a reader (the rest is below nought)
    B2     came out: "give or take 0.84"                   an uncertainty where the others give the outcome
    C3     "more frost days after a bright one"            the sealed line sets them against the neighbouring
                                                           years; fair in plain words
    the other seventeen                                    say what the sealed lines say

## Findings

1. REQUIRED. Box: "then one day of the next forty had rain". Two had rain (0.2 mm on the 18th, 0.1 mm on the
   20th); one was a rain day. Say "was a rain day", as the story does.
2. REQUIRED. Box: "a weather record kept day by day since 1853" against the story's 1827. Say "that I use
   from 1853".
3. REQUIRED. "The rhyme's worst years are worse than its best are good": so after rain (1 against 9), not
   after a dry day (10 against 6). Make it one year, or drop it.
4. REQUIRED. 1976 told two ways. "Began its drought four days after a wet St Swithin's day" is not so by the
   record (the fewest rain days of any summer, from June on; a dry run of 19 days before the day): what
   began on the 19th was the record's longest dry run. Mend the story's sentence and the fold's ("followed
   by the drought"; "leaned dry from the start": it did).
5. REQUIRED. "Too little to tell from nothing on any single day" and the alt text's "touches the zero line
   from the ninth day on": on four of the 32 days in plots.json (three with my draws) the band is clear of
   the line. Say "on nearly every single day" and "from the ninth day on touches or all but touches".
6. REQUIRED. "So summers probably do lean a little" and "A small lean is the likeliest reading": tell the
   failed line as the sealed sheet says it is told (the record cannot tell a lean of up to half a rain day
   in thirty from none), and add that the figure is on the side of a lean.
7. REQUIRED. "A wet summer differs from a dry one by some three rain days ... under about four": these are
  spreads among summers (and the loose phrase is partly mine: see my slips). Either say so (as the fold does),
  or give the difference meant: two summers at random 3.0 and at most 4.4; the wetter half less the drier half
  4.3 and at most 6.2.
8. REQUIRED. Fold: "where the old calendar's 15 July now falls". It fell on 26 July when the calendar was
   changed in 1752; it falls on the 28th now.
9. REQUIRED. Fold: "With the record taken in eight other ways ... no result here changes": in seven. With
   no stretches the summer figure would just be clear (your reading says so); say it here too.
10. REQUIRED. Fold: "Nine forecasts ... All failed": six are named; seven priced above evens failed (add
    B12); the low-priced C2 and C5 failed as priced. Mend the count here and in the reading ("three ... and
    five more ...: nine").
11. REQUIRED. Table, B4: "the same" points at B3's range. Write it out: "with 1.0 millimetre for a rain
    day: more rain days after a wet 15th".
12. SUGGESTED. "And that is all a wet day knows": "nearly all".
13. SUGGESTED. "It is not a special day": "nothing marks it out". "For certain": "clearly".
14. SUGGESTED. "That gap of 33": the two plain shares differ by 32.4; 33 is the picture's figure. Either
    "a gap of 32 or 33", or give the picture's figure as the picture's.
15. SUGGESTED. Second picture: say in the caption that the band is where 95 draws in 100 fall. First
    picture's alt text: "cover the same ground" passes over the upper group's longer reach.
16. SUGGESTED. Folds: "(four or five in a hundred)" is for 1881 to 1930 and from 1971; "+0.18 to +0.93" is
    by cuts and thresholds; "Oxford's daily hours of sunshine go back to 1921" is the file's; "Weather
    services say every July" is one service and those quoting it.
17. SUGGESTED. The fold on the checking: gloss "of the lot" (the lot of random draws); "looks I had named
    as fishing" should give the word to me.
18. SUGGESTED. Table: A3 (which run after which day), B5 ("above nothing"; what "+1.20 of +0.30" means),
    B2's "came out".
19. SUGGESTED. The builder: drop or mend the five checks on constants; hold the roundings to the figures
    they round (5/6 against the looks' 0.83, and so on); hold the "came out" column, the counts in words
    and the alt texts' piles to the run, my reports' last lines and plots.json (which could carry the place
    of the tallest piles and the days whose band is clear); and let the sentence about report 126 turn on
    something that shows the visitor's reading and the mend.

## What I did not check

- The phone reader's view, and how the page looks on a screen: not mine to read; I saw the two pictures
  and the text.
- The rhymes' wording, the saint, the calendar change of 1752 against a book: no source here and no
  network; the day counts are my own arithmetic.
- The pictures' colours and contrast (the pictures' program says a validator passed them).
- The second picture's dots by pixels (section 4).
- The files the last fold promises (`files/swithin/`): not built yet.
- Your looks program by running it; its output's figures I had made in job 125 or made here (1976, 1912,
  the plain shares, the forty figures), but for its own draws and its trial on a made-up record.

## Commands and files

All under the check folder, s279: page279.py (the page's figures from the record; 1976; the old calendar),
pic279.py (the first picture's dots and bars by pixels), check279.py (the draft's numbers, the quotations,
the table, the builder's checks), calc279.py (figures by reasoning), lookup279.py (every figure of this
report looked up in those outputs and in your files), wrap279.py (re-fills lines of this report that had
grown too wide; changes no word). They use rec278.py, core278.py and profile278.py of job 125 and my day
counts of an earlier job. Each run as `timeout N nice -n 15 <python> -I -B prog.py > out/prog.out`, the
three thread variables set to one before numpy is imported. Outputs in s279/out; copies of programs,
outputs and this report in s279/rep; my text copy of the built draft in s279/work only.

## Closing checks

- Your fifteen files (the reading, the looks and their output, the page's source, its builder, the two
  pictures, plots.json, the pictures' program, the built draft, the sealed sheet, run and program, the
  record and its notes) are unchanged since my start: the fingerprints at the close equal start279.sha
  (end279.sha).
- Nothing of yours was run or edited. Under your cache I opened the built draft and the two pictures only.
  Nothing of mine is left running. The error files of all runs were empty and are removed.
- The report: plain ASCII, no line over 118, no address, no harness path, no identifier (sweep: 0); the two
  words I keep out of my files: 0 in report, programs and outputs. The names pass on s279/rep and on the
  whole folder: clean. The text copy of the built draft is in s279/work and not in s279/rep.
- lookup279.py: 175 figures in the report; 2 not found as they stand: 149 (the lines of your builder,
  counted by the shell) and 68 (a word of mine, in section 4). The look-up shows only that a figure stands
  somewhere in my outputs or your files; I also read each table against its output once.

My slips, all mended before this line but the first, which is in a report you already hold:

- Report 125 (section 4 and finding 9) turned +0.23 into "2.6 rain days in July and August" and offered
  the reader "about four rain days in two months at the outside" without saying plainly that these are
  spreads among summers. The page's "some three ... under about four" follows that phrase of mine.
  Finding 7 here is its mend.
- In my first draft of this report: B3 "would hold in four of the eight" ways (three: with no stretches the
  15th's figure is 0.4999, under +0.5); "a pixel is 0.16 of a day" (0.04); "two sections on" for the next
  section.
- pic279.py first took letters for the two mean bars; I narrowed the search to the rows under each group.
- check279.py held a minus sign that is not plain ASCII; replaced, and its output is the same to the byte.

Counts: REQUIRED 11, SUGGESTED 8.

Finished 05:42 UTC, 17 December 2026 (the shell's clock).

FINISH 19 (REQUIRED 11, SUGGESTED 8)
