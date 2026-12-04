# More looks made AFTER the sealed scoring, following the checker's sixth report (check-kjv-6.md): its main figures reckoned again with my own program.   usage: python -I after2_words.py > after2_words.out
import sys, os, csv, re, collections, xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wcore as w, common
from common import eng
BOOKS = w.BOOKS; ms = w.Markers(w.HERE + '/out/markers.tsv'); B, G, K = ms.states('bishops'), ms.states('geneva'), ms.states('kjv1769')
# ---- 1. the stair: by stretch of books, how often the King James has the Bishops' word where the two older Bibles have different words of a marker
n = np.zeros(len(BOOKS)); g = np.zeros(len(BOOKS)); permark = collections.Counter()
for j in range(len(ms)):
    t, c1, c2 = K[j], B[j], G[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
    if k.any(): bk = w.BOOK[ms.U[j][k]]; np.add.at(n, bk, 1); np.add.at(g, bk, t[k] == c1[k]); permark[j] += int(k.sum())
STAIR = (('Genesis to Deuteronomy', BOOKS[:5]), ('Joshua, Judges, Ruth', BOOKS[5:8]), ('1 and 2 Samuel', BOOKS[8:10]), ('1 and 2 Kings', BOOKS[10:12]), ('1 and 2 Chronicles', BOOKS[12:14]), ('Ezra, Nehemiah, Esther', BOOKS[14:17]), ('Job', ['Job']), ('Psalms', ['Ps']),
         ('Proverbs, Ecclesiastes, Song', BOOKS[19:22]), ('Isaiah', ['Isa']), ('Jeremiah, Lamentations', BOOKS[23:25]), ('Ezekiel to Malachi', BOOKS[25:]))
print(f'1. THE STAIR. Verses where the Bishops\' and Geneva have different words of a marker and the 1769 King James has one of them: {int(n.sum())} in all, of {len(permark)} markers (the three markers with most: ' + ', '.join(f'{ms.M[j]["x"]}/{ms.M[j]["y"]} {c}' for j, c in permark.most_common(3)) + ')')
print('   stretch of books: the share of those verses in which the King James has the Bishops\' word (verses)')
for nm, bs in STAIR:
    ix = [BOOKS.index(b) for b in bs]; print(f'   {nm:30s} {g[ix].sum() / n[ix].sum():.3f} ({int(g[ix].sum())} of {int(n[ix].sum())})')
# ---- 2. "And" through the same sides: the first page's units (a verse whose first Hebrew word begins with the conjunction, outside the pairs) where the Bishops' and Geneva differ about And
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
print(f'\n2. "AND" THROUGH THE SAME SIDES (the first page\'s {len(pos)} units; where the Bishops\' and Geneva differ about And at the head of the verse, how often the 1611 King James goes with the Bishops\'), wide sides')
rng = np.random.default_rng(w.SEED)
for bd in w.boundaries('wide'):
    if (bd['after'], bd['before']) not in (('Ruth', '1Sam'), ('2Sam', '1Kgs'), ('2Kgs', '1Chr'), ('2Chr', 'Ezra'), ('Job', 'Ps'), ('Song', 'Isa')): continue
    S, cp = w.shuffles(bd, rng); k = dis & (pos >= bd['lo']) & (pos < bd['hi']); row = np.array([cp[c] for c in w.CH[pos[k]]]); nn = np.zeros(S.shape[1]); gg = np.zeros(S.shape[1]); np.add.at(nn, row, 1); np.add.at(gg, row, goes[k])
    n1 = S @ nn; g1 = S @ gg; n2 = nn.sum() - n1; g2 = gg.sum() - g1; d = g1 / np.where(n1 > 0, n1, 1) - g2 / np.where(n2 > 0, n2, 1); p = (1 + int((np.abs(d[1:]) >= abs(d[0]) - 1e-12).sum())) / len(S)
    print(f'   {bd["after"]} | {bd["before"]:5s} ({bd["kind"]:10s}): {g1[0] / n1[0]:.3f} of {int(n1[0])} on the first side, {g2[0] / n2[0]:.3f} of {int(n2[0])} on the second; {d[0]:+.3f}, p {p:.3f}')
# ---- 3. the step with its heaviest marker left out, and "times chance", at some boundaries
print('\n3. THE STEP WITHOUT ITS HEAVIEST MARKER (the marker with the largest I at that boundary), wide')
def without(m, T, C1, C2, pairs, label):
    for bd in w.boundaries('wide'):
        if (bd['after'], bd['before']) not in pairs: continue
        r = w.pooled(bd, m, T, C1, C2, np.random.default_rng(w.SEED), detail=True)
        # the heaviest marker: the one whose own share of the summed I squared is largest; I is not returned, so reckon each marker alone
        best = None
        for j, D, z, m1, m2, s1, s2 in r['per']:
            I = m1 * m2 / max(m1 + m2, 1)
            if best is None or I > best[0]: best = (I, j)
        only = [i != best[1] for i in range(len(m))]; r2 = w.pooled(bd, m, T, C1, C2, np.random.default_rng(w.SEED), only=only)
        print(f'   {label}, {bd["after"]} | {bd["before"]}: step {r["step"]:+.3f}, {r["ratio"]:.2f} times chance, p {r["p"]:.3f}; without {m.M[best[1]]["x"]}/{m.M[best[1]]["y"]}: step {r2["step"]:+.3f}, {r2["ratio"]:.2f} times chance, p {r2["p"]:.3f}')
without(ms, K, B, G, (('2Kgs', '1Chr'), ('2Chr', 'Ezra'), ('Song', 'Isa')), 'the King James')
msb = w.Markers(w.HERE + '/out/markers-bishops.tsv'); without(msb, msb.states('bishops'), msb.states('geneva'), msb.states('coverdale'), (('2Kgs', '1Chr'), ('2Chr', 'Ezra'), ('Song', 'Isa')), 'the Bishops\' in its place')
msg = w.Markers(w.HERE + '/out/markers-geneva.tsv'); without(msg, msg.states('geneva'), msg.states('bishops'), msg.states('coverdale'), (('2Kgs', '1Chr'), ('Song', 'Isa')), 'Geneva in its place')
# ---- 4. fury and wrath
j = [i for i, m in enumerate(ms.M) if m['x'] == 'furi' and m['y'] == 'wrath'][0]; bk = w.BOOK[ms.U[j]]
print(f'\n4. FURY AND WRATH for the Hebrew unit {ms.M[j]["unit"]} ({ms.M[j]["hebrew"]}): by book, verses where the 1769 King James has fury and not wrath, wrath and not fury; in the fury verses, how many have fury in the Bishops\' and in Geneva')
for i, b in enumerate(BOOKS):
    k = bk == i; t = K[j][k]
    if (t < 2).sum(): print(f'   {b:5s} {common.COMPANY(b)}  fury {int((t == 0).sum()):3d}  wrath {int((t == 1).sum()):3d}   (of the fury verses: fury in the Bishops\' {int(((t == 0) & (B[j][k] == 0)).sum())}, in Geneva {int(((t == 0) & (G[j][k] == 0)).sum())})')
for nm, f in (('Westminster\'s books', lambda b: common.COMPANY(b) == 'W'), ('Cambridge\'s books', lambda b: common.COMPANY(b) == 'C'), ('Oxford\'s books', lambda b: common.COMPANY(b) == 'O')):
    k = np.array([f(BOOKS[i]) for i in bk]); t = K[j][k]; print(f'   {nm}: fury in {int((t == 0).sum())} of {int((t < 2).sum())} verses that have one of the two words')
