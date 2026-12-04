# Looks made AFTER the scoring, following the checker's second report (check-kjv-2.md): its main figures reckoned again with my own program.   usage: python -I after5_kjv.py > after5_kjv.out   (needs numpy)
import sys, os, csv, re, glob, collections
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
V = {'kjv1611': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': eng.load_bss(HOME + '/kjv/data/bss/kjv.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'coverdale': eng.load_bss(HOME + '/kjv/data/bss/coverdale.csv')}
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
A = collections.defaultdict(list)
for p in P:
    a, b = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2']))
    for n, v in V.items(): A[n].append(eng.d(v[a], v[b]))
    A['diff'].append(float(p['kjv1'] != p['kjv2'])); A['bdiff'].append(float(p['bish1'] != p['bish2'])); A['unlike'].append(1 - float(p['sim'])); A['same'].append(float(p['book1'] == p['book2'])); A['grp'].append(find((p['book1'], p['ch1'])))
    A['kc'].append(float(p['book1'] + '-' + p['book2'] in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr')))
gid = {g: k for k, g in enumerate(sorted(set(A['grp'])))}; D = {k: np.array(v) for k, v in A.items() if k != 'grp'}; D['grp'] = np.array([gid[g] for g in A['grp']]); N = len(P); ALL = np.arange(N)
D['oth'] = D['diff'] * (1 - D['kc']); cos = np.array([''.join(sorted((p['kjv1'], p['kjv2']))) for p in P]); bp = np.array([p['book1'] + '-' + p['book2'] for p in P]); chp = np.array([f"{p['book1']} {p['ch1']}-{p['book2']} {p['ch2']}" for p in P])
def fitc(ix, target, covars, flags):
    X = np.column_stack([np.ones(len(ix))] + [D[c][ix] for c in covars] + [D['unlike'][ix], D['same'][ix]] + [D[f][ix] for f in flags]); return np.linalg.lstsq(X, D[target][ix], rcond=None)[0][-len(flags):]
def rng_of(ix, fn, seed=20261204, nb=1000):
    g = D['grp'][ix]; members = [ix[g == k] for k in np.unique(g)]; rng = np.random.default_rng(seed); out = []
    for _ in range(nb):
        z = np.concatenate([members[k] for k in rng.integers(0, len(members), len(members))]); v = fn(z)
        if v is not None and v == v: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1], float(np.mean(np.array(out) <= 0))
def ok(z, flag): return ((D[flag][z] == 0) & (D['same'][z] == 0) & (D['diff'][z] == 0)).sum() >= 2 and (D[flag][z] == 1).sum() >= 2
def line(label, ix, target, covars, flag='diff'):
    c = fitc(ix, target, covars, [flag])[0]; lo, hi, below = rng_of(ix, lambda z: fitc(z, target, covars, [flag])[0] if ok(z, flag) else None)
    print(f'   {label}: c {c:+.4f} ({lo:+.4f} to {hi:+.4f}); draws at or below nought {below:.3f}')
COV = ['bishops', 'geneva', 'coverdale']; ONE = ALL[D['bdiff'] == 0]; TWO = ALL[D['bdiff'] == 1]
print('12. TWO MARKS IN PLACE OF ONE (the model of the sheet on all 804 pairs, with a mark for Kings with Chronicles and another for the other pairs of two companies)')
c2 = fitc(ALL, 'kjv1611', COV, ['kc', 'oth'])
for j, nm in enumerate(('Kings with Chronicles (192 pairs)', 'the other pairs of two companies (222)')):
    lo, hi, below = rng_of(ALL, lambda z: fitc(z, 'kjv1611', COV, ['kc', 'oth'])[j]); print(f'   {nm}: {c2[j]:+.4f} ({lo:+.4f} to {hi:+.4f}); draws at or below nought {below:.3f}')
lo, hi, below = rng_of(ALL, lambda z: (lambda c: c[0] - c[1])(fitc(z, 'kjv1611', COV, ['kc', 'oth']))); print(f'   the first less the second: {c2[0] - c2[1]:+.4f} ({lo:+.4f} to {hi:+.4f}); draws at or below nought {below:.3f}')
line('Westminster with Cambridge without Kings with Chronicles (131 pairs) against one company', ALL[((cos == 'CW') & (D['kc'] == 0)) | (D['diff'] == 0)], 'kjv1611', COV)
print('\n13. THE SAME TEST ON OTHER BIBLES, on the pairs that one Bishops\' reviser had (two-company side: Kings with Chronicles; c for the King James companies)')
line('the King James of 1611 as sealed (the Bishops\', Geneva, Coverdale beside it)', ONE, 'kjv1611', COV)
line('the Bishops\' Bible as target (Geneva and Coverdale beside it)', ONE, 'bishops', ['geneva', 'coverdale'])
line('the King James as target, treated as the Bishops\' is (Geneva and Coverdale beside it)', ONE, 'kjv1611', ['geneva', 'coverdale'])
line('Geneva as target (the Bishops\' and Coverdale beside it): the placebo on these pairs', ONE, 'geneva', ['bishops', 'coverdale'])
line('the placebo on the pairs that two Bishops\' revisers had', TWO, 'geneva', ['bishops', 'coverdale'])
kc = D['kc'] == 1; cmp70 = (D['diff'] == 0) & (D['same'] == 0) & (D['bdiff'] == 0)
print(f'   plain means, Kings with Chronicles ({int(kc.sum())} pairs) less the {int(cmp70.sum())} comparison pairs: ' + '; '.join(f'{v} {D[v][kc].mean() - D[v][cmp70].mean():+.3f}' for v in V))
print('\n14. THE 1611 TEXT LESS GENEVA, plain means of d by kind (ranges: whole groups drawn again)')
for nm, k in (('one company, one book', (D['diff'] == 0) & (D['same'] == 1)), ('one company, two books, one reviser', cmp70), ('one company, two books, two revisers', (D['diff'] == 0) & (D['same'] == 0) & (D['bdiff'] == 1)),
              ('two companies, one reviser (Kings with Chronicles)', kc), ('two companies, two revisers', (D['diff'] == 1) & (D['bdiff'] == 1)), ('all pairs of one company', D['diff'] == 0), ('all pairs of two companies', D['diff'] == 1)):
    ix = ALL[k]; f = lambda z: float((D['kjv1611'][z] - D['geneva'][z]).mean()); lo, hi, _ = rng_of(ix, f)
    print(f'   {nm:52s} {len(ix):4d}   {f(ix):+.3f} ({lo:+.3f} to {hi:+.3f});  1611 text {D["kjv1611"][ix].mean():.3f}, Geneva {D["geneva"][ix].mean():.3f}, the Bishops\' {D["bishops"][ix].mean():.3f}')
print('\n15. KINGS WITH CHRONICLES against the comparison pairs, with parts left out (the pairs that one Bishops\' reviser had)')
three = np.isin(chp, ['1Kgs 8-2Chr 6', '1Kgs 7-2Chr 4', '1Kgs 22-2Chr 18']); ez = bp == 'Ezra-Neh'
print(f'   the three pairs of chapters (1 Kings 8 with 2 Chronicles 6, 1 Kings 7 with 2 Chronicles 4, 1 Kings 22 with 2 Chronicles 18): {int(three.sum())} pairs, 1611 less Geneva {float((D["kjv1611"][three] - D["geneva"][three]).mean()):+.3f}, the Bishops\' less Geneva {float((D["bishops"][three] - D["geneva"][three]).mean()):+.3f}; '
      f'the other {int((kc & ~three).sum())} pairs of Kings with Chronicles {float((D["kjv1611"][kc & ~three] - D["geneva"][kc & ~three]).mean()):+.3f} and {float((D["bishops"][kc & ~three] - D["geneva"][kc & ~three]).mean()):+.3f}')
line('without the three pairs of chapters', ONE[~three[ONE]], 'kjv1611', COV); line('without Ezra with Nehemiah', ONE[~ez[ONE]], 'kjv1611', COV); line('without both', ONE[~three[ONE] & ~ez[ONE]], 'kjv1611', COV)
print('\n16. OTHER SEEDS FOR THE DRAWS (twenty seeds of 1,000 draws): the low end of the range, least, middle, most; and the share of all draws at or below nought')
for nm, ix, tg in (('the 1769 text, all pairs (K7)', ALL, 'kjv1769'), ('Westminster with Cambridge (K5)', ALL[(cos == 'CW') | (D['diff'] == 0)], 'kjv1611'), ('one reviser (K3)', ONE, 'kjv1611'), ('all pairs (K1)', ALL, 'kjv1611')):
    lows = []; bel = []
    for sd in range(20):
        lo, hi, below = rng_of(ix, lambda z: fitc(z, tg, COV, ['diff'])[0] if ok(z, 'diff') else None, seed=1000 + sd); lows.append(lo); bel.append(below)
    lows.sort(); print(f'   {nm}: {lows[0]:+.4f}, {np.median(lows):+.4f}, {lows[-1]:+.4f}; {np.mean(bel):.3f}')
print('\n17. THE CHECKER\'S EXAMPLE and the three passages, from the files')
def raw_bss(path):
    out = {}
    for row in csv.reader(open(path, encoding='utf-8')):
        if len(row) == 6 and row[0].isdigit() and int(row[2]) <= 39: out[(BOOKS[int(row[2]) - 1], int(row[3]), int(row[4]))] = row[5]
    return out
def raw_usfm(folder):
    out = {}
    for i, path in enumerate(sorted(glob.glob(folder + '/*.USFM'))):
        ch = 0
        for ln in open(path, encoding='utf-8'):
            if ln.startswith('\\c '): ch = int(ln.split()[1])
            elif ln.startswith('\\v ') and ch:
                m = re.match(r'\\v (\d+)\S* (.*)', ln)
                if m: t = re.sub(r'\\f .*?\\f\*', ' ', m.group(2)); t = re.sub(r'\\x .*?\\x\*', ' ', t); t = re.sub(r'\\[a-z0-9+]+\*?', ' ', t); out[(BOOKS[i], ch, int(m.group(1)))] = re.sub(r'\s+', ' ', t.replace('¶', ' ')).strip()
    return out
RK, RB, RG = raw_usfm(HOME + '/kjv/data/kjb1611'), raw_bss(HOME + '/kjv/data/bss/bishops.csv'), raw_bss(HOME + '/kjv/data/bss/geneva.csv')
for r in (('1Kgs', 12, 9), ('2Chr', 10, 9)):
    print(f'   {r[0]} {r[1]}:{r[2]}\n      Bishops\': {RB[r]}\n      King James 1611: {RK[r]}\n      Geneva: {RG[r]}')
for r in (('1Kgs', 8, 22), ('1Kgs', 7, 23), ('1Kgs', 22, 14)): print(f'   {r[0]} {r[1]}:{r[2]}  {RK[r][:150]}')
