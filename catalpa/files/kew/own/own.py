#!/usr/bin/env python3
"""own.py: the journal's own stated result for each night of gamma Draconis ("Hence the star is 9",0 south"; "16,5 by which this star is now
south of the mark"), pulled from the machine text of Rigaud's edition, beside Auwers's "observed" column (data/table1.tsv), by the table's
date.  An entry may state results for several stars: every stated result of the entry is listed, and the one nearest his figure is the
one compared (so a difference shown here is the least the entry allows).  The machine text is a machine's reading: every row that
differs is to be read on the scan before it is told.  Writes own/out/own.out."""
import os, sys, re
sys.dont_write_bytecode = True
H = os.path.expanduser
L = open(H('~/bradley/lit/rigaud/rigaud_djvu.txt'), encoding='utf-8', errors='replace').read().split('\n')
MON = {'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6, 'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12, 'dec': 12, 'sept': 9}
heads = []
for i in range(17360, 22700):
    t = re.sub(r'\s+', ' ', L[i]).strip(); m = re.match(r'^(17\d\d)[,.] (.*)$', t)
    if not m: continue
    rest = m.group(2).lower(); mo = [v for k, v in MON.items() if re.search(r'\b' + k + r'\b', rest)]; nums = [int(x) for x in re.findall(r'\b(\d{1,2})(?:th|d|st)?\b', rest)]
    if mo and nums: heads.append((i, int(m.group(1)), mo[0], nums[0], t))
def results(a, b):
    text = re.sub(r'\s+', ' ', ' '.join(L[a + 1:b])).replace('¬ ', ''); out = []
    for m in re.finditer(r'(\d{1,2})\s*["\'”″′]*\s*[,.]\s*(\d)\s*(?:["\'”″′]*\s*)?(?:\+\s*\d\s*rev\.?\s*)?(?:by which (?:this|the) star (?:is|appears) now )?(south|north)', text):
        out.append((float(m.group(1) + '.' + m.group(2)) * (1 if m.group(3) == 'south' else -1), text[max(0, m.start() - 40):m.end()]))
    return out
T = [l.rstrip('\n').split('\t') for l in open(H('~/kew/data/table1.tsv'), encoding='utf-8') if not l.startswith('#')]; G = [r for r in T if r[5] == 'G']
out = []; P = out.append; found = 0; none = 0; rowsout = []
P('date (table)   his observed   the journal\'s result nearest it   difference   (all results stated in the entry)')
for r in G:
    y, m, d = int(r[2]), int(r[3]), int(r[4]); his = float(r[6])
    hs = [k for k, h in enumerate(heads) if h[1:4] == (y, m, d)]
    if (y, m, d) == (1726, 5, 1): hs = [k for k, h in enumerate(heads) if h[1:4] == (1726, 4, 29)]          # the night of 1 May is told in the entry headed 29 April
    res = []
    for k in hs: res += results(heads[k][0], heads[k + 1][0] if k + 1 < len(heads) else heads[k][0] + 80)
    if not res: none += 1; P('%d-%02d-%02d   %7.2f        (no stated result found in the machine text)' % (y, m, d, his)); continue
    best = min(res, key=lambda x: abs(x[0] - his)); found += 1; diff = best[0] - his
    P('%d-%02d-%02d   %7.2f        %6.1f                          %+6.2f      %s' % (y, m, d, his, best[0], diff, ' '.join('%.1f' % x[0] for x in res)))
    rowsout.append(((y, m, d), his, best[0], diff, best[1]))
P('')
big = [x for x in rowsout if abs(x[3]) > 0.15]
P('rows of gamma Draconis: %d; with a stated result found: %d; none found: %d; differing by more than 0.15: %d' % (len(G), found, none, len(big)))
for (y, m, d), his, jo, diff, ctx in big: P('   DIFFERS  %d-%02d-%02d  his %.2f, the journal %.1f (%+.2f)   "...%s"' % (y, m, d, his, jo, diff, ctx[-110:]))
ds = sorted(x[3] for x in rowsout if abs(x[3]) <= 0.15); P('the others: his less... the journal less his, middle value %+.3f, from %+.2f to %+.2f (%d rows)' % (ds[len(ds) // 2], ds[0], ds[-1], len(ds)))
open(H('~/kew/own/out/own.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
