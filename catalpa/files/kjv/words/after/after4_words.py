# Looks made AFTER the sealed scoring, following the checker's seventh report (check-kjv-7.md, its read of the draft page): its new figures reckoned again with my own program.
# Made knowing every result.   usage: python -I after4_words.py > after4_words.out
import sys, os, csv, collections, xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wcore as w, common
from common import eng
BOOKS = w.BOOKS; ms = w.Markers(w.HERE + '/out/markers.tsv'); B, G, K = ms.states('bishops'), ms.states('geneva'), ms.states('kjv1769')
REV = {}
for name, bs in (('Parker', 'Gen Exod'), ('Pierson', 'Lev Num Job Prov'), ('Alley', 'Deut'), ('Davies', 'Josh Judg Ruth 1Sam 2Sam'), ('Sandys', '1Kgs 2Kgs 1Chr 2Chr'), ('unnamed', 'Ezra Neh Esth'), ('T. B.', 'Ps'), ('Perne', 'Eccl Song'),
                 ('Horne', 'Isa Jer Lam'), ('Bentham', 'Ezek Dan'), ('Grindal', 'Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal')):
    for b in bs.split(): REV[b] = name
STAIR = (('Genesis to Deuteronomy', BOOKS[:5]), ('Joshua, Judges, Ruth', BOOKS[5:8]), ('1 and 2 Samuel', BOOKS[8:10]), ('1 and 2 Kings', BOOKS[10:12]), ('1 and 2 Chronicles', BOOKS[12:14]), ('Ezra, Nehemiah, Esther', BOOKS[14:17]),
         ('Job', ['Job']), ('Psalms', ['Ps']), ('Proverbs to Song', BOOKS[19:22]), ('Isaiah', ['Isa']), ('Jeremiah, Lamentations', BOOKS[23:25]), ('Ezekiel to Malachi', BOOKS[25:]))
# ---- 1. "And" at EVERY boundary of the wide scale (after2 did six of them)
DATA = os.path.expanduser('~/kjv/data/oshb'); NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
vm = {}; partial = set()
for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
    if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
    else: partial.add(v.get('wlc'))
first = {}; seen = collections.Counter()
for b in BOOKS:
    for v in ET.parse(f'{DATA}/{b}.xml').getroot().iter(NS + 'verse'):
        r = v.get('osisID')
        if r in partial: continue
        kb, kc, kv = vm.get(r, r).split('.'); k = (kb, int(kc), int(kv)); seen[k] += 1; wsm = [x.get('morph') or '' for x in v if x.tag == NS + 'w']
        if wsm: first[k] = wsm[0]
P = list(csv.DictReader(open(os.path.expanduser('~/kjv/out/pairs.tsv')), delimiter='\t')); inpair = set()
for p in P: inpair.add((p['book1'], int(p['ch1']), int(p['v1']))); inpair.add((p['book2'], int(p['ch2']), int(p['v2'])))
W1 = {'kjv': eng.load_usfm(common.PATH['kjv1611']), 'geneva': eng.load_bss(common.PATH['geneva']), 'bishops': eng.load_bss(common.PATH['bishops'])}
IDX = {k: i for i, k in enumerate(w.VS)}; pos = []; ka = []; ba = []; ga = []
for k, m in first.items():
    if m.startswith('HC/') and seen[k] == 1 and k not in inpair and k in IDX and all(W1[v].get(k) for v in W1): pos.append(IDX[k]); ka.append(W1['kjv'][k][0] == 'and'); ba.append(W1['bishops'][k][0] == 'and'); ga.append(W1['geneva'][k][0] == 'and')
pos = np.array(pos); ka, ba, ga = np.array(ka), np.array(ba), np.array(ga); dis = ba != ga; goes = ka == ba
print('1. "AND" AT EVERY BOUNDARY OF THE WIDE SCALE (the test\'s sides; where the Bishops\' and Geneva differ about And at the head of a verse, how often the 1611 King James goes with the Bishops\'); p by 999 shuffles of whole chapters; the Bishops\' reviser by Moulton\'s list')
rng = np.random.default_rng(w.SEED); rows = []
for bd in w.boundaries('wide'):
    S, cp = w.shuffles(bd, rng); k = dis & (pos >= bd['lo']) & (pos < bd['hi']); row = np.array([cp[c] for c in w.CH[pos[k]]]); nn = np.zeros(S.shape[1]); gg = np.zeros(S.shape[1]); np.add.at(nn, row, 1); np.add.at(gg, row, goes[k])
    n1 = S @ nn; g1 = S @ gg; n2 = nn.sum() - n1; g2 = gg.sum() - g1; d = g1 / np.where(n1 > 0, n1, 1) - g2 / np.where(n2 > 0, n2, 1); p = (1 + int((np.abs(d[1:]) >= abs(d[0]) - 1e-12).sum())) / len(S)
    ra, rb = REV[bd['after']], REV[bd['before']]; rev = 'the same reviser (' + ra + ')' if ra == rb else 'reviser changes: ' + ra + ' to ' + rb
    rows.append((bd, int(g1[0]), int(n1[0]), int(g2[0]), int(n2[0]), float(d[0]), p, ra != rb))
    print(f'   {bd["after"] + " | " + bd["before"]:13s} {bd["kind"]:10s} {int(g1[0]):4d} of {int(n1[0]):4d} = {g1[0] / n1[0]:.3f}   {int(g2[0]):4d} of {int(n2[0]):4d} = {g2[0] / n2[0]:.3f}   {d[0]:+.3f}  p {p:.3f}   {rev}')
ins = [r for r in rows if r[0]['kind'].startswith('inside')]; ch = [r for r in ins if r[7]]; big = max(ch, key=lambda r: abs(r[5]))
print(f'   inside companies: the reviser changes at {len(ch)} of the {len(ins)} boundaries; "And" changes at p of 0.05 or less at {sum(r[6] <= 0.05 for r in ch)} of those {len(ch)} and at {sum(r[6] <= 0.05 for r in ins if not r[7])} of the other {len(ins) - len(ch)}')
print(f'   the largest change at a boundary inside a company where the reviser changes: {big[0]["after"]} | {big[0]["before"]}, {big[1] / big[2]:.3f} to {big[3] / big[4]:.3f} ({big[5]:+.3f}); at the Westminster line {[r[5] for r in rows if r[0]["kind"] == "line WC"][0]:+.3f}')
# ---- 2. the stair without children/sons
jc = [i for i, m in enumerate(ms.M) if m['x'] == 'children' and m['y'] == 'sons'][0]
def counts(skip=None, only=None):
    """per chapter: verses where the Bishops' and Geneva have different words of a marker and the King James has one of them; how many have the Bishops' word"""
    n = np.zeros(int(w.CH.max()) + 1); g = np.zeros(int(w.CH.max()) + 1)
    for j in range(len(ms)):
        if j == skip or (only is not None and j != only): continue
        t, c1, c2 = K[j], B[j], G[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
        if k.any(): c = w.CH[ms.U[j][k]]; np.add.at(n, c, 1); np.add.at(g, c, t[k] == c1[k])
    return n, g
CHBOOK = np.zeros(int(w.CH.max()) + 1, int); CHBOOK[w.CH] = w.BOOK
nA, gA = counts(); nW, gW = counts(skip=jc); nC, gC = counts(only=jc)
print(f'\n2. THE STAIR WITHOUT children/sons ({ms.M[jc]["unit"]}).  Verses in all {int(nA.sum())}; of children/sons {int(nC.sum())}.')
print('   stretch: with the Bishops\' of all such verses (the range of the share in 100 when the stretch\'s chapters are drawn again, 999 times, seed as sealed); without children/sons; children/sons alone')
rb = np.random.default_rng(w.SEED); tab = {}
for nm, bs in STAIR:
    cs = np.flatnonzero(np.isin(CHBOOK, [BOOKS.index(b) for b in bs])); a, b_ = gA[cs].sum(), nA[cs].sum()
    draws = rb.integers(0, len(cs), (999, len(cs))); sh = gA[cs][draws].sum(1) / np.maximum(nA[cs][draws].sum(1), 1); lo, hi = np.percentile(sh, [2.5, 97.5])
    tab[nm] = (int(a), int(b_), int(gW[cs].sum()), int(nW[cs].sum()), int(gC[cs].sum()), int(nC[cs].sum()), lo, hi)
    print(f'   {nm:24s}\t{int(a)}\t{int(b_)}\t({100 * lo:.0f} to {100 * hi:.0f})\t{int(gW[cs].sum())}\t{int(nW[cs].sum())}\t{int(gC[cs].sum())}\t{int(nC[cs].sum())}')
def tot(names, i): return sum(tab[n][i] for n in names), sum(tab[n][i + 1] for n in names)
names = [nm for nm, _ in STAIR]
for label, sel in (('the law and the histories (Genesis to Esther)', names[:6]), ('the poetry (Job to Song)', names[6:9]), ('Isaiah', names[9:10]), ('Jeremiah to Malachi', names[10:]), ('Cambridge\'s histories (Chronicles to Esther)', names[4:6]), ('Westminster\'s books', names[:4])):
    (a, b_), (c, d) = tot(sel, 0), tot(sel, 2); print(f'   {label}: all markers {a} of {b_} = {a / b_:.3f}; without children/sons {c} of {d} = {c / d:.3f}')
ee = [BOOKS.index(b) for b in BOOKS[14:17]]; t, c1, c2 = K[jc], B[jc], G[jc]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2) & np.isin(w.BOOK[ms.U[jc]], ee); per = collections.Counter((w.VS[i][0], w.VS[i][1]) for i in ms.U[jc][k])
print('   children/sons from Ezra to Esther, by chapter: ' + ', '.join(f'{b} {c}: {v}' for (b, c), v in sorted(per.items(), key=lambda q: -q[1])[:6]) + f'; in Ezra 2 and Nehemiah 7 together {per[("Ezra", 2)] + per[("Neh", 7)]} of {sum(per.values())}')
# ---- 3. fury: what the two older Bibles have where the King James has fury
jf = [i for i, m in enumerate(ms.M) if m['x'] == 'furi' and m['y'] == 'wrath'][0]; EB, EG = common.english2('bishops'), common.english2('geneva'); KEYS = [(common.key2(eng.key(x)), x) for x in ('wrath', 'fury', 'indignation', 'displeasure', 'anger')]
print(f'\n3. FURY ({ms.M[jf]["unit"]}): in the verses where the 1769 King James has fury and not wrath, the first of these words that the older Bible has in the verse (wrath, fury, indignation, displeasure, anger), else "other"')
for label, f in (('Oxford\'s books', 'O'), ('Westminster\'s books', 'W'), ('Cambridge\'s books', 'C')):
    ix = [i for i, t in zip(ms.U[jf], K[jf]) if t == 0 and common.COMPANY(w.VS[i][0]) == f]; al = [t for i, t in zip(ms.U[jf], K[jf]) if t < 2 and common.COMPANY(w.VS[i][0]) == f]
    def what(E):
        c = collections.Counter()
        for i in ix: ws = E.get(w.VS[i], set()); c[next((x for kx, x in KEYS if kx in ws), 'other')] += 1
        return dict(c.most_common())
    print(f'   {label}: fury in {len(ix)} of the {len(al)} verses with one of the two words; the Bishops\' there: {what(EB)}; Geneva: {what(EG)}' + ('   (' + ', '.join(f'{w.VS[i][0]} {w.VS[i][1]}:{w.VS[i][2]}' for i in ix) + ')' if len(ix) <= 3 and ix else ''))
# ---- 4. the Oxford line with the Psalms left out of Cambridge's side
print('\n4. THE LINE OF CAMBRIDGE AND OXFORD WITH THE PSALMS LEFT OUT of Cambridge\'s side (Proverbs, Ecclesiastes, Song against the first 2,600 verses of Oxford\'s books)')
for bd in w.boundaries('wide'):
    if (bd['after'], bd['before']) != ('Song', 'Isa'): continue
    for label, lo in (('as sealed', bd['lo']), ('the Psalms left out', w.START[BOOKS.index('Prov')])):
        b2 = dict(bd, lo=lo); r = w.pooled(b2, ms, K, B, G, np.random.default_rng(w.SEED)); g = w.going(b2, ms, K, B, G, np.random.default_rng(w.SEED))
        print(f'   {label:20s} verses {b2["cut"] - b2["lo"]} and {b2["hi"] - b2["cut"]}; markers {r["used"]}; {r["ratio"]:.2f} times chance, p {r["p"]:.3f}; keeps the Bishops\' {g["s1"]:.3f} ({g["n1"]}) and {g["s2"]:.3f} ({g["n2"]}), p {g["p"]:.3f}')
# ---- 5. the Bishops' Bible in the King James's place, between neighbouring books
msb = w.Markers(w.HERE + '/out/markers-bishops.tsv'); T, C1, C2 = msb.states('bishops'), msb.states('geneva'), msb.states('coverdale'); nb = np.zeros(len(BOOKS)); gb = np.zeros(len(BOOKS))
for j in range(len(msb)):
    t, c1, c2 = T[j], C1[j], C2[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
    if k.any(): bk = w.BOOK[msb.U[j][k]]; np.add.at(nb, bk, 1); np.add.at(gb, bk, t[k] == c1[k])
print('\n5. THE BISHOPS\' BIBLE IN THE KING JAMES\'S PLACE: between neighbouring books (the next book with enough verses), the change in its share of Geneva\'s word where Geneva and Coverdale differ')
for least in (20, 15):
    bs = [i for i in range(len(BOOKS)) if nb[i] >= least]; chg = []; same = []
    for a, b_ in zip(bs, bs[1:]):
        d = abs(gb[a] / nb[a] - gb[b_] / nb[b_]); (chg if REV[BOOKS[a]] != REV[BOOKS[b_]] else same).append((d, BOOKS[a] + '|' + BOOKS[b_]))
    print(f'   books with {least} such verses or more ({len(bs)}): where the reviser changes, the middle change {np.median([d for d, _ in chg]):.3f} ({len(chg)} places); where he does not {np.median([d for d, _ in same]):.3f} ({len(same)} places)')
    print('      changes: ' + ', '.join(f'{nm} {d:.2f}' for d, nm in chg)); print('      the same: ' + ', '.join(f'{nm} {d:.2f}' for d, nm in same))
# ---- 6. kind of book against company, as far as the books allow (the blind reader's first finding: "goes by the kind of book" was not tested)
print('\n6. KIND OF BOOK AGAINST COMPANY: the share with the Bishops\' word in two sets of books; the difference; p (two-sided) by 999 shuffles of whole chapters between the two sets; the range of the difference in 100 with each set\'s chapters drawn again')
def sets(label, b1, b2, n, g, seed=w.SEED):
    c1 = np.flatnonzero(np.isin(CHBOOK, [BOOKS.index(b) for b in b1])); c2 = np.flatnonzero(np.isin(CHBOOK, [BOOKS.index(b) for b in b2])); cs = np.r_[c1, c2]; r = np.random.default_rng(seed)
    d0 = g[c1].sum() / n[c1].sum() - g[c2].sum() / n[c2].sum(); big = 0
    for _ in range(999):
        pm = r.permutation(len(cs)); a, b_ = cs[pm[:len(c1)]], cs[pm[len(c1):]]; d = g[a].sum() / max(n[a].sum(), 1) - g[b_].sum() / max(n[b_].sum(), 1); big += abs(d) >= abs(d0) - 1e-12
    bt = []
    for _ in range(999):
        a, b_ = c1[r.integers(0, len(c1), len(c1))], c2[r.integers(0, len(c2), len(c2))]
        if n[a].sum() and n[b_].sum(): bt.append(g[a].sum() / n[a].sum() - g[b_].sum() / n[b_].sum())
    lo, hi = np.percentile(bt, [2.5, 97.5])
    print(f'   {label:62s} {int(g[c1].sum()):3d} of {int(n[c1].sum()):3d} = {g[c1].sum() / n[c1].sum():.3f}   {int(g[c2].sum()):3d} of {int(n[c2].sum()):3d} = {g[c2].sum() / n[c2].sum():.3f}   {d0:+.3f}  p {(1 + big) / 1000:.3f}   ({100 * lo:+.0f} to {100 * hi:+.0f})')
for tag, n, g in (('all markers', nA, gA), ('without children/sons', nW, gW)):
    print(f'  {tag}:')
    sets('same company, other kind: Cambridge\'s histories | its poetry', BOOKS[12:17], BOOKS[17:22], n, g)
    sets('same kind, other company: Westminster\'s histories | Cambridge\'s', BOOKS[5:12], BOOKS[12:17], n, g)
    sets('same kind, other company: Kings | Chronicles', BOOKS[10:12], BOOKS[12:14], n, g)
    sets('same company and kind: Joshua to Ruth | Samuel and Kings', BOOKS[5:8], BOOKS[8:12], n, g)
    sets('same company: the law | Westminster\'s histories', BOOKS[:5], BOOKS[5:12], n, g)
    sets('other company and kind: Cambridge\'s poetry | Oxford\'s books', BOOKS[17:22], BOOKS[22:], n, g)
    sets('same company and kind: Isaiah | Jeremiah to Malachi', ['Isa'], BOOKS[23:], n, g)
# ---- 7. the sealed sides at the Westminster line: a range for the difference
print('\n7. THE WESTMINSTER LINE, THE SEALED SIDES (wide): the range of the difference in the share with the Bishops\' word when each side\'s chapters are drawn again (999 times)')
for bd in w.boundaries('wide'):
    if (bd['after'], bd['before']) != ('2Kgs', '1Chr'): continue
    c1 = np.unique(w.CH[bd['lo']:bd['cut']]); c2 = np.unique(w.CH[bd['cut']:bd['hi']]); r = np.random.default_rng(w.SEED)
    for tag, n, g in (('all markers', nA, gA), ('without children/sons', nW, gW)):
        bt = []
        for _ in range(999):
            a, b_ = c1[r.integers(0, len(c1), len(c1))], c2[r.integers(0, len(c2), len(c2))]; bt.append(g[a].sum() / n[a].sum() - g[b_].sum() / n[b_].sum())
        lo, hi = np.percentile(bt, [2.5, 97.5]); print(f'   {tag:22s} {int(g[c1].sum())} of {int(n[c1].sum())} = {g[c1].sum() / n[c1].sum():.3f}   {int(g[c2].sum())} of {int(n[c2].sum())} = {g[c2].sum() / n[c2].sum():.3f}   {g[c1].sum() / n[c1].sum() - g[c2].sum() / n[c2].sum():+.3f}   ({100 * lo:+.0f} to {100 * hi:+.0f})')
# ---- 8. the picture's rows: counts, ranges with a row's chapters drawn again, and the one marker with most verses in the row
print('\n8. THE PICTURE\'S ROWS (tab-separated): company; stretch; the words: with the Bishops\', all, range low, high (in 100), the marker with most verses in the row and its verses, without children/sons: with the Bishops\', all; And: with the Bishops\', all, range low, high')
permarker = np.zeros((len(ms), len(BOOKS)))
for j in range(len(ms)):
    t, c1, c2 = K[j], B[j], G[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
    if k.any(): np.add.at(permarker[j], w.BOOK[ms.U[j][k]], 1)
nAnd = np.zeros(int(w.CH.max()) + 1); gAnd = np.zeros(int(w.CH.max()) + 1); np.add.at(nAnd, w.CH[pos[dis]], 1); np.add.at(gAnd, w.CH[pos[dis]], goes[dis])
r8 = np.random.default_rng(w.SEED)
def rng_of(n, g, cs):
    d = r8.integers(0, len(cs), (999, len(cs))); return np.percentile(g[cs][d].sum(1) / np.maximum(n[cs][d].sum(1), 1), [2.5, 97.5])
for nm, bs in STAIR:
    ix = [BOOKS.index(b) for b in bs]; cs = np.flatnonzero(np.isin(CHBOOK, ix)); lo, hi = rng_of(nA, gA, cs); alo, ahi = rng_of(nAnd, gAnd, cs); pm = permarker[:, ix].sum(1); jb = int(pm.argmax())
    print('\t'.join(str(x) for x in ('WCO'[0 if ix[0] < 12 else 1 if ix[0] < 22 else 2], nm, int(gA[cs].sum()), int(nA[cs].sum()), f'{100 * lo:.1f}', f'{100 * hi:.1f}', ms.M[jb]['x'] + '/' + ms.M[jb]['y'], int(pm[jb]), int(gW[cs].sum()), int(nW[cs].sum()),
                                     int(gAnd[cs].sum()), int(nAnd[cs].sum()), f'{100 * alo:.1f}', f'{100 * ahi:.1f}')))
