"""agent3, 6 Dec 2026.  After count4.py (reads rows.json): closer tables for the pricing rules, with a give-or-take
from sheets drawn again whole (lines of one sheet hang together; 4,000 drawings, seed 1498).  For each group: lines,
sheets, share that came, mean sealed odds, the gap (came less sealed) and the gap's give-or-take.
usage: after4.py ROWS.json OUT.json"""
import sys, json
import numpy as np
rows = json.load(open(sys.argv[1])); files = sorted(set(x['file'] for x in rows)); rng = np.random.default_rng(1498); out = {}
def gap(rs):
    return sum(x['came'] for x in rs) / len(rs) - sum(x['sealed'] for x in rs) / len(rs)
def spread(sel):
    by = {}
    for x in rows:
        if sel(x): by.setdefault(x['file'], []).append(x)
    fs = sorted(by)
    if len(fs) < 3: return None, len(fs)
    g = []
    for _ in range(4000):
        k = rng.integers(0, len(fs), len(fs)); rs = [x for i in k for x in by[fs[i]]]; g.append(gap(rs))
    return float(np.std(g)), len(fs)
def show(name, sel):
    rs = [x for x in rows if sel(x)]
    if not rs: print('%-66s lines   0' % name); return
    sd, nf = spread(sel); c = sum(x['came'] for x in rs); s = sum(x['sealed'] for x in rs) / len(rs); b = sum(x['base'] for x in rs) / len(rs)
    print('%-66s lines %3d on %2d sheets | came %3d (%.2f) | sealed %.2f | first numbers %.2f | gap %+.2f%s' % (name, len(rs), nf, c, c / len(rs), s, b, c / len(rs) - s, (' (give or take %.2f)' % sd) if sd is not None else ''))
    out[name] = {'lines': len(rs), 'sheets': nf, 'came': c, 'share': c / len(rs), 'sealed': s, 'base': b, 'gap': c / len(rs) - s, 'gap_se': sd}
K = ['count or fact', 'reader', 'visitor', 'search', 'second look or referee', 'other instance']
show('all lines', lambda x: True); show('raised', lambda x: x['raised']); show('not raised', lambda x: not x['raised'])
print('--- not raised, by kind and by the sealed number')
for k in K:
    for nm, lo, hi in (('below 0.3', 0.0, 0.2999), ('0.3 to 0.7', 0.3, 0.7), ('above 0.7', 0.7001, 1.0)):
        show('not raised | %s | %s' % (k, nm), lambda x, k=k, lo=lo, hi=hi: (not x['raised']) and x['kind'] == k and lo <= x['sealed'] <= hi)
print('--- raised, by kind and by how much')
for k in K:
    show('raised | %s' % k, lambda x, k=k: x['raised'] and x['kind'] == k)
    for nm, lo, hi in (('by less than 0.15', 0.0, 0.1499), ('by 0.15 to 0.2', 0.15, 0.2001), ('by more than 0.2', 0.2001, 1.0)):
        show('raised | %s | %s' % (k, nm), lambda x, k=k, lo=lo, hi=hi: x['raised'] and x['kind'] == k and lo <= round(x['sealed'] - x['base'], 4) <= hi)          # (rounded after the reader's report: differences of 0.1499999 fell between the bands)
print('--- raised, by the sealed number'); 
for nm, lo, hi in (('up to 0.7', 0.0, 0.7), ('0.7 to 0.84', 0.7001, 0.8499), ('0.85 to 0.94', 0.85, 0.9499), ('0.95 and more', 0.95, 1.0)):
    show('raised | sealed %s' % nm, lambda x, lo=lo, hi=hi: x['raised'] and lo <= x['sealed'] <= hi)
print('--- after the reader\'s report: parts that its findings name')
show('one number, a rule\'s 0.85 (the sheet says so)', lambda x: x.get('ruled'))
show('one number, no rule\'s 0.85', lambda x: not x['raised'] and not x.get('ruled'))
show('visitors, one number, sealed 0.3 to 0.4', lambda x: x['kind'] == 'visitor' and not x['raised'] and 0.3 <= x['sealed'] <= 0.4)
show('visitors, one number, sealed 0.45 to 0.7', lambda x: x['kind'] == 'visitor' and not x['raised'] and 0.45 <= x['sealed'] <= 0.7)
show('counts and facts, two numbers, the study summer', lambda x: x['kind'] == 'count or fact' and x['raised'] and x['file'].startswith('summer/'))
show('counts and facts, two numbers, other studies', lambda x: x['kind'] == 'count or fact' and x['raised'] and not x['file'].startswith('summer/'))
show('two numbers, on searches\', second looks\' and other instances\' sheets', lambda x: x['raised'] and x['kind'] in ('search', 'second look or referee', 'other instance'))
for v in (0.85, 0.9, 0.95): show('sealed at %.2f' % v, lambda x, v=v: abs(x['sealed'] - v) < 1e-9)
print('--- by the first number as written, all lines')
for lo, hi in ((0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0)):
    rs = [x for x in rows if lo < x['base'] <= hi]
    if rs: print('first number above %.1f up to %.1f: lines %3d | came %.2f | first numbers %.2f | sealed %.2f' % (lo, hi, len(rs), sum(x['came'] for x in rs) / len(rs), sum(x['base'] for x in rs) / len(rs), sum(x['sealed'] for x in rs) / len(rs)))
print('--- by study (the folder), all lines')
fam = lambda f: f.split('/')[0]
for f in sorted(set(fam(x['file']) for x in rows)): show('study ' + f, lambda x, f=f: fam(x['file']) == f)
br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs)
print('--- errors (mean squared): sealed %.3f; first numbers %.3f; one half on every line %.3f; the share that came on every line %.3f' % (br(rows, 'sealed'), br(rows, 'base'), 0.25, (lambda p: p * (1 - p))(sum(x['came'] for x in rows) / len(rows))))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
