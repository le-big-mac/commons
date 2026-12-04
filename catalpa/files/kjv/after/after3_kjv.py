# A third look made AFTER the sealed scoring (not sealed): 10 how the verses of a pair BEGIN.   usage: python -I after3_kjv.py > after3_kjv.out
# Only pairs whose two Hebrew verses begin with the very same word (lemma and form), that word beginning with the conjunction "and".
import sys, os, csv, re, collections, xml.etree.ElementTree as ET
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; DATA = HOME + '/kjv/data/oshb'; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
vm = {}; partial = set()
for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
    if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
    else: partial.add(v.get('wlc'))
first = {}
for b in BOOKS:
    for v in ET.parse(f'{DATA}/{b}.xml').getroot().iter(NS + 'verse'):
        r = v.get('osisID')
        if r in partial: continue
        kb, kc, kv = vm.get(r, r).split('.'); ws = [(re.sub(r'\s+', '', w.get('lemma') or ''), w.get('morph') or '') for w in v if w.tag == NS + 'w']
        if ws: first[(kb, int(kc), int(kv))] = ws[0]          # a later verse of the same reference overwrites an earlier (the title of a psalm comes first)
P = list(csv.DictReader(open(HOME + '/kjv/out/pairs.tsv'), delimiter='\t'))
W = {'kjv1611': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': eng.load_bss(HOME + '/kjv/data/bss/kjv.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv')}
ref = lambda p, k: (p['book' + k], int(p['ch' + k]), int(p['v' + k])); KC = ('1Kgs-2Chr', '2Kgs-2Chr', '1Kgs-1Chr')
SETS = (('Kings with Chronicles (Westminster; Cambridge)', lambda p: p['book1'] + '-' + p['book2'] in KC), ('Samuel with Chronicles (Westminster; Cambridge)', lambda p: p['book1'] in ('1Sam', '2Sam') and p['book2'] in ('1Chr', '2Chr')),
        ('Genesis and Joshua with Chronicles (Westminster; Cambridge)', lambda p: p['book1'] in ('Gen', 'Josh') and p['book2'] == '1Chr'), ('Kings with Isaiah and Jeremiah (Westminster; Oxford)', lambda p: p['book1'] == '2Kgs' and p['book2'] in ('Isa', 'Jer')),
        ('Ezra with Nehemiah (Cambridge both)', lambda p: p['book1'] == 'Ezra' and p['book2'] == 'Neh'), ('Exodus with Exodus (Westminster both)', lambda p: p['book1'] == 'Exod' and p['book2'] == 'Exod'),
        ('Kings with Kings (Westminster both)', lambda p: p['book1'] in ('1Kgs', '2Kgs') and p['book2'] == '2Kgs'), ('all pairs of one company', lambda p: p['kjv1'] == p['kjv2']), ('all pairs of two companies', lambda p: p['kjv1'] != p['kjv2']))
print('10. HOW THE VERSES OF A PAIR BEGIN, where the two Hebrew verses begin with the very same word and that word begins with "and"')
print('    for each version: verses that begin with And on the first side, on the second side; pairs where only the first side has And, only the second; what the other side then has')
for label, f in SETS:
    S = [p for p in P if f(p) and first.get(ref(p, '1')) == first.get(ref(p, '2')) and first.get(ref(p, '1'), ('', ''))[1].startswith('HC/')]
    if len(S) < 8: continue
    print(f'   {label}: {len(S)} pairs')
    for v in W:
        a = [(W[v].get(ref(p, '1')) or ['?'])[0] for p in S]; b = [(W[v].get(ref(p, '2')) or ['?'])[0] for p in S]
        o1 = sum(1 for x, y in zip(a, b) if x == 'and' and y != 'and'); o2 = sum(1 for x, y in zip(a, b) if x != 'and' and y == 'and')
        oth2 = collections.Counter(y for x, y in zip(a, b) if x == 'and' and y != 'and'); oth1 = collections.Counter(x for x, y in zip(a, b) if x != 'and' and y == 'and')
        print(f'      {v:8s} And: first side {sum(x == "and" for x in a):3d}, second side {sum(y == "and" for y in b):3d};  only the first {o1:2d} (second has: ' + ', '.join(f'{w} {n}' for w, n in oth2.most_common(6)) + f');  only the second {o2:2d} (first has: ' + ', '.join(f'{w} {n}' for w, n in oth1.most_common(6)) + ')')
