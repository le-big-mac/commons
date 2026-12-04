# More looks made AFTER the sealed scoring (none sealed).   usage: python -I after2_kjv.py > after2_kjv.out   (needs numpy)
# 8 on the same sentences, how far each side of a pair stands from the Bishops' and from Geneva; 9 one word standing for one word between the two sides: do the swaps run one way?
import sys, os, csv, re, glob, collections, difflib
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; SEED = 20261204
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
W = {'kjv1611': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': eng.load_bss(HOME + '/kjv/data/bss/kjv.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv')}
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for p in P: par[find((p['book1'], p['ch1']))] = find((p['book2'], p['ch2']))
ref = lambda p, k: (p['book' + k], int(p['ch' + k]), int(p['v' + k]))
def boot(vals, grps, nb=1000):
    vals = np.array(vals); g = np.array(grps); u = sorted(set(grps)); members = [np.where(g == k)[0] for k in u]; rng = np.random.default_rng(SEED); out = []
    for _ in range(nb): out.append(vals[np.concatenate([members[k] for k in rng.integers(0, len(members), len(members))])].mean())
    out.sort(); return out[int(0.025 * nb)], out[int(0.975 * nb) - 1]
KC = ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr')
SETS = (('Kings with Chronicles (first side Kings, Westminster; second Chronicles, Cambridge)', lambda p: p['book1'] + '-' + p['book2'] in KC),
        ('Samuel with Chronicles (Westminster; Cambridge)', lambda p: p['book1'] in ('1Sam', '2Sam') and p['book2'] in ('1Chr', '2Chr')),
        ('Genesis with Chronicles (Westminster; Cambridge)', lambda p: p['book1'] == 'Gen' and p['book2'] == '1Chr'),
        ('Kings with Isaiah (Westminster; Oxford)', lambda p: p['book1'] == '2Kgs' and p['book2'] == 'Isa'),
        ('Kings with Jeremiah (Westminster; Oxford)', lambda p: p['book1'] == '2Kgs' and p['book2'] == 'Jer'),
        ('Samuel with Psalms (Westminster; Cambridge)', lambda p: p['book1'] == '2Sam' and p['book2'] == 'Ps'),
        ('Ezra with Nehemiah (Cambridge both)', lambda p: p['book1'] == 'Ezra' and p['book2'] == 'Neh'),
        ('Exodus with Exodus (Westminster both; first side the earlier chapter)', lambda p: p['book1'] == 'Exod' and p['book2'] == 'Exod'),
        ('1 Kings with 2 Kings and 2 Kings with 2 Kings (Westminster both)', lambda p: p['book1'] in ('1Kgs', '2Kgs') and p['book2'] == '2Kgs'))
print('8. ON THE SAME SENTENCES, HOW FAR EACH SIDE OF A PAIR STANDS FROM THE EARLIER BIBLES: mean over the pairs of d between the King James verse (1611) and the same verse of the other Bible,')
print('   first side, second side, and second less first with its range (whole groups drawn again); then the same for Geneva against the Bishops\'')
for label, f in SETS:
    S = [p for p in P if f(p)]; g = [find((p['book1'], p['ch1'])) for p in S]
    if len(S) < 10: continue
    print(f'   {label}: {len(S)} pairs')
    for a, b, nm in (('kjv1611', 'bishops', 'King James to the Bishops\''), ('kjv1611', 'geneva', 'King James to Geneva'), ('geneva', 'bishops', 'Geneva to the Bishops\'')):
        x1 = [eng.d(W[a][ref(p, '1')], W[b].get(ref(p, '1'), [])) for p in S]; x2 = [eng.d(W[a][ref(p, '2')], W[b].get(ref(p, '2'), [])) for p in S]
        ok = [k for k in range(len(S)) if x1[k] is not None and x2[k] is not None]; dd = [x2[k] - x1[k] for k in ok]; lo, hi = boot(dd, [g[k] for k in ok])
        print(f'      {nm:28s} {np.mean([x1[k] for k in ok]):.3f}  {np.mean([x2[k] for k in ok]):.3f}   {np.mean(dd):+.3f} ({lo:+.3f} to {hi:+.3f})')
print('\n9. ONE WORD STANDING FOR ONE WORD between the two sides of a pair, in the 1611 text: how often each way (first side has the first word and the second side the second; then the other way round)')
def subs(x, y):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if tag == 'replace' and i2 - i1 == j2 - j1: out += list(zip(x[i1:i2], y[j1:j2]))
    return out
for label, f in SETS:
    S = [p for p in P if f(p)]
    if len(S) < 10: continue
    cnt = {v: collections.Counter() for v in W}; tot = collections.Counter()
    for p in S:
        for v in W:
            for x, y in subs(W[v].get(ref(p, '1'), []), W[v].get(ref(p, '2'), [])): cnt[v][(x, y)] += 1; tot[v] += 1
    seen = set(); rows = []
    for (x, y), n in cnt['kjv1611'].most_common():
        k = tuple(sorted((x, y)))
        if k in seen: continue
        seen.add(k); a, b = cnt['kjv1611'][(k[0], k[1])], cnt['kjv1611'][(k[1], k[0])]
        if a + b >= 4: rows.append((a + b, f'{k[0]}/{k[1]} {a}:{b} (1769 {cnt["kjv1769"][(k[0], k[1])]}:{cnt["kjv1769"][(k[1], k[0])]}; Bishops\' {cnt["bishops"][(k[0], k[1])]}:{cnt["bishops"][(k[1], k[0])]}; Geneva {cnt["geneva"][(k[0], k[1])]}:{cnt["geneva"][(k[1], k[0])]})'))
    print(f'   {label}: {len(S)} pairs; such words: 1611 {tot["kjv1611"]}, 1769 {tot["kjv1769"]}, Bishops\' {tot["bishops"]}, Geneva {tot["geneva"]}')
    for n, t in sorted(rows, reverse=True)[:14]: print('      ' + t)
print('\n   the same words over whole books of the 1611 text (how often in a thousand words), by company and for Kings and Chronicles')
co = lambda bk: 'W' if bk in BOOKS[:12] else 'C' if bk in BOOKS[12:22] else 'O'
tc = collections.defaultdict(collections.Counter); nw = collections.Counter()
for (bk, ch, v), ws in W['kjv1611'].items():
    for key in (co(bk), 'Kings' if bk in ('1Kgs', '2Kgs') else 'Chronicles' if bk in ('1Chr', '2Chr') else None, 'Samuel' if bk in ('1Sam', '2Sam') else None):
        if key: tc[key].update(ws); nw[key] += len(ws)
for w in ('unto', 'to', 'which', 'that', 'upon', 'on', 'into', 'but', 'saith', 'said', 'also', 'so', 'then', 'now', 'therefor', 'wherefor', 'becaus', 'for'):
    print(f'      {w:9s} ' + '  '.join(f'{k} {1000 * tc[k][eng.key(w)] / nw[k]:6.2f}' for k in ('W', 'C', 'O', 'Samuel', 'Kings', 'Chronicles')))
