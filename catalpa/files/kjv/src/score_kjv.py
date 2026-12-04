# Where the Hebrew repeats itself, do two King James companies leave the English further apart than one company does?  The scoring.
# usage: python -I score_kjv.py MODE      (needs numpy)
#   MODE dry    : nothing of the King James or the Bishops' text is read: the Geneva Bible and Coverdale's alone, and made-up targets built from them
#   MODE sealed : the sealed lines K1 to K15
# For a pair of verses and a version, d is the share of words not common to the two verses in order (eng.d), under one spelling key.
# The model: d of the target version = a + (coefficients on d in the other versions) + s (1 - likeness of the two Hebrew verses) + k (the two verses stand in one book)
#            + c (the two verses fell to different companies).
# c is what a second company adds at equal disagreement in the earlier versions, among pairs of verses that stand in two books.
# Ranges (2.5 to 97.5 in 100): pairs of chapters that share a chapter are one group; whole groups drawn again, 1,000 draws, seed 20261204.
# A draw with fewer than two pairs on either side of the comparison is not counted.
import sys, os, csv, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng
HOME = os.path.expanduser('~'); MODE = sys.argv[1] if len(sys.argv) > 1 else 'dry'; SEED = 20261204; NB = 1000
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
EARLY = set('Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr'.split())      # Genesis to 2 Chronicles: Tyndale's part of Matthew's Bible (1537), from which the Great Bible and so the Bishops' came
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
V = {'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'coverdale': eng.load_bss(HOME + '/kjv/data/bss/coverdale.csv')}
if MODE == 'sealed':
    V['bishops'] = eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'); V['kjv1611'] = eng.load_usfm(HOME + '/kjv/data/kjb1611'); V['kjv1769'] = eng.load_bss(HOME + '/kjv/data/bss/kjv.csv')
A = collections.defaultdict(list)
for p in P:
    a, b = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2'])); ds = {name: eng.d(v.get(a, []), v.get(b, [])) for name, v in V.items()}
    if any(x is None for x in ds.values()): continue
    for name, x in ds.items(): A[name].append(x)
    A['diff'].append(float(p['kjv1'] != p['kjv2'])); A['bdiff'].append(float(p['bish1'] != p['bish2'])); A['unlike'].append(1 - float(p['sim'])); A['same'].append(float(p['book1'] == p['book2']))
    A['ident'].append(float(p['same_lemmas'])); A['early'].append(float(p['book1'] in EARLY and p['book2'] in EARLY)); A['cos'].append(''.join(sorted((p['kjv1'], p['kjv2'])))); A['grp'].append(find((p['book1'], p['ch1'])))
gid = {g: k for k, g in enumerate(sorted(set(A['grp'])))}; D = {k: np.array(v) for k, v in A.items() if k not in ('cos', 'grp')}; D['grp'] = np.array([gid[g] for g in A['grp']]); COS = np.array(A['cos'])
N = len(D['diff']); ALL = np.arange(N); print(f'pairs: {len(P)}; with words in both verses in every version: {N}; groups of pairs of chapters that share a chapter: {len(gid)}')
def fit(ix, target, covars, flag='diff'):
    X = np.column_stack([np.ones(len(ix))] + [D[c][ix] for c in covars] + [D['unlike'][ix], D['same'][ix], D[flag][ix]])
    return np.linalg.lstsq(X, D[target][ix], rcond=None)[0]
def sides(ix, flag='diff'):            # the two sides of the comparison that c makes: pairs in two books with the flag down, and pairs with the flag up
    return int(((D[flag][ix] == 0) & (D['same'][ix] == 0)).sum()), int((D[flag][ix] == 1).sum())
def boot(ix, fn, nb=NB):
    g = D['grp'][ix]; members = [ix[g == k] for k in np.unique(g)]; rng = np.random.default_rng(SEED); out = []
    for _ in range(nb):
        v = fn(np.concatenate([members[k] for k in rng.integers(0, len(members), len(members))]))
        if v is not None and v == v: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1], len(members), len(out)
def cfn(target, covars, flag='diff'):
    return lambda z: fit(z, target, covars, flag)[-1] if min(sides(z, flag)) >= 2 else None
def coef(ix, target, covars, flag='diff', label=''):
    n0, n1 = sides(ix, flag); nb = int((D['same'][ix] == 1).sum()); what = 'company' if flag == 'diff' else 'reviser'
    if n1 < 10 or n0 < 10: print(f'   {label}: too few pairs ({n0} in two books of one {what}, {n1} of two)'); return None
    b = fit(ix, target, covars, flag); c = b[-1]; lo, hi, ng, nd = boot(ix, cfn(target, covars, flag))
    print(f'   {label}: {n0} pairs in two books of one {what}, {n1} of two ({nb} more in one book); {ng} groups, {nd} draws counted; c {c:+.4f} ({lo:+.4f} to {hi:+.4f}); the other coefficients: ' + ', '.join(f'{nm} {v:+.3f}' for nm, v in zip(['a'] + covars + ['unlikeness of the Hebrew', 'one book'], b[:-1])))
    return c, lo, hi
KINDS = (('one company, one book', lambda: (D['diff'] == 0) & (D['same'] == 1)), ('one company, two books, one reviser', lambda: (D['diff'] == 0) & (D['same'] == 0) & (D['bdiff'] == 0)),
         ('one company, two books, two revisers', lambda: (D['diff'] == 0) & (D['same'] == 0) & (D['bdiff'] == 1)), ('two companies, one reviser', lambda: (D['diff'] == 1) & (D['bdiff'] == 0)), ('two companies, two revisers', lambda: (D['diff'] == 1) & (D['bdiff'] == 1)))
def means(names, only=None):
    for nm, f in KINDS:
        k = f() if only is None else f() & only
        print(f'   {nm:38s} {int(k.sum()):4d} pairs; mean d: ' + '; '.join(f'{v} {D[v][k].mean():.3f}' for v in names) + f'; unlikeness of the Hebrew {D["unlike"][k].mean():.3f}' if k.sum() else f'   {nm:38s}    0 pairs')
TWO = ALL[D['same'] == 0]; EAR = ALL[D['early'] == 1]; IDENT = ALL[D['ident'] == 1]; IDENT2 = ALL[(D['ident'] == 1) & (D['same'] == 0)]
def plain(name):                       # the pairs with the very same lemmas that stand in two books: mean d, and the share that are the same word for word, by one company and two
    z0 = IDENT2[D['diff'][IDENT2] == 0]; z1 = IDENT2[D['diff'][IDENT2] == 1]; o = ALL[(D['ident'] == 1) & (D['same'] == 1)]
    return f'{name}: mean d {D[name][z0].mean():.3f} ({len(z0)} pairs of one company) and {D[name][z1].mean():.3f} ({len(z1)} of two); the same word for word in {(D[name][z0] == 0).mean():.3f} and {(D[name][z1] == 0).mean():.3f} of them; in one book ({len(o)} pairs): mean d {D[name][o].mean():.3f}, the same word for word {(D[name][o] == 0).mean():.3f}'
if MODE == 'dry':
    print('\nthe Geneva Bible and Coverdale\'s (neither had the King James companies): mean d by kind of pair'); means(['geneva', 'coverdale'])
    print('\npairs with the very same lemmas in two books'); print('   ' + plain('geneva')); print('   ' + plain('coverdale'))
    print('\nthe model on a target that has no companies in it')
    g = coef(ALL, 'geneva', ['coverdale'], label='Geneva on Coverdale, all pairs'); coef(TWO, 'geneva', ['coverdale'], label='Geneva on Coverdale, pairs in two books'); coef(IDENT, 'geneva', ['coverdale'], label='Geneva on Coverdale, pairs with the very same lemmas')
    coef(EAR, 'geneva', ['coverdale'], label='Geneva on Coverdale, pairs with both verses in Genesis to 2 Chronicles')
    coef(ALL, 'coverdale', ['geneva'], label='Coverdale on Geneva, all pairs'); coef(EAR, 'coverdale', ['geneva'], label='Coverdale on Geneva, pairs with both verses in Genesis to 2 Chronicles')
    b = fit(ALL, 'geneva', ['coverdale']); X = np.column_stack([np.ones(N), D['coverdale'], D['unlike'], D['same'], D['diff']]); e = D['geneva'] - X @ b
    print(f'\nmade-up targets: Geneva, plus what the model leaves of Geneva (its scatter is {e.std():.3f}) given a sign by lot group by group, so that the scatter hangs together as the real does; plus c planted on the pairs of two companies')
    print('the share of 200 made-up targets in which c stands clear above nought (and below), ranges from 300 draws of groups; the model has Geneva and Coverdale as the earlier versions')
    rng = np.random.default_rng(1); NT = 200
    for scale in (1.0, 0.5):
        for plant in (0.0, 0.02, 0.04, 0.06):
            up = {'all pairs': 0, 'two books': 0}; dn = {'all pairs': 0, 'two books': 0}; cs = []
            for t in range(NT):
                sg = rng.choice([-1.0, 1.0], len(gid)); D['fake'] = D['geneva'] + scale * sg[D['grp']] * e + plant * D['diff']
                for nm, ix in (('all pairs', ALL), ('two books', TWO)):
                    lo, hi, ng, nd = boot(ix, cfn('fake', ['geneva', 'coverdale']), nb=300); up[nm] += lo > 0; dn[nm] += hi < 0
                cs.append(fit(ALL, 'fake', ['geneva', 'coverdale'])[-1])
            print(f'   scatter x {scale:.1f}, c planted {plant:.2f}: all pairs {up["all pairs"] / NT:.2f} ({dn["all pairs"] / NT:.2f}); pairs in two books {up["two books"] / NT:.2f} ({dn["two books"] / NT:.2f}); c over the targets: mean {np.mean(cs):+.4f}, spread {np.std(cs):.4f}')
    sys.exit()
COV = ['bishops', 'geneva', 'coverdale']
print('\nmean d by kind of pair, every version'); means(['kjv1611', 'kjv1769', 'bishops', 'geneva', 'coverdale'])
print('the same, pairs with the very same lemmas'); means(['kjv1611', 'kjv1769', 'bishops', 'geneva', 'coverdale'], only=D['ident'] == 1)
print('\nthe model: d in the 1611 King James on d in the Bishops\', Geneva and Coverdale, the unlikeness of the Hebrew, one book, and c for two companies')
k1 = coef(ALL, 'kjv1611', COV, label='all pairs')
k14 = coef(TWO, 'kjv1611', COV, label='pairs in two books')
k15 = coef(EAR, 'kjv1611', COV, label='pairs with both verses in Genesis to 2 Chronicles')
k3 = coef(ALL[D['bdiff'] == 0], 'kjv1611', COV, label='pairs that one Bishops\' reviser had')
k4 = coef(ALL[D['bdiff'] == 1], 'kjv1611', COV, label='pairs that two Bishops\' revisers had')
k5a = coef(ALL[(COS == 'CW') | (D['diff'] == 0)], 'kjv1611', COV, label='Westminster with Cambridge, against one company')
k5b = coef(ALL[(COS == 'OW') | (D['diff'] == 0)], 'kjv1611', COV, label='Westminster with Oxford, against one company')
k6 = coef(IDENT, 'kjv1611', COV, label='pairs with the very same lemmas')
k7 = coef(ALL, 'kjv1769', COV, label='the 1769 text for the King James, all pairs')
print('\nthe Bishops\' own layer: d in the Bishops\' on d in Geneva and Coverdale, the unlikeness of the Hebrew, one book, and c for two revisers')
k12 = coef(ALL, 'bishops', ['geneva', 'coverdale'], flag='bdiff', label='all pairs')
print('\na placebo: Geneva, which had no companies, as the target; the Bishops\' and Coverdale as the other versions; c for the King James companies')
k13 = coef(ALL, 'geneva', ['bishops', 'coverdale'], label='all pairs')
print('\npairs with the very same lemmas in two books, no model'); [print('   ' + plain(v)) for v in ('kjv1611', 'kjv1769', 'bishops', 'geneva', 'coverdale')]
def gap(f):                            # two companies less one, of the mean of f over the pairs drawn
    def fn(z):
        z0 = z[D['diff'][z] == 0]; z1 = z[D['diff'][z] == 1]
        return float(f(z1).mean() - f(z0).mean()) if len(z0) and len(z1) else None
    return fn
n80, n81 = int((D['diff'][IDENT2] == 0).sum()), int((D['diff'][IDENT2] == 1).sum()); enough = n80 >= 10 and n81 >= 10
g8 = gap(lambda z: D['kjv1611'][z]); k8 = g8(IDENT2); k8lo, k8hi, _, _ = boot(IDENT2, g8)
g9 = gap(lambda z: (D['kjv1611'][z] == 0).astype(float)); k9 = g9(IDENT2); k9lo, k9hi, _, _ = boot(IDENT2, g9)
S0 = ALL[D['diff'] == 0]; S1 = ALL[D['diff'] == 1]; dl = lambda z: float((D['kjv1611'][z] - D['bishops'][z]).mean())
k10 = dl(S0); k10lo, k10hi, _, _ = boot(S0, dl); k11 = dl(S1); k11lo, k11hi, _, _ = boot(S1, dl); S0b = S0[D['same'][S0] == 0]
print(f'd in the 1611 text less d in the Bishops\': one company {k10:+.4f} ({k10lo:+.4f} to {k10hi:+.4f}), {len(S0)} pairs; of them in two books {dl(S0b):+.4f}, {len(S0b)} pairs; two companies {k11:+.4f} ({k11lo:+.4f} to {k11hi:+.4f}), {len(S1)} pairs')
und = lambda t, thr=0.0: '; undecided: the limit lies inside the range' if t and t[1] <= thr <= t[2] else ''
f3 = lambda t: 'too few pairs' if t is None else f'{t[0]:+.4f} ({t[1]:+.4f} to {t[2]:+.4f})'
def Vd(name, ok, text): print(f'{name}: {"VOID" if ok is None else "HELD" if ok else "FAILED"}  ({text})')
print('\nthe lines, as worded')
Vd('K1', None if k1 is None else k1[0] > 0, f'c, all pairs: {f3(k1)}{und(k1)}')
Vd('K2', None if k1 is None else k1[0] >= 0.02, f'c against 0.02: {f3(k1)}{und(k1, 0.02)}')
Vd('K3', None if k3 is None else k3[0] > 0, f'c, pairs that one Bishops\' reviser had: {f3(k3)}{und(k3)}')
Vd('K4', None if k4 is None else k4[0] > 0, f'c, pairs that two Bishops\' revisers had: {f3(k4)}{und(k4)}')
Vd('K5', None if (k5a is None or k5b is None) else (k5a[0] > 0 and k5b[0] > 0), f'Westminster with Cambridge {f3(k5a)}; Westminster with Oxford {f3(k5b)}')
Vd('K6', None if k6 is None else k6[0] > 0, f'c, pairs with the very same lemmas: {f3(k6)}{und(k6)}')
Vd('K7', None if (k1 is None or k7 is None) else (k7[0] * k1[0] > 0 and abs(k7[0] - k1[0]) < 0.01), f'c with the 1769 text {f3(k7)}; with the 1611 text {f3(k1)}')
Vd('K8', (k8 > 0) if enough else None, f'mean d in the 1611 text, two companies less one, pairs with the very same lemmas in two books ({n80} and {n81} pairs): {k8:+.4f} ({k8lo:+.4f} to {k8hi:+.4f}){und((k8, k8lo, k8hi))}')
Vd('K9', (k9 < 0) if enough else None, f'the share that are the same English word for word, two companies less one, the same pairs: {k9:+.3f} ({k9lo:+.3f} to {k9hi:+.3f}){und((k9, k9lo, k9hi))}')
Vd('K10', k10 < 0, f'd in the 1611 text less d in the Bishops\', one company: {k10:+.4f} ({k10lo:+.4f} to {k10hi:+.4f}){und((k10, k10lo, k10hi))}')
Vd('K11', k11 > 0, f'the same, two companies: {k11:+.4f} ({k11lo:+.4f} to {k11hi:+.4f}){und((k11, k11lo, k11hi))}')
Vd('K12', None if k12 is None else k12[0] > 0, f'the Bishops\' own layer, c for two revisers: {f3(k12)}{und(k12)}')
Vd('K13', None if k13 is None else -0.04 <= k13[0] <= 0.01, f'the placebo, Geneva as target: c {f3(k13)}, against the band -0.04 to +0.01')
Vd('K14', None if k14 is None else k14[0] > 0, f'c, pairs in two books: {f3(k14)}{und(k14)}')
Vd('K15', None if k15 is None else k15[0] > 0, f'c, pairs with both verses in Genesis to 2 Chronicles: {f3(k15)}{und(k15)}')
