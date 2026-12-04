# Looks made AFTER the sealed scoring of the King James sheet (none of this was sealed).   usage: python -I after_kjv.py > after_kjv.out   (needs numpy)
# 1 by pair of books; 2 Kings with Chronicles chapter by chapter; 3 the model again under other spelling keys and with one group left out; 4 what the model leaves over;
# 5 of the words that differ between the two verses of a pair, how many differed the same way in an earlier Bible; 6 which words; 7 how near each book stays to the Bishops' and to Geneva.
import sys, os, csv, re, glob, collections, difflib
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; SEED = 20261204
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
def raw_bss(path):
    out = {}
    for row in csv.reader(open(path, encoding='utf-8')):
        if len(row) == 6 and row[0].isdigit() and int(row[2]) <= 39: out[(BOOKS[int(row[2]) - 1], int(row[3]), int(row[4]))] = row[5]
    return out
def raw_usfm(folder):
    out = {}
    for i, path in enumerate(sorted(glob.glob(folder + '/*.USFM'))):
        ch = 0
        for line in open(path, encoding='utf-8'):
            if line.startswith('\\c '): ch = int(line.split()[1])
            elif line.startswith('\\v ') and ch:
                m = re.match(r'\\v (\d+)\S* (.*)', line)
                if not m: continue
                t = re.sub(r'\\f .*?\\f\*', ' ', m.group(2)); t = re.sub(r'\\x .*?\\x\*', ' ', t); t = re.sub(r'\\[a-z0-9+]+\*?', ' ', t); out[(BOOKS[i], ch, int(m.group(1)))] = re.sub(r'\s+', ' ', t.replace('¶', ' ')).strip()
    return out
RAW = {'kjv1611': raw_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': raw_bss(HOME + '/kjv/data/bss/kjv.csv'), 'bishops': raw_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': raw_bss(HOME + '/kjv/data/bss/geneva.csv'), 'coverdale': raw_bss(HOME + '/kjv/data/bss/coverdale.csv')}
NAMES = list(RAW)
ABBR = {'ye': 'the', 'yt': 'that', 'wt': 'with', 'yu': 'thou', 'ym': 'them', 'yei': 'thei'}
def words(text, mode='sealed'):
    text = text.replace('&', ' and ').replace('¶', ' ')
    if mode == 'nonames': toks = [t for k, t in enumerate(re.findall(r"[A-Za-z]+", text)) if not (t[0].isupper() and k > 0)]          # a rough rule: a capital inside the verse is a name (or LORD, God)
    else: toks = re.findall(r"[A-Za-z]+", text)
    ws = [eng.key(t) for t in toks]
    if mode == 'abbr': ws = [ABBR.get(w, w) for w in ws]
    if mode == 'hard': ws = [re.sub(r'[aeiou]', '', ABBR.get(w, w)) or w for w in ws]
    return ws
def table(mode):
    W = {n: {k: words(t, mode) for k, t in RAW[n].items()} for n in NAMES}; par = {}
    def find(x):
        while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
        return x
    for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
    A = collections.defaultdict(list); keep = []
    for p in P:
        a, b = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2'])); ds = {n: eng.d(W[n].get(a, []), W[n].get(b, [])) for n in NAMES}
        if any(x is None for x in ds.values()): continue
        for n, x in ds.items(): A[n].append(x)
        A['diff'].append(float(p['kjv1'] != p['kjv2'])); A['bdiff'].append(float(p['bish1'] != p['bish2'])); A['unlike'].append(1 - float(p['sim'])); A['same'].append(float(p['book1'] == p['book2'])); A['ident'].append(float(p['same_lemmas']))
        A['grp'].append(find((p['book1'], p['ch1']))); keep.append(p)
    gid = {g: k for k, g in enumerate(sorted(set(A['grp'])))}; D = {k: np.array(v) for k, v in A.items() if k != 'grp'}; D['grp'] = np.array([gid[g] for g in A['grp']])
    return D, keep, W, {k: g for g, k in gid.items()}
def fit(D, ix, target, covars, flag='diff'):
    X = np.column_stack([np.ones(len(ix))] + [D[c][ix] for c in covars] + [D['unlike'][ix], D['same'][ix], D[flag][ix]]); return np.linalg.lstsq(X, D[target][ix], rcond=None)[0], X
def sides(D, ix, flag='diff'): return int(((D[flag][ix] == 0) & (D['same'][ix] == 0)).sum()), int((D[flag][ix] == 1).sum())
def coef(D, ix, target, covars, flag='diff', nb=1000):
    c = fit(D, ix, target, covars, flag)[0][-1]; g = D['grp'][ix]; members = [ix[g == k] for k in np.unique(g)]; rng = np.random.default_rng(SEED); out = []
    for _ in range(nb):
        z = np.concatenate([members[k] for k in rng.integers(0, len(members), len(members))])
        if min(sides(D, z, flag)) >= 2: out.append(fit(D, z, target, covars, flag)[0][-1])
    out.sort(); return f'{c:+.4f} ({out[int(0.025 * len(out))]:+.4f} to {out[int(0.975 * len(out)) - 1]:+.4f})'
COV = ['bishops', 'geneva', 'coverdale']
D, K, W, GN = table('sealed'); N = len(K); ALL = np.arange(N); bp = np.array([p['book1'] + '-' + p['book2'] for p in K]); cos = np.array([''.join(sorted((p['kjv1'], p['kjv2']))) for p in K])
print('1. BY PAIR OF BOOKS (ten pairs or more): pairs, companies, mean d in each version, and the King James of 1611 less Geneva and less the Bishops\'')
print(f'   {"books":12s} {"n":>4s} {"co":>3s}  kjv1611 kjv1769 bishops  geneva coverd.   kjv-gen  kjv-bish')
for name, n in collections.Counter(bp).most_common():
    if n < 10: continue
    k = bp == name; m = {v: D[v][k].mean() for v in NAMES}
    print(f'   {name:12s} {n:4d} {cos[k][0]:>3s}  ' + ' '.join(f'{m[v]:7.3f}' for v in NAMES) + f'   {m["kjv1611"] - m["geneva"]:+.3f}    {m["kjv1611"] - m["bishops"]:+.3f}')
for label, k in (('one company, one book', (D['diff'] == 0) & (D['same'] == 1)), ('one company, two books', (D['diff'] == 0) & (D['same'] == 0)), ('Kings with Chronicles', np.array([b in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr') for b in bp])),
                 ('other pairs of Westminster with Cambridge', (cos == 'CW') & ~np.array([b in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr') for b in bp])), ('Westminster with Oxford', cos == 'OW'), ('Cambridge with Oxford', cos == 'CO')):
    if k.sum(): m = {v: D[v][k].mean() for v in NAMES}; print(f'   {label:42s} {int(k.sum()):4d}  ' + ' '.join(f'{m[v]:7.3f}' for v in NAMES) + f'   {m["kjv1611"] - m["geneva"]:+.3f}    {m["kjv1611"] - m["bishops"]:+.3f}')
print('\n2. KINGS WITH CHRONICLES, pair of chapters by pair of chapters (five pairs of verses or more): pairs, mean d in the 1611 text and in Geneva, the difference')
kc = collections.defaultdict(list)
for i, p in enumerate(K):
    if bp[i] in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr'): kc[(p['book1'], int(p['ch1']), p['book2'], int(p['ch2']))].append(i)
up = dn = 0
for (b1, c1, b2, c2), ix in sorted(kc.items(), key=lambda t: (BOOKS.index(t[0][0]), t[0][1])):
    a, g = D['kjv1611'][ix].mean(), D['geneva'][ix].mean(); up += a > g; dn += a < g
    if len(ix) >= 5: print(f'   {b1} {c1} with {b2} {c2}: {len(ix):3d}  {a:.3f}  {g:.3f}  {a - g:+.3f}')
print(f'   of {len(kc)} pairs of chapters, the 1611 text has the larger mean d in {up} and the smaller in {dn}')
print('\n3. THE MODEL AGAIN (all after the sealing): other spelling keys; one group left out')
SUB = {'all pairs (K1)': lambda D: ALL, 'pairs in two books (K14)': lambda D: ALL[D['same'] == 0], 'one Bishops\' reviser (K3)': lambda D: ALL[D['bdiff'] == 0], 'Westminster with Cambridge (K5)': lambda D: ALL[(cos == 'CW') | (D['diff'] == 0)],
       'Westminster with Oxford (K5)': lambda D: ALL[(cos == 'OW') | (D['diff'] == 0)], 'inside Genesis to 2 Chronicles (K15)': lambda D: ALL[np.array([p['book1'] in BOOKS[:14] and p['book2'] in BOOKS[:14] for p in K])]}
for mode, what in (('sealed', 'the sealed key'), ('abbr', 'the sealed key, with ye, yt, wt, yu, ym read as the, that, with, thou, them'), ('hard', 'that, and the vowels dropped'), ('nonames', 'the sealed key, words with a capital inside the verse left out (names, LORD, God)')):
    Dm, Km, Wm, _ = table(mode); assert len(Km) == N, (mode, len(Km))
    print(f'   {what}: mean d over all pairs ' + ', '.join(f'{v} {Dm[v].mean():.3f}' for v in NAMES))
    for nm, f in SUB.items(): print(f'      {nm}: c {coef(Dm, f(Dm), "kjv1611", COV, nb=400)}; with the 1769 text {coef(Dm, f(Dm), "kjv1769", COV, nb=400)}')
    print(f'      the placebo (K13), Geneva as target: c {coef(Dm, ALL, "geneva", ["bishops", "coverdale"], nb=400)}')
print('   one group left out at a time (the sealed key): c over all pairs and among the pairs of one Bishops\' reviser')
res = []
for g in np.unique(D['grp']):
    ix = ALL[D['grp'] != g]; ix3 = ix[D['bdiff'][ix] == 0]; n = int((D['grp'] == g).sum())
    c1 = fit(D, ix, 'kjv1611', COV)[0][-1]; c3 = fit(D, ix3, 'kjv1611', COV)[0][-1] if min(sides(D, ix3)) >= 2 else float('nan'); res.append((c1, c3, n, GN[g]))
c1s = [r[0] for r in res]; c3s = [r[1] for r in res]
print(f'      all pairs: c from {min(c1s):+.4f} to {max(c1s):+.4f} over the {len(res)} groups; one reviser: {np.nanmin(c3s):+.4f} to {np.nanmax(c3s):+.4f}')
for r in sorted(res)[:3] + sorted(res)[-3:]: print(f'         without the group of {r[3][0]} {r[3][1]} ({r[2]} pairs of verses): all pairs {r[0]:+.4f}; one reviser {r[1]:+.4f}')
b = np.array([p['book1'] + '-' + p['book2'] for p in K]); noez = ALL[b != 'Ezra-Neh']; print(f'   without Ezra with Nehemiah: all pairs {coef(D, noez, "kjv1611", COV, nb=400)}; one reviser {coef(D, noez[D["bdiff"][noez] == 0], "kjv1611", COV, nb=400)}')
for only, lab in ((['geneva'], 'Geneva alone as the earlier version'), (['bishops'], 'the Bishops\' alone'), (['bishops', 'geneva'], 'the Bishops\' and Geneva')): print(f'   {lab}: all pairs {coef(D, ALL, "kjv1611", only, nb=400)}; one reviser {coef(D, ALL[D["bdiff"] == 0], "kjv1611", only, nb=400)}')
print('\n4. WHAT THE MODEL LEAVES OVER')
bb, X = fit(D, ALL, 'kjv1611', COV); e = D['kjv1611'] - X @ bb; print(f'   scatter of d in the 1611 text {D["kjv1611"].std():.3f}; left over by the model {e.std():.3f} (Geneva given Coverdale, in the dry run: 0.125)')
print('\n5. OF THE WORDS THAT DIFFER between the two verses of a pair in the 1611 text (one word standing for one word), how many differed in the same way in an earlier Bible')
def subs(x, y):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if tag == 'replace' and i2 - i1 == j2 - j1: out += list(zip(x[i1:i2], y[j1:j2]))
    return out
kinds = (('one company, one book', (D['diff'] == 0) & (D['same'] == 1)), ('one company, two books', (D['diff'] == 0) & (D['same'] == 0)), ('Kings with Chronicles', np.array([x in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr') for x in bp])),
         ('Westminster with Cambridge, other', (cos == 'CW') & ~np.array([x in ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr') for x in bp])), ('Westminster with Oxford', cos == 'OW'))
allsubs = {}
for label, k in kinds:
    tot = inb = ing = ine = 0; cnt = collections.Counter()
    for i in ALL[k & (D['ident'] == 1)]:
        p = K[i]; a, b2 = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2']))
        for x, y in subs(W['kjv1611'][a], W['kjv1611'][b2]):
            tot += 1; cnt[tuple(sorted((x, y)))] += 1; hb = hg = False
            B1, B2 = set(W['bishops'][a]), set(W['bishops'][b2]); G1, G2 = set(W['geneva'][a]), set(W['geneva'][b2])
            hb = x in B1 and y in B2 and x not in B2 and y not in B1; hg = x in G1 and y in G2 and x not in G2 and y not in G1; inb += hb; ing += hg; ine += hb or hg
    allsubs[label] = cnt; n = int((k & (D['ident'] == 1)).sum())
    print(f'   {label:36s} {n:3d} pairs with the very same lemmas; {tot:3d} such words; the same difference in the Bishops\' {inb / max(tot, 1):.2f}, in Geneva {ing / max(tot, 1):.2f}, in either {ine / max(tot, 1):.2f}')
print('\n6. WHICH WORDS (pairs with the very same lemmas; one word for one word; under the spelling key; three times or more)')
for label, cnt in allsubs.items(): print(f'   {label}: ' + '; '.join(f'{x}/{y} {n}' for (x, y), n in cnt.most_common(40) if n >= 3))
print('   examples: pairs of two companies whose Hebrew is the same in every word and form, and whose 1611 English differs most')
ex = sorted([i for i in ALL if D['diff'][i] == 1 and int(K[i]['same_forms']) and D['kjv1611'][i] > 0], key=lambda i: -D['kjv1611'][i])
for i in ex[:12]:
    p = K[i]; a, b2 = (p['book1'], int(p['ch1']), int(p['v1'])), (p['book2'], int(p['ch2']), int(p['v2']))
    print(f'      {a[0]} {a[1]}:{a[2]}  {RAW["kjv1611"][a]}\n      {b2[0]} {b2[1]}:{b2[2]}  {RAW["kjv1611"][b2]}\n         d: 1611 {D["kjv1611"][i]:.2f}, Bishops\' {D["bishops"][i]:.2f}, Geneva {D["geneva"][i]:.2f}')
print('\n7. HOW NEAR EACH BOOK OF THE 1611 TEXT STAYS TO THE BISHOPS\' AND TO GENEVA: mean over the book\'s verses of d between the King James verse and the same verse in the other Bible')
co = lambda bk: 'W' if bk in BOOKS[:12] else 'C' if bk in BOOKS[12:22] else 'O'
per = collections.defaultdict(lambda: [0.0, 0.0, 0]); perc = collections.defaultdict(lambda: [0.0, 0.0, 0])
for ref, w in W['kjv1611'].items():
    x, y = eng.d(w, W['bishops'].get(ref, [])), eng.d(w, W['geneva'].get(ref, []))
    if x is None or y is None: continue
    for t in (per[ref[0]], perc[co(ref[0])]): t[0] += x; t[1] += y; t[2] += 1
for c in 'WCO': t = perc[c]; print(f'   company {c}: {t[2]:5d} verses; to the Bishops\' {t[0] / t[2]:.3f}; to Geneva {t[1] / t[2]:.3f}; nearer Geneva by {t[0] / t[2] - t[1] / t[2]:+.3f}')
for bk in BOOKS: t = per[bk]; print(f'   {bk:5s} {co(bk)} {t[2]:5d}  {t[0] / t[2]:.3f}  {t[1] / t[2]:.3f}  {t[0] / t[2] - t[1] / t[2]:+.3f}')
