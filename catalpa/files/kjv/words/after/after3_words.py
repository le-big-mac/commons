# A look made AFTER the sealed scoring: by stretch of books, how often the King James goes with the Bishops' Bible where the Bishops' and Geneva differ, for the markers' words and for "And".
# usage: python -I after3_words.py > after3_words.out      (the counts behind the page's picture)
import sys, os, csv, collections, xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wcore as w, common
from common import eng
BOOKS = w.BOOKS; ms = w.Markers(w.HERE + '/out/markers.tsv'); B, G, K = ms.states('bishops'), ms.states('geneva'), ms.states('kjv1769')
n = np.zeros(len(BOOKS)); g = np.zeros(len(BOOKS))
for j in range(len(ms)):
    t, c1, c2 = K[j], B[j], G[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
    if k.any(): bk = w.BOOK[ms.U[j][k]]; np.add.at(n, bk, 1); np.add.at(g, bk, t[k] == c1[k])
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
na = np.zeros(len(BOOKS)); ga = np.zeros(len(BOOKS))
for k, m in first.items():
    if m.startswith('HC/') and seen[k] == 1 and k not in inpair and all(W1[v].get(k) for v in W1):
        ka, ba, gg = (W1[v][k][0] == 'and' for v in ('kjv', 'bishops', 'geneva'))
        if ba != gg: i = BOOKS.index(k[0]); na[i] += 1; ga[i] += ka == ba
STAIR = (('W', 'Genesis to Deuteronomy', BOOKS[:5]), ('W', 'Joshua, Judges, Ruth', BOOKS[5:8]), ('W', '1 and 2 Samuel', BOOKS[8:10]), ('W', '1 and 2 Kings', BOOKS[10:12]), ('C', '1 and 2 Chronicles', BOOKS[12:14]), ('C', 'Ezra, Nehemiah, Esther', BOOKS[14:17]),
         ('C', 'Job', ['Job']), ('C', 'Psalms', ['Ps']), ('C', 'Proverbs to Song', BOOKS[19:22]), ('O', 'Isaiah', ['Isa']), ('O', 'Jeremiah, Lamentations', BOOKS[23:25]), ('O', 'Ezekiel to Malachi', BOOKS[25:]))
print('BY STRETCH OF BOOKS: where the Bishops\' and Geneva differ, the verses in which the King James goes with the Bishops\', and all such verses: for the markers\' words (1769 text), then for And at the head of a verse (1611 text; the first page\'s units)')
for co, nm, bs in STAIR:
    ix = [BOOKS.index(b) for b in bs]; print(f'{co}\t{nm}\t{int(g[ix].sum())}\t{int(n[ix].sum())}\t{int(ga[ix].sum())}\t{int(na[ix].sum())}')
for co in 'WCO':
    ix = [i for i, b in enumerate(BOOKS) if common.COMPANY(b) == co]; print(f'company {co}: words {g[ix].sum() / n[ix].sum():.3f} ({int(n[ix].sum())}); And {ga[ix].sum() / na[ix].sum():.3f} ({int(na[ix].sum())})')
