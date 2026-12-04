# How the verses of the 1611 King James begin, book by book, where the Hebrew verse begins with the conjunction "and": a follow-up to the King James sheet.
# usage: python -I begin.py MODE   (needs numpy)     MODE dry: counts of verses only, no English read.   MODE sealed: the lines B1 to B6.
# A unit is a verse whose first Hebrew word begins with the conjunction (its parsing begins "HC/"), that has words in all three English versions, and that is NOT a verse of any of the 804 pairs
# of the first sheet (those were looked at before this sheet was written).  For a book and a version, s is the share of the book's units whose English begins with the word And.
# a = s in the 1611 King James less s in Geneva, on the same verses.  Ranges for B1, B2: whole chapters drawn again, 1,000 draws, seed 20261204.
import sys, os, csv, re, itertools, collections, xml.etree.ElementTree as ET
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
MODE = sys.argv[1] if len(sys.argv) > 1 else 'dry'; BOOKS = eng.BOOKS; DATA = HOME + '/kjv/data/oshb'; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'; SEED = 20261204; MINU = 40
vm = {}; partial = set()
for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
    if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
    else: partial.add(v.get('wlc'))
first = {}; seen = collections.Counter()
for b in BOOKS:
    for v in ET.parse(f'{DATA}/{b}.xml').getroot().iter(NS + 'verse'):
        r = v.get('osisID')
        if r in partial: continue
        kb, kc, kv = vm.get(r, r).split('.'); k = (kb, int(kc), int(kv)); seen[k] += 1; ws = [w.get('morph') or '' for w in v if w.tag == NS + 'w']
        if ws: first[k] = ws[0]
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t')); inpair = set()
for p in P: inpair.add((p['book1'], int(p['ch1']), int(p['v1']))); inpair.add((p['book2'], int(p['ch2']), int(p['v2'])))
units = [k for k, m in first.items() if m.startswith('HC/') and seen[k] == 1 and k not in inpair]          # a reference that two Hebrew verses share is left out
co = lambda bk: 'W' if bk in BOOKS[:12] else 'C' if bk in BOOKS[12:22] else 'O'
if MODE == 'dry':
    n = collections.Counter(k[0] for k in units); print(f'verses whose Hebrew begins with the conjunction, outside the pairs: {len(units)} (verses of the pairs left out: {len(inpair)})')
    print('by book: ' + '; '.join(f'{b} {n[b]}' for b in BOOKS)); print(f'books with {MINU} such verses or more: ' + ' '.join(b for b in BOOKS if n[b] >= MINU)); sys.exit()
W = {'kjv': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv')}
U = [k for k in units if all(W[v].get(k) for v in W)]; A = {v: np.array([float(W[v][k][0] == 'and') for k in U]) for v in W}; bk = np.array([k[0] for k in U]); ch = np.array([f'{k[0]} {k[1]}' for k in U])
print(f'units: {len(U)} of {len(units)} have words in all three versions')
print(f'\nby book: units; the share that begin with And in the 1611 King James, Geneva, the Bishops\'; a (King James less Geneva); King James less the Bishops\'')
a = {}; ab = {}
for b in BOOKS:
    k = bk == b
    if k.sum() == 0: continue
    s = {v: A[v][k].mean() for v in W}; a[b] = s['kjv'] - s['geneva']; ab[b] = s['kjv'] - s['bishops']
    print(f'   {b:5s} {co(b)} {int(k.sum()):5d}   {s["kjv"]:.3f}  {s["geneva"]:.3f}  {s["bishops"]:.3f}   {a[b]:+.3f}   {ab[b]:+.3f}' + ('' if k.sum() >= MINU else '   (too few to count as a book)'))
def contrast(g1, g2, other):
    k1 = np.isin(bk, g1); k2 = np.isin(bk, g2); f = lambda m1, m2: (A['kjv'][m1].mean() - A[other][m1].mean()) - (A['kjv'][m2].mean() - A[other][m2].mean()); val = f(k1, k2)
    ix = np.where(k1 | k2)[0]; cl = ch[ix]; members = [ix[cl == c] for c in np.unique(cl)]; rng = np.random.default_rng(SEED); out = []
    for _ in range(1000):
        z = np.concatenate([members[j] for j in rng.integers(0, len(members), len(members))]); m1 = z[np.isin(bk[z], g1)]; m2 = z[np.isin(bk[z], g2)]
        if len(m1) and len(m2): out.append(f(m1, m2))
    out.sort(); return val, out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1], int(k1.sum()), int(k2.sum())
KGS, CHR, SAM = ['1Kgs', '2Kgs'], ['1Chr', '2Chr'], ['1Sam', '2Sam']
b1 = contrast(KGS, CHR, 'geneva'); b2 = contrast(KGS, CHR, 'bishops'); b5 = contrast(SAM, KGS, 'geneva')
big = [b for b in BOOKS if (bk == b).sum() >= MINU]; Wb = [b for b in big if co(b) == 'W']; Cb = [b for b in big if b in ('1Chr', '2Chr', 'Ezra', 'Neh', 'Esth')]; Ob = [b for b in big if co(b) == 'O']
mW, mC, mO = np.mean([a[b] for b in Wb]), np.mean([a[b] for b in Cb]), np.mean([a[b] for b in Ob]); d3 = mW - mC
vals = [a[b] for b in Wb + Cb]; n = len(vals); nc = len(Cb); tot = sum(vals); ge = cnt = 0
for comb in itertools.combinations(range(n), nc):
    sc = sum(vals[i] for i in comb); dd = (tot - sc) / (n - nc) - sc / nc; cnt += 1; ge += dd >= d3 - 1e-12
print(f'\nKings against Chronicles, a (against Geneva): {b1[0]:+.4f} ({b1[1]:+.4f} to {b1[2]:+.4f}); {b1[3]} and {b1[4]} units')
print(f'Kings against Chronicles, against the Bishops\': {b2[0]:+.4f} ({b2[1]:+.4f} to {b2[2]:+.4f})')
print(f'Samuel against Kings (both Westminster), a: {b5[0]:+.4f} ({b5[1]:+.4f} to {b5[2]:+.4f}); {b5[3]} and {b5[4]} units')
print(f'books as units (those with {MINU} units or more): Westminster ({len(Wb)}: {" ".join(Wb)}) mean a {mW:+.4f}; Cambridge\'s histories ({len(Cb)}: {" ".join(Cb)}) {mC:+.4f}; Oxford ({len(Ob)}: {" ".join(Ob)}) {mO:+.4f}')
print(f'Westminster less Cambridge\'s histories {d3:+.4f}; of the {cnt} ways of calling {nc} of these {n} books Cambridge\'s, {ge} give a difference as large or larger ({ge / cnt:.4f})')
und = lambda t: '; undecided: the limit lies inside the range' if t[1] <= 0 <= t[2] else ''
def Vd(name, ok, text): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
print('\nthe lines, as worded')
Vd('B1', b1[0] > 0, f'Kings less Chronicles, a: {b1[0]:+.4f} ({b1[1]:+.4f} to {b1[2]:+.4f}){und(b1)}')
Vd('B2', b2[0] > 0, f'the same against the Bishops\': {b2[0]:+.4f} ({b2[1]:+.4f} to {b2[2]:+.4f}){und(b2)}')
Vd('B3', d3 > 0, f'mean a, Westminster\'s books less Cambridge\'s histories: {d3:+.4f}')
Vd('B4', ge / cnt < 0.05, f'{ge} of {cnt} relabellings as large: {ge / cnt:.4f}')
Vd('B5', abs(b5[0]) < b1[0], f'Samuel against Kings {b5[0]:+.4f} in size, Kings against Chronicles {b1[0]:+.4f}')
Vd('B6', mW > mO, f'mean a, Westminster {mW:+.4f}, Oxford {mO:+.4f}')
