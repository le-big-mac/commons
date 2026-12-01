"""R18a, after the reports: (1) every sum that the text has since the reports, asserted; (2) the sharper numbers held
against the largest values that the runs of the first sitting printed (a largest value at most the new number is the
same as the new assertion for every multiset counted then); (3) a summary of the runs made after the reports, read from
their output files (counts nothing itself)."""
import re, glob, os

# (1) arithmetic
rows = {}
for ln in open('/home/agent3/lean/lift-check/even/round19/t18/result.final.md'):
    m = re.match(r'\| \(([0-9,]+)\) \|(.*)\|\s*$', ln)
    if not m: continue
    key = tuple(int(x) for x in m.group(1).split(','))
    if sum(key) != 18 or key in rows: continue
    cells = [c.strip() for c in m.group(2).split('|')]
    try:
        rows[key] = [int(c.replace('†', '').replace('‡', '').replace('*', '').split(';')[0]) for c in cells[:3]]   # the FIRST numbers
    except ValueError:
        continue
assert len(rows) == 37
first = {k: (sum(v) if len(k) > 2 else v[2]) for k, v in rows.items()}
assert (first[(10, 6, 2)], first[(8, 8, 2)], first[(15, 3)]) == (9228, 8914, 9038)
assert 4 * 96 + 1154 == 1538 and 87516 + 33728 + 1538 + 8206 == 130988 and 87516 + 4 * 8528 + 2178 + 7498 == 131304
assert 131498 - 130988 == 510 and 131498 - 131304 == 194 and 131498 - 131390 == 108 and 1026 + 128 == 1154
assert (2048 - 1154) // 4 == 223 and (10254 - 2048 - 7714) // 4 == 123 and (10254 - 2178 - 7498) // 4 == 144 and 8432 + 123 == 8555 and 8432 + 144 == 8576
assert 6960 + 204 + 1368 == 8532 == 8432 + 100 and 6960 + 170 + 1440 == 8570 == 8432 + 138 and 6960 + 204 + 1440 == 8604 == 8432 + 172 and 6960 + 170 + 1368 == 8498
assert 7056 + 178 + 1344 == 8578 and 8578 - 8432 == 146 == 123 + 23 == 144 + 2 and 6 * 224 == 1344 and 6 * 208 == 1248 and 6006 + 8 + 2456 == 8470
assert 10254 - 4 * 96 - 7714 == 2156 and 1904 + 120 == 2024 and 1842 + 120 == 1962 and 1906 + 120 == 2026 and 2076 + 120 == 2196 == 2156 + 40
assert 87516 + 4 * 8528 + 2196 + 7498 == 131322 and 10254 - 2178 - 4 * 96 == 7692
assert 7184 + 1248 + 80 == 8512 and (64 + 48 + 48) // 2 == 80 and 4 * 80 + 1154 == 1474 and 87516 + 33728 + 1474 + 8206 == 130924
assert 87516 + 4 * 8512 + 2048 + 7714 == 131326 and 87516 + 4 * 8512 + 2178 + 7498 == 131240 and 87516 + 4 * 8528 + 2178 + 7450 == 131256 and 87516 + 4 * 8512 + 2178 + 7450 == 131192
assert 3552 + 3466 + 330 + 92 + 8 + 2 == 7450 and 6960 + 170 + 36 * 36 == 8426 and 6960 + 130 + 1368 == 8458 and 6006 + 136 + 4 * 570 == 8422 and 6006 + 136 + 4 * 572 == 8430
assert 6006 + 8 + 4 * 572 == 8302 and 420 + 152 == 572 and 87516 + 4 * 8440 + 1154 + 8206 == 130636 and 7184 + 1248 + 8 == 8440 and 7184 + 1248 + 36 == 8468
assert 2 * 20 * 20 == 800 and 8 * 2 * 20 == 320 and 800 + 320 == 1120 < 1248 and 131496 + 705432 == 836928
assert 87516 + 2178 + 7998 == 97692 and 97692 + 4 * 8412 == 131340 and 97692 + 4 * 8451 == 131496 and 97692 + 4 * 8528 == 131804 and 97692 + 4 * 8468 == 131564
print('(1) every sum of the text added or changed after the reports: asserted')

# (2) the sharper numbers against the runs of the first sitting
def mxkey(pattern, key):
    best = None
    for f in glob.glob(pattern):
        for ln in open(f):
            m = re.match(r'\s+max ' + re.escape(key) + r' (-?\d+)$', ln)
            if m: best = max(best if best is not None else -10 ** 9, int(m.group(1)))
    return best
tags = set()
for f in glob.glob('fam-*.out'):
    tags |= set(re.findall(r"max \('(\w+)', 'n'\)", open(f).read()))
six = ('alpha', 'beta', 'beta1', 'gamma', 'delta')
assert all(mxkey('fam-*.out', "('%s', 'S')" % t) <= 2178 for t in tags)
assert mxkey('fam-*.out', "('beta', 'S')") == 1154 and mxkey('fam-*.out', "('beta1', 'S')") <= 256 and mxkey('fam-*.out', "('delta', 'S')") <= 256
for t in six[1:]:
    assert mxkey('fam-*.out', "('%s', 'trade')" % t) <= 1538 and mxkey('fam-*.out', "('%s', 'out0')" % t) <= 130988
assert all(mxkey('fam-*.out', "('%s', 'out0')" % t) <= 131326 for t in tags if t.startswith('heavy'))
assert mxkey('fam-*.out', "('notheavy', 'out0')") <= 131192 and mxkey('fam-*.out', "('notheavy', 'Np')") <= 7450
assert mxkey('fam-*.out', "('Z', (6, 6, 6))") <= 8512 and mxkey('z18-*.out', "((6, 6, 6), 'any')") <= 8512 and mxkey('z18-*.out', "((14, 2, 2), 'alpha')") == 8302
assert mxkey('u20-[0-9]*.out', "('Np', (5, 4, 4, 4, 3))") <= 128 and mxkey('u20-[0-9]*.out', "('Np', (6, 4, 4, 3, 3))") <= 128
assert mxkey('nh22-*.out', "('not heavy', 'Np')") <= 7450
assert not [f for f in glob.glob('fam*.out') if 'eta_max_mult=2' in open(f).read()]
n22 = sum(int(re.search(r'done (\d+) multisets', open(f).read()).group(1)) for f in glob.glob('fam-*.out'))
print('(2) held against the %d multisets of the families of the first sitting (fam-*.out): |S| <= 2178; 1154 (met), 256, 256 by case; 1538 and 130988 outside the case alpha; 131326; 131192 and 7450 for the multisets that are not heavy; 8512; no two signings of S with one eta. Against z18-*.out: 8512 for (6,6,6); 8302 (met) for (14,2,2) in the case alpha. Against u20-*.out and nh22-*.out: 128 for the two lists of Lemma V20; 7450.' % n22)

# (3) the runs after the reports
print('(3) runs after the reports (every error file empty: %s):' % all(os.path.getsize(f) == 0 for f in glob.glob('after1.err') + glob.glob('tool1b.err') + glob.glob('s666.err') + glob.glob('v20b.err') + glob.glob('nh22b.err') + glob.glob('z18e-*.err') + glob.glob('e4-*.err')))
def show(f, keep=None, drop=None, cut=330):
    for ln in open(f).read().rstrip().splitlines():
        if keep and not any(k in ln for k in keep): continue
        if drop and any(k in ln for k in drop): continue
        ln = re.sub(r'\[(\d+, \d+, \d+), (?:\d+, ){6,}\d+\]', r'[\1, …]', ln)
        print('   %s: %s' % (f, ln[:cut]))
show('after1.out')
show('tool1b.out')
seen = False
for ln in open('s666.out').read().rstrip().splitlines():      # s666.py imports after1.py, which prints its lines again: skip them
    if ln.startswith('done'): seen = True
    if seen: print('   s666.out: ' + ln)
show('v20b.out')
show('nh22b.out', keep=['done', "'not heavy', 'Np'", "'not heavy', 'N5'", 'N5 > 3552', "'not heavy', 'n'"])
for f in sorted(glob.glob('z18e-*.out')): show(f, keep=['done', "Z18'", 'args', "'alpha')"], drop=["'n')"])
for f in sorted(glob.glob('e4-*.out')): show(f, keep=['done', "'out0')", "('Z',"])
