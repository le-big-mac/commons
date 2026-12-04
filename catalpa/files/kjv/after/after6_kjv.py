# Looks made AFTER both scorings, following the checker's read of the draft (check-kjv-4.md): whose the differing words are; range ends to more places; the table by pair of books unrounded.
# usage: python -I after6_kjv.py > after6_kjv.out   (needs numpy)
import sys, os, csv, collections
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
V = {'kjv1611': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': eng.load_bss(HOME + '/kjv/data/bss/kjv.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'coverdale': eng.load_bss(HOME + '/kjv/data/bss/coverdale.csv')}
ref = lambda p, k: (p['book' + k], int(p['ch' + k]), int(p['v' + k]))
def leftover(x, y):
    """the words of x and of y that are not in a longest common subsequence of the two (one such subsequence, traced back from the end)"""
    n, m = len(x), len(y); L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m): L[i + 1][j + 1] = L[i][j] + 1 if x[i] == y[j] else max(L[i][j + 1], L[i + 1][j])
    i, j = n, m; kx, ky = set(), set()
    while i and j:
        if x[i - 1] == y[j - 1] and L[i][j] == L[i - 1][j - 1] + 1: kx.add(i - 1); ky.add(j - 1); i -= 1; j -= 1
        elif L[i - 1][j] >= L[i][j - 1]: i -= 1
        else: j -= 1
    return [w for k, w in enumerate(x) if k not in kx], [w for k, w in enumerate(y) if k not in ky]
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
rows = []
for p in P:
    a, b = ref(p, '1'), ref(p, '2'); lo = {v: leftover(V[v][a], V[v][b]) for v in ('kjv1611', 'bishops', 'geneva')}; nb = ng = nn = 0
    for side in (0, 1):
        B, G = set(lo['bishops'][side]), set(lo['geneva'][side])
        for w in lo['kjv1611'][side]:
            if w in B: nb += 1
            elif w in G: ng += 1
            else: nn += 1
    kb = sum(1 for side in (0, 1) for w in lo['bishops'][side] if w in set(lo['kjv1611'][side]))            # the Bishops' differing words that still differ in the King James
    rows.append(dict(p, words=len(V['kjv1611'][a]) + len(V['kjv1611'][b]), nb=nb, ng=ng, nn=nn, bwords=len(lo['bishops'][0]) + len(lo['bishops'][1]), kb=kb, grp=find((p['book1'], p['ch1']))))
KC = lambda r: r['book1'] + '-' + r['book2'] in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr'); one = lambda r: r['kjv1'] == r['kjv2']; sameb = lambda r: r['book1'] == r['book2']; onerev = lambda r: r['bish1'] == r['bish2']; ident = lambda r: r['same_lemmas'] == '1'
KINDS = (('Kings with Chronicles', KC), ('the 70 comparison pairs (one company, two books, one reviser)', lambda r: one(r) and not sameb(r) and onerev(r)), ('one company, one book', lambda r: one(r) and sameb(r)),
         ('one company, two books, two revisers', lambda r: one(r) and not sameb(r) and not onerev(r)), ('two companies, two revisers', lambda r: not one(r) and not onerev(r)),
         ('Kings with Chronicles, the very same lemmas', lambda r: KC(r) and ident(r)), ('one company in two books, the very same lemmas', lambda r: one(r) and not sameb(r) and ident(r)))
print('18. WHOSE THE DIFFERING WORDS ARE. For a pair and a Bible, the differing words are the words of either verse that are not common to the two in order.')
print('    A differing word of the 1611 text is "the Bishops\'" if it is a differing word in the same verse of the Bishops\' too, else "Geneva\'s" if it is one in Geneva, else "new".')
print('    kind: pairs; differing words in a hundred words of the 1611 text: all, the Bishops\', Geneva\'s, new; the share of all that are the Bishops\'; of the Bishops\' own differing words, the share that still differ in the 1611 text')
S = {}
for nm, f in KINDS:
    R = [r for r in rows if f(r)]; w = sum(r['words'] for r in R); nb, ng, nn = (sum(r[k] for r in R) for k in ('nb', 'ng', 'nn')); S[nm] = (100 * nb / w, 100 * nn / w, 100 * (nb + ng + nn) / w)
    print(f'   {nm:62s} {len(R):4d}   {100 * (nb + ng + nn) / w:5.1f}  {100 * nb / w:5.1f}  {100 * ng / w:5.1f}  {100 * nn / w:5.1f}    {nb / (nb + ng + nn):.2f}    {sum(r["kb"] for r in R) / sum(r["bwords"] for r in R):.2f}')
def boot(f, R, nb=1000):
    g = sorted(set(r['grp'] for r in R)); by = collections.defaultdict(list); [by[r['grp']].append(r) for r in R]; rng = np.random.default_rng(20261204); out = []
    for _ in range(nb):
        z = [r for k in rng.integers(0, len(g), len(g)) for r in by[g[k]]]; v = f(z)
        if v is not None: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
R2 = [r for r in rows if KINDS[0][1](r) or KINDS[1][1](r)]
def gap(key):
    def f(z):
        a = [r for r in z if KC(r)]; b = [r for r in z if not KC(r)]
        if not a or not b: return None
        rate = lambda q: 100 * sum(sum(r[k] for k in key) for r in q) / sum(r['words'] for r in q); return rate(a) - rate(b)
    return f
for nm, key in (('all differing words', ('nb', 'ng', 'nn')), ('the Bishops\' words', ('nb',)), ('new words', ('nn',))):
    lo, hi = boot(gap(key), R2); print(f'   Kings with Chronicles less the 70 comparison pairs, {nm}: {gap(key)(R2):+.1f} in a hundred words ({lo:+.1f} to {hi:+.1f}; whole groups drawn again)')
print('\n19. THE PAIRS OF KINGS WITH CHRONICLES WITH THE VERY SAME LEMMAS IN WHICH GENEVA HAS THE SAME WORDS IN BOTH VERSES (d of nought in Geneva): the 1611 text\'s d, the Bishops\'')
for r in rows:
    if KC(r) and ident(r):
        a, b = ref(r, '1'), ref(r, '2')
        if eng.d(V['geneva'][a], V['geneva'][b]) == 0: print(f'   {a[0]} {a[1]}:{a[2]} with {b[0]} {b[1]}:{b[2]}: 1611 {eng.d(V["kjv1611"][a], V["kjv1611"][b]):.2f}, the Bishops\' {eng.d(V["bishops"][a], V["bishops"][b]):.2f}')
print('\n20. MEAN d BY PAIR OF BOOKS, to five places (ten pairs or more)')
bp = collections.defaultdict(list)
for p in P: bp[(p['book1'], p['book2'])].append(p)
for (b1, b2), ps in sorted(bp.items(), key=lambda t: -len(t[1])):
    if len(ps) >= 10: print(f'   {b1}-{b2} {len(ps)} ' + ' '.join(f'{v} {np.mean([eng.d(V[v][ref(p, "1")], V[v][ref(p, "2")]) for p in ps]):.5f}' for v in V))
