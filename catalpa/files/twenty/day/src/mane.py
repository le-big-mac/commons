#!/usr/bin/env python3
"""Which rows of Busch's Table V are dawn rows that the register books under the NEW civil date ("Mane"), and which continue a night?
From the register's own order of entry (parse2.py's rows in the order of the print, joined to Busch's rows by build.py's join):
within the rows of one date, in the register's order, a row whose star crosses before noon of the civil day (2.5 h to 12 h) is
   'mane'   if no row of the afternoon or evening (12 h to 24 h) stands before it under that date (it begins the date), and either such a row
            follows it under that date or the text before the date's first rows holds "Man";
   'night'  if a row of the afternoon or evening stands before it under that date (it continues the night);
   'alone'  if the date has morning rows only and no "Man" in the text (undecided).
Rows crossing between midnight and 2.5 h are 'night' unless they begin a date that has later rows.  Rows of Busch's table that are not joined
to a register row are 'unjoined'.  Writes out/mane.tsv: star, year, month, day (Busch's, new style), hour of the passage in the civil day, class.
usage: mane.py"""
import os, sys, bisect, collections
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
sys.path.insert(0, os.path.expanduser('~/register/src')); sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import parse2 as P
import rest as R
S0 = R.S0; stars = R.stars; SCALE = 33.6213 / 34.0
names = R.load_names(); cat = stars.load_bsc(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest(); table = dict(t5); table.update(tr)
STAR = {T: R.cat_star(cat, names[T][1]) for T in table}
B = []
for T in table:
    for w in table[T]:
        d = 17 if w['day'] == 1718 else w['day']; B.append((stars.jd_of(w['year'], w['month'], d), T, w['division'], w['year'], w['month'], d))
B.sort()
import re
DATE = re.compile(r'(?<![\d,])(\d{1,2})\.(?=\s)')
reg = []
for pg in sorted(P.heads):
    if pg < 204: continue
    text = P.page_text(pg); ps = P.pairs(text); rw = []; i = 0; prev_end = 0
    while i + 2 < len(ps):
        sg = P.agree(ps[i][2], ps[i + 1][2], ps[i + 2][2])
        if sg is not None and ps[i + 2][0] - ps[i][0] < 160:
            lab = ' '.join(text[prev_end:ps[i][0]].split()); rw.append(dict(star=ps[i][2], plumb=ps[i + 1][2], diff=ps[i + 2][2], side=sg, label=lab, exact=True)); prev_end = ps[i + 2][1]; i += 3
        else: i += 1
    if len(rw) * 3 < 0.6 * len(ps):
        cw = P.colwise(text, ps)
        if len(cw) > len(rw): rw = [dict(r, exact=False) for r in cw]
    for j, r in enumerate(rw): r['page'] = pg; r['i'] = j; reg.append(r)
# the join (as build.py): longest chain whose Busch dates never fall; a Busch row once; joins that do not sit with their star undone
best = {}; minkey = []
for ri, r in enumerate(reg):
    new = []
    for k, b in enumerate(B):
        if abs(b[2] - r['diff']) > 0.051: continue
        L = bisect.bisect_right([m[0] for m in minkey], b[0]); prev = minkey[L - 1][1] if L > 0 else None; new.append((L + 1, b[0], (ri, k), prev))
    for L, jd, key, prev in new:
        best[key] = prev
        if L > len(minkey): minkey.append((jd, key))
        elif jd < minkey[L - 1][0]: minkey[L - 1] = (jd, key)
key = minkey[-1][1]; chain = []
while key is not None: chain.append(key); key = best[key]
match = {}; usedk = set()
for ri, k in reversed(chain):
    if k in usedk: continue
    usedk.add(k); match[ri] = k
def pd_app(st, y, m, d):
    p = stars.apparent(st, S0.instants(st, y, m, d)[1], parts=True); return 324000.0 - (p['mean_dec'] + p['nut'] + p['aber']) / R.AS
val = collections.defaultdict(list)
for ri, k in match.items():
    b = B[k]; val[b[1]].append((ri, pd_app(STAR[b[1]], b[3], b[4], b[5]) - reg[ri]['side'] * reg[ri]['diff'] * SCALE))
for T, v in val.items():
    med = float(np.median([x for _, x in v]))
    for ri, x in v:
        if abs(x - med) > 5.0: del match[ri]
def hour(k):
    b = B[k]; ins = S0.instants(STAR[b[1]], b[3], b[4], b[5]); return ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
# blocks of the register: a new one where the text before a row holds a day's number with a full stop, or where the joined date changes
blocks = []; cur = []; curjd = None
for ri, r in enumerate(reg):
    newd = bool(r.get('exact')) and bool(DATE.search(r['label']))
    jd = B[match[ri]][0] if ri in match else None
    if cur and (newd or (jd is not None and curjd is not None and jd != curjd) or r['page'] != reg[cur[-1]]['page'] and not r.get('exact')):
        blocks.append(cur); cur = []; curjd = None
    cur.append(ri)
    if jd is not None: curjd = jd
if cur: blocks.append(cur)
cls = {}
for blk in blocks:
    hs = [hour(match[ri]) if ri in match else None for ri in blk]; man = 'Man' in ' '.join(reg[ri]['label'] for ri in blk[:4]); gone_night = False
    for pos, ri in enumerate(blk):
        if ri not in match: continue
        h = hs[pos]; prior = hs[:pos]; later_pm = any(x is not None and x >= 12.0 for x in hs[pos + 1:])
        if h >= 12.0: c = 'evening'
        elif any(x is not None and x > h + 0.3 for x in prior): c = 'night'          # a row of a later hour stands before it: the night went on past midnight
        elif gone_night: c = 'night'                                                 # a session is sorted whole
        elif h < 2.5 and not later_pm: c = 'night'                                   # a session that begins after midnight takes the evening's date (6 May 1728)
        elif man: c = 'mane'
        elif all(x is not None for x in prior): c = 'first'
        else: c = 'unsure'
        if c == 'night': gone_night = True
        cls[match[ri]] = (c, h)
# rows that could not be sorted by their own place in the register take the class of the other morning rows of THEIR DATE, when those agree
# (a dawn session is one session); marked with a star
bydate_k = collections.defaultdict(list)
for k, b in enumerate(B): bydate_k[b[0]].append(k)
inh = {}
for k, b in enumerate(B):
    h = hour(k)
    if not (2.5 <= h < 12.0): continue
    if k in cls and cls[k][0] != 'unsure': continue
    others = [cls[j] for j in bydate_k[b[0]] if j != k and j in cls and cls[j][0] in ('first', 'mane', 'night') and cls[j][1] < 12.0]
    civ = [o for o in others if o[0] in ('first', 'mane')]; nig = [o for o in others if o[0] == 'night']
    if civ and not nig: inh[k] = ('first*', h)
    elif nig and not civ: inh[k] = ('night*', h)
    elif civ and nig:
        near = min(others, key=lambda o: abs(o[1] - h)); inh[k] = ('first*' if near[0] in ('first', 'mane') else 'night*', h)
cls.update(inh)
# sorted on the scan by my checker (its report 117, section 2), where the program could not or went wrong: Busch's star, his new-style date
SCAN = {('S18', 1727, 11, 7): 'mane', ('S18', 1727, 11, 24): 'first', ('BD', 1728, 2, 27): 'first', ('GD', 1728, 2, 27): 'first', ('BD', 1729, 1, 31): 'mane', ('S18', 1729, 1, 31): 'mane',
        ('S18', 1729, 2, 1): 'mane', ('BD', 1729, 2, 17): 'first', ('GD', 1729, 2, 17): 'first', ('BD', 1728, 2, 21): 'first', ('GD', 1728, 2, 21): 'first', ('S05', 1729, 7, 23): 'first',
        ('S11', 1729, 10, 10): 'first', ('GD', 1729, 12, 26): 'first', ('GD', 1730, 3, 27): 'first', ('S18', 1728, 4, 1): 'night', ('S18', 1728, 2, 28): 'night',
        ('S16', 1727, 11, 25): 'first', ('S17', 1727, 11, 25): 'first', ('S18', 1727, 11, 25): 'first',                                       # the date mark "14." of November 1727 was missed
        ('S07', 1727, 10, 24): 'night', ('S08', 1727, 10, 24): 'night', ('S09', 1727, 10, 24): 'night', ('S11', 1727, 10, 24): 'night',        # the end of a night (pp. 218-219)
        ('S16', 1728, 2, 5): 'night', ('S17', 1728, 2, 5): 'night', ('S18', 1728, 2, 5): 'night', ('S16', 1731, 1, 8): 'night', ('S18', 1731, 1, 8): 'night'}
nscan = 0; changed = []
for k, b in enumerate(B):
    key = (b[1], b[3], b[4], b[5])
    if key in SCAN:
        old = cls.get(k, ('unjoined', hour(k)))[0]; nscan += 1
        if old.rstrip('*') != SCAN[key]: changed.append((key, old, SCAN[key]))
        cls[k] = (SCAN[key] + '+', hour(k))          # '+': set by the scan
assert nscan == len(SCAN), (nscan, len(SCAN))
print('rows set by the scan: %d; of them the program had otherwise: %s' % (nscan, changed))
out = open(os.path.expanduser('~/register/out/mane.tsv'), 'w'); out.write('# star\tyear\tmonth\tday (Busch, new style)\thour of the passage in the civil day\tclass\n')
cnt = collections.Counter()
for k, b in enumerate(B):
    c, h = cls.get(k, ('unjoined', hour(k))); cnt[c if not (c == 'unjoined' and 2.5 <= h < 12.0) else 'unjoined, morning'] += 1
    out.write('%s\t%d\t%d\t%d\t%.2f\t%s\n' % (b[1], b[3], b[4], b[5], h, c))
out.close()
print('Busch rows %d; joined %d; classes: %s' % (len(B), len(match), dict(cnt)))
print('blocks %d' % len(blocks))
for T in ('GD', 'BD', 'S18', 'S03', 'S05', 'S11'):
    c2 = collections.Counter(cls.get(k, ('unjoined', hour(k)))[0] if not (k not in cls and 2.5 <= hour(k) < 12.0) else 'unjoined, morning' for k, b in enumerate(B) if b[1] == T and b[0] < stars.jd_of(1731, 3, 15))
    print('   %-4s before 15 March 1731: %s' % (T, dict(c2)))

# ---- the order of entry within a date, counted (a check of the reading): M = rows crossing between 2.5 h and noon, E = from noon to midnight,
# N = from midnight to 2.5 h; the pattern of each block with joined rows, in the register's order
pat = collections.Counter(); ex = collections.defaultdict(list)
pout = open(os.path.expanduser('~/register/out/patterns.tsv'), 'w'); pout.write('# star\tyear\tmonth\tday (Busch, new style)\tthe order of entry of the date this row stands under (M morning, E afternoon and evening, N after midnight)\n')
for blk in blocks:
    hs = [hour(match[ri]) for ri in blk if ri in match]
    if not hs: continue
    s_ = ''.join('M' if 2.5 <= h < 12.0 else ('E' if h >= 12.0 else 'N') for h in hs); t_ = ''.join(ch for i, ch in enumerate(s_) if i == 0 or ch != s_[i - 1])
    pat[t_] += 1
    for ri in blk:
        if ri in match: b_ = B[match[ri]]; pout.write('%s\t%d\t%d\t%d\t%s\n' % (b_[1], b_[3], b_[4], b_[5], t_))
    if len(ex[t_]) < 3: ex[t_].append((reg[blk[0]]['page'], B[match[[ri for ri in blk if ri in match][0]]][3:6]))
pout.close()
print('the order of entry within a date (M morning, E afternoon and evening, N after midnight): ' + '; '.join('%s %d' % kv for kv in pat.most_common()))
print('   examples (page, Busch date of the first joined row): ' + '; '.join('%s: %s' % (k, v) for k, v in ex.items() if k in ('ME', 'EM', 'MEN', 'MEM', 'EN', 'ENM')))
