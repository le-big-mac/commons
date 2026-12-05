"""made_up3.py OUT.tsv -- a made-up year of the box for score3.py, whose answers can be worked by hand.  Issues every day of 1846 but Sundays
(313 of them).  A "steamer" brings Liverpool news 15 days old on the 1st and the 16th of every month; between steamers the box's date stands
still, so the age climbs a day a day.  London is always one day before Liverpool.  New-Orleans is always 9 days old, and is left unread
on the 158 issues from 1 July on.  One slip: on 10 March the box shows a Liverpool day one day EARLIER than the day before.
Worked by hand:
  line 1  ages run 15, 16, ... up to 29, 30 or 32 (after a month of 31, 28 or 30 days the steamer of the 1st comes 16, 13 or 15 days after
          that of the 16th): the median is 22 or 23, inside 19 to 26: HELD
  line 2  the youngest is 15 days (14 on the day after the slip? no: the slip makes the date OLDER, age 25 instead of 24): 15, inside 13 to 16: HELD
  line 3  the oldest: a steamer on 16 January, the next on 1 February, so the box on 31 January is 15 + 15 = 30 days old; no gap is longer
          than 16 days, so the oldest is 15 + 15 = 30, under 36: FAILED
  line 4  winter and summer have the same sawtooth: the difference of medians is under 4: FAILED
  line 5  the date moves forward on each steamer day that has an issue, and once more on the day after the slip.  Steamer days: 24; those that
          fall on a Sunday (no issue) move the date on the Monday instead, so still 24 moves, less the one of 1 January (the first issue has
          none before it): 23, and 1 for the mend after the slip: 24.  Under 35: FAILED
  line 6  New-Orleans read on fewer than 200 issues (the 155 before July): VOID
  line 7  London is 1 day before Liverpool on every issue but the slip's (2 days? no: there the Liverpool day is one EARLIER, so London is 0 days
          before): 312 of 313, over 75 in 100: HELD
  line 8  one move backward: at most 3: HELD
  line 9  April to November: the oldest is 30 (31-day months: steamer on the 16th, next on the 1st, 16 days later; the day before is 15 + 15 = 30): at most 32: HELD"""
import datetime, sys
rows = []; d = datetime.date(1846, 1, 1)
while d.year == 1846:
    if d.weekday() != 6:
        s = d.replace(day=1) if d.day < 16 else d.replace(day=16); liv = s - datetime.timedelta(days=15)
        if d == datetime.date(1846, 3, 10): liv -= datetime.timedelta(days=1)
        rows.append((d.isoformat(), (liv - datetime.timedelta(days=1)).isoformat() if d != datetime.date(1846, 3, 10) else liv.isoformat(), '', liv.isoformat(), (d - datetime.timedelta(days=9)).isoformat() if d < datetime.date(1846, 7, 1) else ''))
    d += datetime.timedelta(days=1)
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    f.write('date\tlondon\thavre\tliverpool\tneworleans\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print('%d made-up issues; worked by hand: lines 1, 2, 7, 8, 9 HELD; 3, 4, 5 FAILED; 6 VOID' % len(rows))
