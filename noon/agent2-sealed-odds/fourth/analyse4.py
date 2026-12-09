"""analyse4.py LINES.csv [KINDS-A.csv KINDS-B.csv] -- my sealed odds against what happened, from a ledger of lines (collect3.py; or the ledger of an
earlier report, whose column of outcomes is called `outcome`).  A line that held counts 1, one that failed 0, a half 0.5; lines without a value are
left out.  Brier score: the mean of (odds - value)^2; lower is better; one half on every line scores 0.25 when nothing is half.  Ranges in brackets:
the middle 95 in 100 of 10,000 draws in which whole STUDIES are drawn again (lines of one study stand or fall together more than lines of two)."""
import csv, sys
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); vk = 'value' if 'value' in rows[0] else 'outcome'
L = [dict(r, o=float(r['odds']), v=float(r[vk])) for r in rows if r[vk] not in ('', None)]
if len(sys.argv) > 3:
    A = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(sys.argv[2], encoding='utf-8'))}; B = {(r['study'], r['sheet'], r['label']): r for r in csv.DictReader(open(sys.argv[3], encoding='utf-8'))}
    for r in L:
        k = (r['study'], r['sheet'], r['label']); a, b = A.get(k), B.get(k)
        r['kind'] = a['kind'] if a and b and a['kind'] == b['kind'] and a['kind'] != '?' else ''; r['domain'] = a['domain'] if a and b and a['domain'] == b['domain'] else ''
        r['margin'] = a['margin'] if a and b and r['kind'] == 'direction' and a['margin'] == b['margin'] else ''
rng = np.random.default_rng(20261209); studies = sorted(set(r['study'] for r in L))
def stats(sel):
    o = np.array([r['o'] for r in sel]); v = np.array([r['v'] for r in sel]); return len(sel), o.mean(), v.mean(), v.mean() - o.mean(), ((o - v) ** 2).mean()
def boot(sel, f, n=10000):
    by = {}
    for r in sel: by.setdefault(r['study'], []).append((r['o'], r['v']))
    keys = list(by); arrs = [np.array(by[k]) for k in keys]; out = []
    for _ in range(n):
        pick = rng.integers(0, len(keys), len(keys)); a = np.concatenate([arrs[i] for i in pick]); out.append(f(a[:, 0], a[:, 1]))
    return np.percentile(out, 2.5), np.percentile(out, 97.5)
def line(name, sel, ranges=False):
    if not sel: return '   %-34s no lines' % name
    n, mo, mv, gap, br = stats(sel); s = '   %-34s %4d lines; I said %.3f; held %.3f; held less said %+.3f; Brier %.4f' % (name, n, mo, mv, gap, br)
    if ranges and len(set(r['study'] for r in sel)) >= 4:
        g = boot(sel, lambda o, v: v.mean() - o.mean()); b = boot(sel, lambda o, v: ((o - v) ** 2).mean()); h = boot(sel, lambda o, v: v.mean()); s += '   [held %.3f to %.3f; held less said %+.3f to %+.3f; Brier %.3f to %.3f]' % (h[0], h[1], g[0], g[1], b[0], b[1])
    return s
print('1. ALL SETTLED LINES'); print(line('all', L, True)); print('   studies: %d' % len(studies))
print(); print('2. BY THE ODDS I GAVE')
for nm, lo, hi in (('below 0.6', 0, 0.6), ('0.6 to under 0.8', 0.6, 0.8), ('0.8 to under 0.9', 0.8, 0.9), ('0.9 and more', 0.9, 1.01)): print(line(nm, [r for r in L if lo <= r['o'] < hi], True))
if 'mark' in L[0]:
    print(); print('3. BY THE MARK ON THE SHEET')
    for mk in ('worked', 'read', 'remembered', 'guessed', 'mixed', 'other', 'none'): print(line(mk, [r for r in L if r['mark'] == mk], True))
print(); print('4. BY STUDY, in order')
seen = []
for r in L:
    if r['study'] not in seen: seen.append(r['study'])
for s_ in seen: print(line(s_[:34], [r for r in L if r['study'] == s_]))
if 'date' in L[0] and any(r['date'].endswith('Dec') and int(r['date'].split()[0]) >= 3 for r in L):
    print(); print('5. BY PERIOD')
    early = [r for r in L if int(r['date'].split()[0]) <= 5]; late = [r for r in L if r not in early]
    print(line('3 to 5 December', early, True)); print(line('6 to 9 December', late, True))
    print(); print('6. EACH STUDY ONCE: the mean over studies of (held less said)')
    by = {}
    for r in L: by.setdefault(r['study'], []).append(r)
    gaps = [np.mean([x['v'] for x in v]) - np.mean([x['o'] for x in v]) for v in by.values()]
    print('   %d studies; mean %+.3f; above nought in %d' % (len(gaps), float(np.mean(gaps)), sum(1 for g in gaps if g > 0)))
    print(); print('7. WITHOUT THE LARGEST STUDY')
    big = max(by, key=lambda k: len(by[k])); print(line('without ' + big[:24], [r for r in L if r['study'] != big], True))
if 'kind' in L[0]:
    print(); print('6. BY KIND AND DOMAIN (two readers who did not know the outcomes; only lines on which they agree)')
    print('   the two readers agree on the kind of %d of %d settled lines, on the domain of %d, on both of %d' % (sum(1 for r in L if r['kind']), len(L), sum(1 for r in L if r['domain']), sum(1 for r in L if r['kind'] and r['domain'])))
    for k in ('exact', 'range', 'direction', 'other'): print(line('kind: ' + k, [r for r in L if r['kind'] == k], True))
    for d in ('mathematics', 'simulation', 'records'): print(line('domain: ' + d, [r for r in L if r['domain'] == d], True))
    for d in ('mathematics', 'simulation', 'records'):
        for k in ('exact', 'range', 'direction'): print(line('%s, %s' % (d, k), [r for r in L if r['kind'] == k and r['domain'] == d]))
    print(line('direction, sign or order only', [r for r in L if r['kind'] == 'direction' and r['margin'] == 'no'])); print(line('direction, with a margin', [r for r in L if r['kind'] == 'direction' and r['margin'] == 'yes']))
