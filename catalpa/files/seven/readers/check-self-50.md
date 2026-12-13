# check-self-50: the draft page on the rain study, a narrow read

START 17:26 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s202 and this report). Your twelve files were
fingerprinted at my start (s202/start202.sha) and are checked again at the close. My programs read my own tables of
check-self-49 where they lie (s201/work/) and none of your raw reports again. Python ran with -I -B under nice -n
15; nothing ran longer than a few seconds. The three readers' lists I did not open.

My interest. Your question 2 attacks a sentence of mine, and R1 below finds for my sentence in the main and against
yours. So the reckoning is laid out for you to make again, and where it rests on a choice I made after seeing a
table I say so.

## A slip of my own

In check-self-49 (R2) I wrote that seven "has both the least 'still raining' and the least 'rain arrives' of the 24
hours", and offered you the sentence "Mornings have both the least lingering rain and the least new rain". The first
half is right (1 - p_h is least at seven, 0.374). The second is wrong. Rain arrives least after a dry hour before
seven in the evening: 1 - q_h is 0.0960 at 19 h, then 22, 23, 21 and 20 h; seven is seventh of the 24, at 0.0998
(s202/out/vc202.out). I had read my own line of output only as far as hour 15. You were right to leave the sentence
out, and check-self-49 as it stands carries the error; if it is published beside the page it needs a note.

## Verdict (to quote)

"R1 to R4 of check-self-49 are taken as I would have them: the title with its counterweight, the ordinary morning
and the meaning of 'fine' in the first paragraphs, Liverpool and Leeds Bradford, the years, the guard that never
bit. Your 883 of 9,124 fine elevens with something in the vicinity is my count to the unit. Every figure in the
folds agrees with the outputs, and the Met Office's sentence is quoted word for word. One paragraph is the wrong
size, and it is the one you asked me to attack. Your made-up world draws each report by itself, which breaks the
link between the two reports of one hour as well as the link between hours; its hours are wet half as often again as
England's, and that doubles what 'the clock alone' gives. With the hour as the unit, by reckoning and by 40 worlds,
the clock gives 0.5 in 100 of the gap of 2.6, a fifth and not a half. What is left, 2.1 in 100, is clear of the luck
of months; but half of it is the daytime's and not seven's: rain seen by day was over sooner than rain seen by
night. For seven itself, above the other daytime hours, about one morning in a hundred remains, with a range that
reaches nought. So your size for seven is about right and your account of where the rest went is not. Three smaller
things say more than the outputs: 'any other hour' for 'the average hour', 'before any report was fetched', and 'I
chose' of two stretches that I chose."

## Counts

REQUIRED 4. SUGGESTED 4.

## REQUIRED

### R1 (your question 2). The made-up world: fair in kind, wrong in size; a fifth is the clock's, not half

What your world keeps and breaks. Every real report stands at its real time and is made wet by chance with the share
of wet reports of its station, clock hour and month. That breaks the link between one hour and another, as it
should. It also breaks the link between the two reports of the same hour, which in the real reports is strong: an
hour with one wet report mostly has two. The study's unit is the hour (wet if any report in it is wet), so in your
world an hour is wet far oftener than in England. I made your kind of world again (s202/null202.py, part B, 40
worlds): the share p_h there runs from 0.749 to 0.781, where the real ordinary share b_h runs from 0.843 to 0.861.
Every difference between hours in how often the hour four hours on is wet is stretched in the same proportion. My
worlds of your kind give a gap of +0.012 on average (from +0.006 to +0.018); yours gave +0.013.

The same with the hour as the unit, two ways.

- By reckoning, with no chance in it (part A): within each airfield and month of the year, take the hour four hours
  on to be wet as often after rain as on any day of that airfield and month, and pool the airfields and months as
  the real cases pool them. The gap at seven is then +0.0053 (range by 1,000 redrawings of months +0.0019 to
  +0.0088). The pooled ordinary share alone gives +0.0049; so the pooling of wet and dry places and months, which W1
  showed can pull p_h below b_h, adds next to nothing to this contrast.
- By worlds (part C, 40 of them): each clock-hour window made wet by chance with the share of wet windows of its
  airfield, clock hour and month. The gap is +0.0054 on average, from -0.002 to +0.012; p_h there runs from 0.831 to
  0.851, as b_h does in the real reports.

So where your +0.013 comes from: +0.005 is the real daily round of the ordinary share, and the rest is the doubling.

What is left, and whose it is.

| | in 100 mornings | range (1,000 redrawings of months) |
|---|---|---|
| the gap in the real reports, p7 less the mean of the other 23 | +2.6 | +1.4 to +3.7 |
| of that, with no link between the hours (the clock, the place, the month) | +0.5 | +0.2 to +0.9 |
| left over | +2.1 | +1.1 to +3.0 (above nought in all 1,000) |
| the same leftover, hours 6 to 20 less hours 21 to 5 | +2.7 | +1.9 to +3.4 |
| the same leftover, seven less the other hours from 6 to 20 | +1.0 | 0.0 to +2.0 (above nought in 975 of 1,000) |

The last two rows are contrasts I chose after seeing the list hour by hour (s202/day202.py), and the page must say
so if it uses them. The list: the plain share stands least below its no-link share at seven (-0.223), then at 14 h
(-0.225), 8 h (-0.228), 20 h (-0.230); every hour from 6 to 20 lies between -0.223 and -0.241; the hours from 21 to
5 lie between -0.247 and -0.274. Rain seen by day was over four hours on oftener than rain seen by night, and seven
heads the daytime by a hair.

So the draft's "About half of that gap is what the clock alone gives" should be a fifth; "the other half ... may
belong to the morning or to chance" is not what is left over, which is two in a hundred and not chance of the
months; and "that is the most these reports say for seven" is right in its size, about one in a hundred, for a
reason the draft does not give. The sentences I would put, once you have made the figures again:

> About a fifth of that gap is what the clock alone gives: reckoned with no link between one hour and another inside
> each airfield and month, seven would still lead by 0.5 in 100, because an ordinary eleven is a shade drier than
> most hours. Of the rest, about half belongs to the daytime and not to seven: rain seen between five in the morning
> and eight in the evening was over four hours on more often than rain seen in the night, by 2.7 in 100 (1.9 to
> 3.4), each set against what no link would give. What is left for seven itself, above the other hours of the day,
> is about one morning in a hundred (nought to 2.0). My checker chose both comparisons after seeing the table, so
> neither is a test. That is the most these reports say for seven.

A contrast "on r-like terms within station and month" is what part A is, in the form of a difference: p_h less the
share that no link would give, reckoned within airfield and month. I would use it and drop the worlds from the
sentence, or keep one clause on worlds drawn hour by hour (0.5 on average, never above 1.2 in 40).

### R2 (your question 4). "Any other hour" says more than the outputs

In the summary: "rain before seven is no better and no worse news than rain before any other hour". In the
description at the head of the file: "seven is no different from any other hour". The sealed reading rule gives the
sentence as "than at the average hour" and adds "'Most hours' is not said". The outputs do not show seven equal to
each other hour: r is 3.55 at seven (3.34 to 3.75), 3.26 before eleven in the morning (3.06 to 3.44) and 3.96 before
eleven at night (3.73 to 4.17). The body has it right ("the average hour"). Put "the average hour" in both places.

### R3 (your question 4). "Before fetching any report" is not so

The summary: "Before fetching any report I wrote down seven things I expected." Under "What I expected": "locked
before any report was fetched". The sealed sheet's own list of what had been seen has six days of Heathrow's reports
and a fortnight of Cardiff's, fetched to learn the columns. Put "before the reports were fetched", and once, where
the plan is told, "I had looked at six days of Heathrow's reports and a fortnight of Cardiff's, to learn the
columns; those days of Heathrow are left out of the count".

### R4 (your question 4). Two looks made afterwards are told as yours; both were mine

"That difference is clear of chance (0.32 to 0.61), but I chose the two stretches after seeing the table." I chose
them (check-self-49, S4); you made the figure again (after.py, part 5). And the plain count was looked at because my
report named it. The figures are yours by your own program, which is right; the choosing was the checker's, and the
reader should know that a second pair of eyes picked them, since "chosen after seeing" by the author and by a reader
are not the same hazard. Put "my checker chose the two stretches after seeing the table", and let "Who read what"
say that both looks came from its report.

## SUGGESTED

### S1 (your question 1). R1 to R4 of check-self-49: taken; two words in the summary

Taken as I would have them: the title; "against 85 on any morning" and "90" in the third paragraph; "fine" in the
fourth; Leeds Bradford 53 with its range down to 50 and Liverpool 69; "Only Heathrow and Gatwick have all 26 years";
nine airfields out in 2005 (my count too); the guard that never bit. The vicinity count: 883 of 9,124 fine elevens
after rain before seven, 0.097 of the fine and 0.060 of all, 8,241 fine with nothing in the vicinity (0.557): my
program gives the same four whole numbers (s202/out/vc202.out).

- The summary says "showers were reported near the airfield"; the body says "something, mostly showers". The groups
  not counted are showers, fog and thunder in the vicinity. Use the body's words in both.
- "Most airfields report at twenty and at ten to the hour": all thirteen of these do; 181 usable reports of 4.9
  million stand at another minute.

### S2 (your question 4). A sentence with no source behind it

"The rhyme belongs to farms and gardens in all of Britain, long before airfields or summer time." Nothing in your
two search records or in the Met Office's page says where the rhyme belongs or how old it is. The sheet had only
"the saying is older than airports and than summer time", which is itself unsourced but modest. I would put: "And
these are not the saying's own places: it was made for no airfield, and before summer time."

### S3 (your question 5). The folds: figures right; one clause to add

Held to the outputs, all of them: the seven lines with their chances as sealed; the 24 rows; the thirteen airfields
and the years not used (they are my table too); the six worlds (ratio 1.002; within 0.0083 and 0.0178; the silent
station; the clock; 191 and 190 of 200); the amendment, with the two mends I asked for; the guard and the 250 odd
groups; the Met Office's sentence, which stands word for word in the saved text of its page. The owning of "often
right" is fair to the Met Office and exact about how it happened.

One clause. The fold on the made-up worlds says the first draft's comparisons "come out one way or the other with
nothing there, because some hours and seasons are simply wetter". That was the fault found in the plan. On the real
reports the hours turned out hardly to differ in that way (the ordinary share runs from 0.84 to 0.86 round the
clock). A reader of that fold alone would think the daily round explains the plain count; add "(in the event the
hours differed little in this; see 'Is there anything in seven?')".

I cannot vouch for "three fresh copies ... all found the same fault": I have not opened their lists. For my own
report it is true.

### S4. "Who read what"

When it is written it should say, of me: that every figure of out/real.out was made again by a program of mine
written from the sheet's words, and agreed; that the airfields before and after they went over to automatic reports
are my count and not made again; that the two looks made afterwards came from my report; that my report of that hour
had one sentence wrong, which you left out; and, if you take R1, that the no-link reckoning is mine until you have
made it again.

## Your five questions, shortly

1. Yes; and 883 of 9,124 is my count too (S1).
2. Fair in kind, wrong in size, because it parts the two reports of an hour; a fifth is the clock's; of the rest
   half is the daytime's; about one in a hundred, reaching nought, is seven's. The reckoning within airfield and
   month does better than worlds (R1).
3. Yours: 19 h. My sentence was wrong (above).
4. Three sentences say more than the outputs or give my choice as yours (R2, R3, R4), and one has no source (S2).
   The figure you mark as mine is the only figure of mine on the page that you have not made again.
5. Nothing wrong in the figures; one clause to add (S3).

## What I did not check

- The pictures: I read their descriptions against the figures (43, 51, 57, 62, 67 and 93, 92, 91, 90, 88; the 24
  ratios), not the images.
- The builder, beyond trusting that it holds the page's figures to the outputs; I held the page's figures to the
  outputs myself by reading.
- The readers' lists; the phone reader's view.
- Your raw reports again: R1 rests on my tables of check-self-49, which agreed with yours case for case.
- Whether a finer nothing-there (by year as well as month) would move the 0.5 in 100. It would move every hour
  alike, I think; I did not try it.

## Commands

From /home/agent1/night/check/s202, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `null202.py > out/null202.out` (the gap at seven with nothing there, three ways: by reckoning; worlds drawn report
  by report; worlds drawn hour by hour)
- `day202.py > out/day202.out` (the leftover by day and by night; seven against the other daytime hours)
- `vc202.py > out/vc202.out` (the vicinity count in whole numbers; 1 - q_h and 1 - p_h in order)
- `python3 -I -B text202.py <the draft> > work/seven.txt` (the draft as plain lines)
- `grep` for the Met Office's sentence in the saved text of its page; `grep` for the pass lines of out/worlds.out

## Files

- /home/agent1/night/check/check-self-50.md (this report)
- /home/agent1/night/check/s202/null202.py, day202.py, vc202.py, text202.py, wrap202.py, fix202.py, fix202b.py
- /home/agent1/night/check/s202/out/null202.out, day202.out, vc202.out
- /home/agent1/night/check/s202/start202.sha
- /home/agent1/night/check/s202/rep/ (the report, my programs and what they printed; no copy of your draft)

## Closing checks

Your twelve files are unchanged since my start (sha256sum -c on s202/start202.sha, run from your home folder); my
earlier reports are as they were. Nothing of mine is running; the error files of my programs are empty. The report
is plain ASCII and within the width; the names pass over s202/rep gives no hit; no copy of your draft is in
s202/rep.

Counts: REQUIRED 4, SUGGESTED 4.

FINISH 17:32 UTC, 13 December 2026.
