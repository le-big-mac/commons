# More looks made AFTER the sealed scoring of the follow-up, following the checker's third report (check-kjv-3.md): its main figures reckoned again with my own program.
# usage: python -I after_begin2.py > after_begin2.out   (needs numpy)
import sys, os, csv, re, itertools, collections, xml.etree.ElementTree as ET
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; DATA = HOME + '/kjv/data/oshb'; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'; SEED = 20261204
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
W = {'kjv': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv')}
U = [k for k, m in first.items() if m.startswith('HC/') and seen[k] == 1 and k not in inpair and all(W[v].get(k) for v in W)]
K = np.array([W['kjv'][k][0] == 'and' for k in U], float); G = np.array([W['geneva'][k][0] == 'and' for k in U], float); B = np.array([W['bishops'][k][0] == 'and' for k in U], float)
bk = np.array([k[0] for k in U]); chn = np.array([k[1] for k in U]); ch = np.array([f'{k[0]} {k[1]}' for k in U]); nar = np.array([re.match(r'HC/V.w', first[k]) is not None for k in U])
lists = (bk == '1Chr') & (((chn >= 1) & (chn <= 9)) | ((chn >= 23) & (chn <= 27))); cell = (2 * B + G).astype(int)          # 3 both have And, 2 the Bishops' only, 1 Geneva only, 0 neither
Wb = BOOKS[:12]; Cb = ['1Chr', '2Chr', 'Ezra', 'Neh', 'Esth']; Ob = ['Isa', 'Jer', 'Ezek', 'Dan', 'Hos', 'Amos', 'Zech']; KGS = ['1Kgs', '2Kgs']; CHR = ['1Chr', '2Chr']
print(f'units: {len(U)}; of them beginning with a verb in the narrative form: {int(nar.sum())}; in the lists of 1 Chronicles (chapters 1 to 9 and 23 to 27): {int(lists.sum())}')
def relabel(vals_w, vals_c):
    vals = list(vals_w) + list(vals_c); n = len(vals); nc = len(vals_c); tot = sum(vals); d0 = np.mean(vals_w) - np.mean(vals_c); ge = cnt = 0
    for comb in itertools.combinations(range(n), nc):
        sc = sum(vals[i] for i in comb); cnt += 1; ge += (tot - sc) / (n - nc) - sc / nc >= d0 - 1e-12
    return d0, ge, cnt
def bookmeans(X, Y, mask=None):
    m = np.ones(len(U), bool) if mask is None else mask; f = lambda bs: [X[(bk == b) & m].mean() - Y[(bk == b) & m].mean() for b in bs]; return f(Wb), f(Cb), f(Ob)
print('\n1. BOOKS AS UNITS, each Bible in the place of another: mean over Westminster\'s twelve, Cambridge\'s five, Oxford\'s seven; Westminster less Cambridge; relabellings as large, of 6,188')
for nm, X, Y in (('the King James less Geneva (the sheet\'s a)', K, G), ('the Bishops\' less Geneva (no King James in it)', B, G), ('the King James less the Bishops\'', K, B)):
    w, c, o = bookmeans(X, Y); d0, ge, cnt = relabel(w, c); print(f'   {nm:48s} {np.mean(w):+.3f}  {np.mean(c):+.3f}  {np.mean(o):+.3f}   {d0:+.3f}   {ge} of {cnt}')
print('   the same, only verses that begin with the narrative verb form')
for nm, X, Y in (('the King James less Geneva', K, G), ('the Bishops\' less Geneva', B, G), ('the King James less the Bishops\'', K, B)):
    w, c, o = bookmeans(X, Y, nar); d0, ge, cnt = relabel(w, c); print(f'   {nm:48s} {np.mean(w):+.3f} ({min(w):+.3f} to {max(w):+.3f})  {np.mean(c):+.3f} ({min(c):+.3f} to {max(c):+.3f})  {np.mean(o):+.3f}   {d0:+.3f}   {ge} of {cnt}')
def contrast(X, Y, g1, g2, mask=None, nb=1000):
    m = np.ones(len(U), bool) if mask is None else mask; k1 = np.isin(bk, g1) & m; k2 = np.isin(bk, g2) & m
    f = lambda m1, m2: (X[m1].mean() - (Y[m1].mean() if Y is not None else 0)) - (X[m2].mean() - (Y[m2].mean() if Y is not None else 0)); val = f(k1, k2)
    ix = np.where(k1 | k2)[0]; cl = ch[ix]; members = [ix[cl == c] for c in np.unique(cl)]; rng = np.random.default_rng(SEED); out = []
    for _ in range(nb):
        z = np.concatenate([members[j] for j in rng.integers(0, len(members), len(members))]); m1 = z[np.isin(bk[z], g1)]; m2 = z[np.isin(bk[z], g2)]
        if len(m1) and len(m2): out.append(f(m1, m2))
    out.sort(); return f'{val:+.3f} ({out[int(0.025 * len(out))]:+.3f} to {out[int(0.975 * len(out)) - 1]:+.3f})'
print('\n2. KINGS LESS CHRONICLES (ranges: whole chapters drawn again)')
for nm, mask in (('all units', None), ('without the lists of 1 Chronicles', ~lists), ('the narrative verb form alone', nar), ('the other units', ~nar)):
    print(f'   {nm:36s} the King James less Geneva {contrast(K, G, KGS, CHR, mask)}; the King James less the Bishops\' {contrast(K, B, KGS, CHR, mask)}; the Bishops\' less Geneva {contrast(B, G, KGS, CHR, mask)}')
print('\n3. THE NARRATIVE VERB FORM, book by book: units; the share beginning with And in the King James, Geneva, the Bishops\'')
for b in Wb + Cb + Ob:
    k = (bk == b) & nar
    if k.sum() >= 20: print(f'   {b:5s} {int(k.sum()):5d}   {K[k].mean():.3f}  {G[k].mean():.3f}  {B[k].mean():.3f}   King James less the Bishops\' {K[k].mean() - B[k].mean():+.3f}; less Geneva {K[k].mean() - G[k].mean():+.3f}')
print('\n4. VERSE BY VERSE AT EQUAL EARLIER BIBLES: the share of units where the 1611 text begins with And, by what the Bishops\' and Geneva have')
NAMES = {3: 'both have And', 2: 'the Bishops\' only', 1: 'Geneva only', 0: 'neither'}
for nm, g in (('Kings', KGS), ('Chronicles', CHR), ('Westminster\'s twelve', Wb), ('Cambridge\'s five histories', Cb), ('Oxford\'s seven', Ob)):
    k = np.isin(bk, g); print(f'   {nm:26s} ' + '; '.join(f'{NAMES[c]} {K[k & (cell == c)].mean():.3f} ({int((k & (cell == c)).sum())})' for c in (3, 2, 1, 0)))
def std(z, wts): return sum(wts[c] * K[z[cell[z] == c]].mean() for c in range(4) if (cell[z] == c).any()) / sum(wts[c] for c in range(4) if (cell[z] == c).any())
def contrast4(g1, g2, mask=None, nb=1000):
    m = np.ones(len(U), bool) if mask is None else mask; ix = np.where((np.isin(bk, g1) | np.isin(bk, g2)) & m)[0]; wts = np.bincount(cell[ix], minlength=4) / len(ix)
    f = lambda z: std(z[np.isin(bk[z], g1)], wts) - std(z[np.isin(bk[z], g2)], wts); val = f(ix); cl = ch[ix]; members = [ix[cl == c] for c in np.unique(cl)]; rng = np.random.default_rng(SEED); out = []
    for _ in range(nb):
        z = np.concatenate([members[j] for j in rng.integers(0, len(members), len(members))])
        if np.isin(bk[z], g1).any() and np.isin(bk[z], g2).any(): out.append(f(z))
    out.sort(); return f'{val:+.3f} ({out[int(0.025 * len(out))]:+.3f} to {out[int(0.975 * len(out)) - 1]:+.3f})'
print('   weighed over the four cells (each side given the two sides\' pooled shares of the cells); ranges: whole chapters drawn again')
for nm, g1, g2 in (('Kings less Chronicles (across the line)', KGS, CHR), ('Kings less 2 Chronicles (across)', KGS, ['2Chr']), ('Westminster\'s twelve less Cambridge\'s five (across)', Wb, Cb), ('Westminster\'s twelve less Oxford\'s seven (across)', Wb, Ob),
                   ('Genesis to Leviticus less Numbers to 2 Kings (inside Westminster)', BOOKS[:3], BOOKS[3:12]), ('Samuel less Kings (inside Westminster)', ['1Sam', '2Sam'], KGS), ('Joshua, Judges less Samuel, Kings (inside Westminster)', ['Josh', 'Judg'], ['1Sam', '2Sam', '1Kgs', '2Kgs']),
                   ('Chronicles less Ezra, Nehemiah, Esther (inside Cambridge)', CHR, ['Ezra', 'Neh', 'Esth']), ('Cambridge\'s five less Oxford\'s seven', Cb, Ob)):
    print(f'      {nm:66s} {contrast4(g1, g2)}')
allw = np.bincount(cell, minlength=4) / len(U)
print('   book by book, weighed by the cells\' shares over all units: ' + '; '.join(f'{b} {std(np.where(bk == b)[0], allw):.3f}' for b in Wb + Cb + Ob))
print('\n5. WHERE THE 1611 TEXT AND THE BISHOPS\' DIFFER AT THE HEAD OF A VERSE: And in the 1611 text where the Bishops\' has another word; another word where the Bishops\' has And')
for nm, g in (('Genesis to Leviticus', BOOKS[:3]), ('Numbers to 2 Kings', BOOKS[3:12]), ('Cambridge\'s five histories', Cb), ('Oxford\'s seven', Ob)):
    k = np.isin(bk, g); print(f'   {nm:28s} {int(k.sum()):5d} units; added {int((k & (K == 1) & (B == 0)).sum())}, dropped {int((k & (K == 0) & (B == 1)).sum())}; against Geneva: added {int((k & (K == 1) & (G == 0)).sum())}, dropped {int((k & (K == 0) & (G == 1)).sum())}')
print('\n6. THE SIXTEEN CUTS OF THE SEVENTEEN BOOKS IN ORDER: the mean of a over the books before the cut less the mean after')
order = Wb + Cb; av = [K[bk == b].mean() - G[bk == b].mean() for b in order]; cuts = [(np.mean(av[:i]) - np.mean(av[i:]), order[i - 1]) for i in range(1, 17)]
print('   ' + '; '.join(f'after {b} {d:+.3f}' for d, b in cuts)); rank = sorted(cuts, reverse=True); print(f'   the cut after 2 Kings is number {[b for d, b in rank].index("2Kgs") + 1} of 16 by size')
print('\n7. THE LISTS OF 1 CHRONICLES: units; And in the King James, Geneva, the Bishops\'')
for nm, k in (('1 Chronicles 1 to 9', (bk == '1Chr') & (chn <= 9)), ('1 Chronicles 10 to 22', (bk == '1Chr') & (chn >= 10) & (chn <= 22)), ('1 Chronicles 23 to 27', (bk == '1Chr') & (chn >= 23) & (chn <= 27)), ('2 Chronicles', bk == '2Chr'), ('2 Kings', bk == '2Kgs')):
    print(f'   {nm:24s} {int(k.sum()):4d}   {K[k].mean():.3f}  {G[k].mean():.3f}  {B[k].mean():.3f}')
aram = sum(1 for k, m in first.items() if m.startswith('AC/')); print(f'\n8. verses that begin with the Aramaic conjunction (parsing AC/), which are not units: {aram}')
