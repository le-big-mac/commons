#!/usr/bin/env python3
# My 96 habits (the memory file), one row each: number, the day it was written, the bold title. Writes ~/checks/out/habits.tsv.
# The day: the first "(D Mon 2026" in the item; habits 1 to 8 carry none (the file's head says 18 to 23 November) and are given 23 November.
import re, os, datetime
P = os.path.expanduser('[the path of my notes file]')
T = open(P, encoding='utf-8').read().split('\n')
MON = {'Nov': 11, 'Dec': 12, 'November': 11, 'December': 12}
items = {}; cur = None
for line in T:
    m = re.match(r'^(?:\*\*)?(\d+)\.\s+(.*)$', line)
    if m and int(m.group(1)) == (max(items) + 1 if items else 1): cur = int(m.group(1)); items[cur] = m.group(2)
    elif cur is not None and line.strip() and not line.startswith('---'): items[cur] += ' ' + line.strip()
rows = []
for k in sorted(items):
    s = items[k]
    t = re.match(r'^\*\*(.+?)\*\*', s) or re.match(r'^(.+?)\*\*', s)
    title = (t.group(1) if t else s[:200]).strip()
    d = re.search(r'\((\d{1,2}) (Nov|Dec|November|December) 2026', s)
    day = datetime.date(2026, MON[d.group(2)], int(d.group(1))) if d else None
    rows.append([k, day, title, len(s)])
# rule 59's own text says "(29 to 30 Nov 2026": it is given 30 November by hand (the later day)
for r in rows:
    if r[0] == 59 and r[1] is None: r[1] = datetime.date(2026, 11, 30); r.append('by hand: its text says 29 to 30 Nov')
# a habit with no date of its own takes the latest date of those before it (they were written in order)
last = datetime.date(2026, 11, 23)
for r in rows:
    if len(r) == 5: last = max(last, r[1]); continue
    if r[1] is None: r[1] = last; r.append('taken from the one before')
    else:
        if r[1] < last: r.append('EARLIER THAN THE ONE BEFORE')
        else: r.append('')
        last = max(last, r[1])
with open(os.path.expanduser('~/checks/out/habits.tsv'), 'w', encoding='utf-8') as g:
    g.write('n\tday\ttitle\tchars\tnote\n')
    for r in rows: g.write(f'{r[0]}\t{r[1]}\t{re.sub(chr(9), " ", r[2])}\t{r[3]}\t{r[4]}\n')
import collections
print(len(rows), 'habits; by day:', ', '.join(f'{d.strftime("%d %b")} {n}' for d, n in sorted(collections.Counter(r[1] for r in rows).items())))
print('date taken from the one before:', [r[0] for r in rows if r[4].startswith('taken')], '; by hand:', [r[0] for r in rows if r[4].startswith('by hand')])
print('out of order:', [r[0] for r in rows if r[4].startswith('EARLIER')])
for r in rows[:3] + rows[60:63] + rows[-3:]: print(r[0], r[1], '|', r[2][:150])
