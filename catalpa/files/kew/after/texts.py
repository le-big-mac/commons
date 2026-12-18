#!/usr/bin/env python3
"""texts.py (after the checker's report 123; not sealed): for the 14 morning rows whose journal heading has no word, what the TEXT of the
entry says.  The entry is the machine text of Rigaud's edition from the row's heading to the next heading; printed: every sentence of it
that holds "morning", "night", "rose", "sat up", "called" or "before day".  Writes after/out/texts.out.  (The machine text is a machine's
reading; what the page quotes is read on the scan.)"""
import os, sys, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
L = open(os.path.expanduser('~/bradley/lit/rigaud/rigaud_djvu.txt'), encoding='utf-8', errors='replace').read().split('\n')
MON = {'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6, 'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12, 'dec': 12, 'sept': 9}
heads = []
for i in range(17360, 22700):
    t = re.sub(r'\s+', ' ', L[i]).strip(); m = re.match(r'^(17\d\d)[,.] (.*)$', t)
    if not m: continue
    rest = m.group(2).lower(); mo = [v for k, v in MON.items() if re.search(r'\b' + k + r'\b', rest)]; nums = [int(x) for x in re.findall(r'\b(\d{1,2})(?:th|d|st)?\b', rest)]
    if mo and nums: heads.append((i, int(m.group(1)), mo[0], nums[0], t))
ROWS = [('G', 1725, 12, 11, 'set back'), ('G', 1725, 12, 12, 'set back'), ('G', 1725, 12, 17, 'set back'), ('G', 1725, 12, 21, 'set back'), ('G', 1726, 1, 3, 'set back'), ('G', 1726, 3, 6, 'set back'), ('G', 1726, 3, 22, 'set back'),
        ('G', 1726, 4, 7, 'set back'), ('G', 1726, 12, 26, 'set back'), ('G', 1727, 12, 29, 'set back'), ('G', 1726, 4, 23, 'left'), ('G', 1727, 6, 6, 'left'), ('G', 1727, 6, 7, 'left'), ('C35', 1726, 11, 26, 'left')]
out = []; P = out.append; tally = {}
for star, y, m, d, what in ROWS:
    hs = [k for k, h in enumerate(heads) if h[1:4] == (y, m, d)]; found = []
    for k in hs:
        a = heads[k][0]; b = heads[k + 1][0] if k + 1 < len(heads) else a + 60
        text = re.sub(r'\s+', ' ', ' '.join(L[a + 1:b])).replace('¬ ', '')
        for sent in re.split(r'(?<=[.;])\s+', text):
            if re.search(r'\bmorning\b|\bnight\b|\brose\b|sat up|\bcalled\b|before day', sent, re.I): found.append(sent.strip()[:230])
    kind = 'morning' if any(re.search(r'\bmorning\b|\brose\b|before day', s, re.I) for s in found) else ('night' if any(re.search(r'\bnight\b|sat up', s, re.I) for s in found) else 'no word')
    tally[(what, kind)] = tally.get((what, kind), 0) + 1
    P('%-3s %d-%02d-%02d  %-8s  %d heading(s)  the text: %s' % (star, y, m, d, what, len(hs), kind))
    for s_ in found[:4]: P('       "%s"' % s_)
P('')
P('COUNTS for the 14 rows without a word in the heading (his setting, what the entry\'s text has): ' + '; '.join('%s, %s: %d' % (k[0], k[1], v) for k, v in sorted(tally.items())))
open(os.path.expanduser('~/kew/after/out/texts.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
