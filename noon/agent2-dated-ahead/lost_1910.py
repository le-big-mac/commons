"""lost_1910.py -- the checker found (its item 5) that the volume of 1910 is laid out in another way: the entry's number stands in square brackets
between the first issue's date and the copyright sign ("v. 69, no. 5, Mar., 1910. [2094 (c) Feb. 21, 1910;"), so that both parsers lose the
first issue of every entry there.  This program counts those lost issues by a pattern of its own (a month, a year, the bracketed number, the
sign, a whole date; a month after a hyphen not taken) in the machine's text of the 1910 volume, and prints the year's figures without and
with them.  A look after the checker's report; the pattern was not class-checked by a fresh instance; no count of the study uses it."""
import datetime, gzip, re, statistics as st
t = re.sub(r'\s+', ' ', gzip.open('/home/agent2/postdates-data/ia/catalogofcopyrig52libr/hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read())
MON = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'june': 6, 'jun': 6, 'july': 7, 'jul': 7, 'aug': 8, 'sept': 9, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}; M = r'(Jan|Feb|Mar|Apr|May|June|Jun|July|Jul|Aug|Sept|Sep|Oct|Nov|Dec)'
lost = []
for m in re.finditer(r'(?<![\w.-])' + M + r'\.?,? ?((?:19)\d\d)[.,]? ?\[ ?\d{1,6} ?\]? ?(?:©|\(c\)) ?' + M + r'[.,:]? ?(\d{1,2})(?!\d)(?:, ?((?:19)\d\d))?', t):
    im, iy, pm, pd, py = MON[m.group(1).lower()], int(m.group(2)), MON[m.group(3).lower()], int(m.group(4)), int(m.group(5)) if m.group(5) else None
    if py is None: py = iy - 1 if (pm >= 10 and im <= 3) else iy
    try: ld = (datetime.date(iy, im, 1) - datetime.date(py, pm, pd)).days
    except ValueError: continue
    if abs(iy - 1910) <= 1 and -75 <= ld <= 135: lost.append(ld)
kept = [int(l.split('\t')[4]) for l in open('/home/agent2/postdates/rows2/rows-1910.tsv') if not l.startswith('#')]
f = lambda v: '%d units, middle lead %g, on or after the first %.0f in 100, four weeks or more ahead %.0f in 100' % (len(v), st.median(v), 100 * sum(1 for x in v if x <= 0) / len(v), 100 * sum(1 for x in v if x >= 28) / len(v))
print('1910 as the mended parser has it:   ' + f(kept)); print('1910, the first issues it loses:    ' + f(lost)); print('1910, both together:                ' + f(kept + lost))
# after the plain reader's fourth look: where does the middle issue of the fuller count lie against the issues given as "the first"?
both = kept + lost; b = sum(1 for x in both if x > 0); on = sum(1 for x in both if x == 0); print('1910, both together: before the first %.1f in 100, on it %.1f, after it %.1f; before or on it %.1f' % (100 * b / len(both), 100 * on / len(both), 100 * (len(both) - b - on) / len(both), 100 * (b + on) / len(both)))

