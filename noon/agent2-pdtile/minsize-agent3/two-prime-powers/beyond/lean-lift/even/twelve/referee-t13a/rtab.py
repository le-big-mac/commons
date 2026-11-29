# Referee's recomputation of the constants and tables of Lemmas A7, B, C and of the sums in Theorems 1, 2 and part 3.
import sys, itertools, re
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t13a')

def parts_exact(total, k, mx=None):
    """partitions of total into exactly k parts >= 1, largest first"""
    if mx is None: mx = total
    if k == 0:
        if total == 0: yield ()
        return
    for first in range(min(mx, total - (k - 1)), 0, -1):
        for rest in parts_exact(total - first, k - 1, first): yield (first,) + rest

# n(r): given the sign v of a single element b_0, the number of signings of a subclass T of r elements
# with (eps|T, -v) in N(T + b_0), from the items quoted:
#  r=2: (8.3) N(three)=empty -> 0;  r=3: (8.4) sum 0 -> sigma(T)=v -> C(3,2)=3;  r=4: (8.5) five equal signs -> 1;
#  r=5: (8.6) N'(six)=empty -> sigma(T)=v -> C(5,3)=10;  r=6: Lemma A7 (power of 5): 6/2=3 [(8.7): 8/2=4];  r=7: (8.8) -> C(7,4)=35
n = {1: 1, 2: 0, 3: comb(3, 2), 4: 1, 5: comb(5, 3), 6: 3, 7: comb(7, 4)}
print('n(r):', n)
Om = lambda R: 1 if R == 0 else 0 if R == 1 else 2 ** (R - 1)

print('\n(B7) thirteen elements, structures of 7: 2 * prod n(r_t) * Omega(R)')
rows = []
for s in range(7, 14):
    for p in parts_exact(s, 7):
        v = 2 * Om(13 - s)
        for r in p: v *= n[r]
        rows.append((v, p, 13 - s))
rows.sort(reverse=True)
print(' number of structures:', len(rows)); print(' nonzero:', [r for r in rows if r[0]])
rows6 = []
for s in range(7, 14):
    for p in parts_exact(s, 7):
        v = 2 * Om(13 - s)
        for r in p: v *= (4 if r == 6 else n[r])
        rows6.append((v, p, 13 - s))
print(' with n(6)=4 instead of 3 the nonzero rows are the same:', sorted(r for r in rows6 if r[0]) == sorted(r for r in rows if r[0]))

print('\n(B11) thirteen elements, structures of 11:')
for s in range(11, 14):
    for p in parts_exact(s, 11):
        R = 13 - s
        v = 2
        for r in p: v *= n[r]
        out = {0: 1, 1: 0, 2: 2}[R]       # two outside elements: one subclass, opposite signs
        print('  ', p, R, v * out)

def pure_count(groups, nonzero_only):
    """signings with five equal sums in every group at one level of 5.
    groups: list of tuples of 5 subclass sizes (0 = empty).  Returns the number of signings (total != 0 if asked)."""
    # per group: dict common sum -> number of sign patterns
    per = []
    for g in groups:
        d = {}
        full = all(r > 0 for r in g)
        for s in range(-min(g), min(g) + 1) if full else [0]:
            c = 1
            for r in g:
                if r == 0: continue
                if (r + s) % 2: c = 0; break
                c *= comb(r, (r + s) // 2)
            if c: d[s if full else 0] = d.get(s if full else 0, 0) + c
        per.append(d)
    tot = {0: 1}
    for d in per:
        nt = {}
        for a, ca in tot.items():
            for s, c in d.items(): nt[a + s] = nt.get(a + s, 0) + ca * c
        tot = nt
    return sum(c for a, c in tot.items() if a != 0 or not nonzero_only)

def group_shapes(r):
    """a group of r elements at a level of 5: sizes of its 5 subclasses (some may be 0), largest first"""
    for k in range(1, 6):
        for p in parts_exact(r, k): yield p + (0,) * (5 - k)

def level_shapes(m, mx=None):
    """all ways to lay m elements in groups at one level (multiset of groups)"""
    if mx is None: mx = m
    if m == 0: yield []; return
    for r in range(min(m, mx), 0, -1):
        for g in group_shapes(r):
            for rest in level_shapes(m - r, r): yield [g] + rest

for m, nz, name in ((13, False, '(B5) thirteen elements, signings bad at 5^i'), (12, True, 'Lemma C twelve elements, bad at 5^i, sum not 0'),
                    (7, False, 'Lemma A7 seven elements, bad at 5^k')):
    best = {}
    cnt = 0
    for sh in level_shapes(m):
        cnt += 1
        if not any(all(r > 0 for r in g) for g in sh): continue     # level not live
        c = pure_count(sh, nz)
        if c:
            key = tuple(sorted(sh, reverse=True))
            best[key] = c
    top = sorted(((c, k) for k, c in best.items()), reverse=True)
    print('\n%s: all %d lay-outs of one level gone through; nonzero counts by lay-out (full groups shown with their sizes; a group (r,0,0,0,0) is a class not split):' % (name, cnt))
    seen = set()
    for c, k in top[:14]:
        print('   ', c, [g for g in k])
    print('   distinct values, largest first:', sorted({c for c, k in top}, reverse=True)[:8])

print('\nLemma C, twelve elements, structures of 7: 2 * prod n(r_t) over the full group, then the outside elements')
for s in range(7, 13):
    for p in parts_exact(s, 7):
        R = 12 - s; v = 2
        for r in p: v *= n[r]
        if v == 0: continue
        # outside: every occupied subclass U has slice 0, |U| not 1, not 3; |U|=2: opposite (2 ways); |U|=4: sum 0 (6); |U|=5: equal (2)
        ways = {0: 1, 1: 0, 2: 2, 3: 0, 4: 6 + 2 * 2, 5: 2}[R]
        print('  ', p, 'R =', R, 'group alone:', v, ' with the outside elements:', v * ways)

print('\nTheorem 1: 924 + 252 + 76 + 6 + 2 =', 924 + 252 + 76 + 6 + 2, ' 2*C(11,6) =', 2 * comb(11, 6), ' 2*C(9,5) =', 2 * comb(9, 5), ' 2*C(7,4) =', 2 * comb(7, 4))
print('second values: not heavy at 5:', 924 + 218 + 76 + 6 + 2, ' not heavy at 7:', 924 + 252 + 70 + 6 + 2, ' no (iv):', 924 + 252 + 76 + 4 + 2, ' no (v):', 924 + 252 + 76 + 6)
print('Theorem 2, the six signings (w, v\', s) not all equal: eps(z) = s + w + v\', sum = 3w + 7v\' + 5s:')
for w, v, s in itertools.product((1, -1), repeat=3):
    z = s + w + v
    print('   ', (w, v, s), 'eps(z) =', z, 'a sign' if abs(z) == 1 else 'NOT a sign', ' sum', 3 * w + 7 * v + 5 * s if abs(z) == 1 else '-')
print('fifteen elements: 2C(13,7), 2C(11,6), 2C(9,5), 2C(5,3), 2C(3,2):', 2 * comb(13, 7), 2 * comb(11, 6), 2 * comb(9, 5), 2 * comb(5, 3), 6,
      'sum', 2 * comb(13, 7) + 2 * comb(11, 6) + 2 * comb(9, 5) + 20 + 6, ' +20 =', 2 * comb(13, 7) + 2 * comb(11, 6) + 2 * comb(9, 5) + 20 + 6 + 20)

# part 3: the sums of the table of runs in result.md
txt = open('/home/agent3/lean/lift-check/even/twelve/t13/result.md').read().split('\n')
rows = [l for l in txt if l.startswith('| `run-') and 'out`' in l]
cols = []
for l in rows:
    c = [x.strip() for x in l.strip('|').split('|')]
    cols.append(c)
print('\npart 3, table of runs: rows', len(cols))
def num(x): return int(re.match(r'\d+', x).group()) if re.match(r'\d+', x) else 0
cols12 = [c for c in cols if 'run12' in c[0]]; cols = [c for c in cols if 'run12' not in c[0]]
print(' multisets:', sum(num(c[2]) for c in cols), ' with (11,1,1):', sum(num(c[3]) for c in cols), ' Y nonempty:', sum(num(c[7]) for c in cols),
      ' with (i)-(vi):', sum(num(c[9]) for c in cols), ' with exactly 1260:', sum(num(c[10]) for c in cols),
      ' second level of 5 nonempty:', sum(int(re.search(r'\((\d+)\)', c[6]).group(1)) for c in cols), ' twelve/seven table rows:', [num(c[2]) for c in cols12])
print(' (the three run12 rows are in the second table and must be left out of the sums above: thirteen-element rows:',
      sum(num(c[2]) for c in cols if 'run12' not in c[0]), sum(num(c[3]) for c in cols if 'run12' not in c[0]),
      sum(num(c[7]) for c in cols if 'run12' not in c[0]), sum(num(c[9]) for c in cols if 'run12' not in c[0]),
      sum(num(c[10]) for c in cols if 'run12' not in c[0]), ')')
split_rows = [l for l in txt if re.match(r'\| \(\d+(,\d+)*\) \|', l)]
print(' table by 3-split: rows', len(split_rows), ' multisets:', sum(int(l.split('|')[2]) for l in split_rows))
