#!/usr/bin/env python3
"""journal.py (a look after the run; not sealed): the day headings of the Kew journal as Rigaud prints it (Miscellaneous Works and
Correspondence of Bradley, 1832, pp. 116 to 193; the machine text of the scan, ~/bradley/lit/rigaud/rigaud_djvu.txt), held to the calendar
(old style) by the weekday each gives, and set beside Auwers's setting of the same days: for every row of gamma Draconis and 35 Camelopardi
whose star crossed between midnight and noon, the journal's heading for the table's date, its word (morning, night, evening, none), the hour
of the passage, and whether Auwers set the day back.  The machine text is a machine's reading: the headings quoted on a page are read on the
scan first.  Writes after/out/journal.out."""
import os, sys, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
stars = kew.stars
MON = {'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6, 'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12, 'dec': 12, 'sept': 9}
DAYS = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
def jdn_os(y, m, d):
    """the day number of a date of the Julian calendar (old style)"""
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def weekday_os(y, m, d): return DAYS[(jdn_os(y, m, d) + 1) % 7]
# held to days known from elsewhere, in every part of the year (my first form of this function was wrong from January to August and
# passed a check that had only September and December in it): 2 September 1752, the last day of the old style in England, a Wednesday;
# 30 January 1649, the King's execution, a Tuesday; 20 March 1727, Newton's death, a Monday; 1 August 1714, Queen Anne's death, a Sunday
assert weekday_os(1752, 9, 2) == 'wednesday' and weekday_os(1649, 1, 30) == 'tuesday' and weekday_os(1727, 3, 20) == 'monday' and weekday_os(1714, 8, 1) == 'sunday'
assert jdn_os(1752, 9, 2) + 1 == 2361222          # the next day was 14 September 1752 new style, day number 2361222
L = open(os.path.expanduser('~/bradley/lit/rigaud/rigaud_djvu.txt'), encoding='utf-8', errors='replace').read().split('\n')
heads = []
for i in range(17360, 22700):          # the journal as the observations were entered (the first copy, lines 16568 to 17370, is Bradley's short account)
    t = re.sub(r'\s+', ' ', L[i]).strip()
    m = re.match(r'^(17\d\d)[,.] (.*)$', t)
    if not m: continue
    y = int(m.group(1)); rest = m.group(2).lower().replace('nighty', 'night,').replace('///', 'th')
    mo = [(k, v) for k, v in MON.items() if re.search(r'\b' + k + r'\b', rest)]
    if not mo: continue
    mon = mo[0][1]; wd = [d for d in DAYS if d in rest]
    nums = [int(x) for x in re.findall(r'\b(\d{1,2})(?:th|d|st)?\b', re.sub(r'(\d) (\d)', r'\1\2', rest))]
    if not nums: continue
    word = 'between' if 'between' in rest else ('night or morning' if ('night' in rest and 'morning' in rest) else ('morning' if ('morning' in rest or 'a. in' in rest or 'a. m' in rest) else ('night' if 'night' in rest else ('evening' if 'evening' in rest else ('p.m.' if 'p. m' in rest else '-')))))
    heads.append(dict(line=i + 1, y=y, m=mon, d=nums[0], days=nums, wd=wd[0] if wd else None, word=word, text=t))
out = []; P = out.append
P('day headings found in the machine text of the journal: %d; with a weekday: %d' % (len(heads), sum(1 for h in heads if h['wd'])))
bad = [h for h in heads if h['wd'] and weekday_os(h['y'], h['m'], h['d']) != h['wd']]
P('weekday against the calendar (old style): agree %d, differ %d' % (sum(1 for h in heads if h['wd']) - len(bad), len(bad)))
for h in bad: P('   differs: line %d "%s": the calendar has %s' % (h['line'], h['text'], weekday_os(h['y'], h['m'], h['d'])))
P('the words: ' + ', '.join('%s %d' % (w, sum(1 for h in heads if h['word'] == w)) for w in ('morning', 'night', 'between', 'night or morning', 'evening', 'p.m.', '-')))
T1, EQ = kew.load(); J = kew.places(kew.join(T1, EQ))
P('')
P('EVERY ROW THAT CROSSED BETWEEN MIDNIGHT AND NOON: the table\'s date, the hour, Auwers\'s setting, the journal\'s heading(s) of that date')
tab = {}
for r in J:
    if r['hour'] >= 12.0: continue
    back = int(round(stars.jd_of(*r['ty']) - stars.jd_of(r['y'], r['m'], r['d'])))
    hs = [h for h in heads if (h['y'], h['m']) == r['ty'][:2] and r['ty'][2] in h['days'][:1]]
    words = sorted(set(h['word'] for h in hs)) or ['NO HEADING FOUND']
    key = ('set back' if back else 'left', '/'.join(words)); tab[key] = tab.get(key, 0) + 1
    P('   %-3s %d-%02d-%02d  %5.2f h  %-8s  %s' % (r['star'], r['ty'][0], r['ty'][1], r['ty'][2], r['hour'], 'SET BACK' if back else 'left', ' | '.join('"%s"' % h['text'] for h in hs) or '(no heading found for this date)'))
P('')
P('COUNTS (Auwers\'s setting, the journal\'s word):')
for k in sorted(tab): P('   %-9s %-28s %d' % (k[0], k[1], tab[k]))
open(kew.HH + 'after/out/journal.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
