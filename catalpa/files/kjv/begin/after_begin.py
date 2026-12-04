# Looks made AFTER the sealed scoring of the follow-up sheet on how verses begin (none sealed).   usage: python -I after_begin.py > after_begin.out   (needs numpy)
import sys, os, csv, re, collections, xml.etree.ElementTree as ET
import numpy as np
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; DATA = HOME + '/kjv/data/oshb'; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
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
W = {'kjv': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'kjv1769': eng.load_bss(HOME + '/kjv/data/bss/kjv.csv'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv'), 'coverdale': eng.load_bss(HOME + '/kjv/data/bss/coverdale.csv')}
co = lambda bk: 'W' if bk in BOOKS[:12] else 'C' if bk in BOOKS[12:22] else 'O'
GROUPS = (('Westminster: Genesis to Leviticus', BOOKS[:3]), ('Westminster: Numbers to 2 Kings', BOOKS[3:12]), ('Cambridge: Chronicles, Ezra, Nehemiah, Esther', ['1Chr', '2Chr', 'Ezra', 'Neh', 'Esth']), ('Cambridge: Job to Song', BOOKS[17:22]), ('Oxford: Isaiah to Malachi', BOOKS[22:]))
def units(cond, fresh=True): return [k for k, m in first.items() if cond(m) and seen[k] == 1 and (k not in inpair or not fresh) and all(W[v].get(k) for v in W)]
def share(U, v, bks): z = [W[v][k][0] == 'and' for k in U if k[0] in bks]; return (sum(z) / len(z), len(z)) if z else (float('nan'), 0)
U = units(lambda m: m.startswith('HC/'))
print('1. BY GROUP OF BOOKS: units; the share beginning with And in the 1611 text, the 1769 text, Geneva, the Bishops\', Coverdale; the 1611 text less Geneva')
def groups(U):
    for nm, bks in GROUPS:
        s = {v: share(U, v, bks)[0] for v in W}; n = share(U, 'kjv', bks)[1]
        print(f'   {nm:48s} {n:5d}   ' + '  '.join(f'{s[v]:.3f}' for v in W) + f'   {s["kjv"] - s["geneva"]:+.3f}')
groups(U)
print('   the same, only verses whose Hebrew begins with a verb in the narrative form (wayyiqtol)'); groups(units(lambda m: re.match(r'HC/V.w', m) is not None))
print('   the same, verses whose Hebrew begins with the conjunction and another kind of word'); groups(units(lambda m: m.startswith('HC/') and re.match(r'HC/V.w', m) is None))
print('   the same, all verses whose Hebrew begins with the conjunction, the verses of the pairs counted in'); groups(units(lambda m: m.startswith('HC/'), fresh=False))
print('   the same, verses whose Hebrew does NOT begin with the conjunction'); groups(units(lambda m: not m.startswith('HC/')))
print('\n2. THE FIRST WORD, 1611 text against Geneva and against the Bishops\': the share of units that begin with the very same word (under the spelling key)')
print('   book: units; same as Geneva; same as the Bishops\'; Geneva same as the Bishops\'; and among units where neither the 1611 text nor Geneva begins with And: how many, and the share with the same word')
def agree(bks):
    Z = [k for k in U if k[0] in bks]; f = lambda a, b: np.mean([W[a][k][0] == W[b][k][0] for k in Z]); nn = [k for k in Z if W['kjv'][k][0] != 'and' and W['geneva'][k][0] != 'and']
    return f'{len(Z):5d}   {f("kjv", "geneva"):.3f}   {f("kjv", "bishops"):.3f}   {f("geneva", "bishops"):.3f}     {len(nn):4d}  {np.mean([W["kjv"][k][0] == W["geneva"][k][0] for k in nn]) if nn else float("nan"):.3f}'
for nm, bks in GROUPS: print(f'   {nm:48s} {agree(bks)}')
for b in BOOKS:
    if sum(1 for k in U if k[0] == b) >= 40: print(f'   {b:5s} {co(b)} {agree([b])}')
print('\n3. WHAT STANDS IN PLACE OF And (units where the 1611 text does not begin with And: its first word; and units where the 1611 text has And and Geneva has not: Geneva\'s first word)')
for nm, bks in GROUPS:
    Z = [k for k in U if k[0] in bks]; c1 = collections.Counter(W['kjv'][k][0] for k in Z if W['kjv'][k][0] != 'and'); c2 = collections.Counter(W['geneva'][k][0] for k in Z if W['kjv'][k][0] == 'and' and W['geneva'][k][0] != 'and')
    c3 = collections.Counter(W['kjv'][k][0] for k in Z if W['kjv'][k][0] != 'and' and W['geneva'][k][0] == 'and')
    print(f'   {nm}: {len(Z)} units')
    print(f'      the 1611 text, not And ({sum(c1.values())}): ' + ', '.join(f'{w} {n}' for w, n in c1.most_common(10)))
    print(f'      Geneva, where the 1611 text has And ({sum(c2.values())}): ' + ', '.join(f'{w} {n}' for w, n in c2.most_common(10)))
    print(f'      the 1611 text, where Geneva has And ({sum(c3.values())}): ' + ', '.join(f'{w} {n}' for w, n in c3.most_common(10)))
print('\n4. CHAPTER BY CHAPTER ACROSS THE LINE: the last ten chapters of 2 Kings and the chapters of 2 Chronicles 10 to 19 (units; And in the 1611 text; in Geneva)')
for b, chs in (('2Kgs', range(16, 26)), ('1Chr', range(10, 20)), ('2Chr', range(10, 20))):
    row = []
    for c in chs:
        Z = [k for k in U if k[0] == b and k[1] == c]; row.append(f'{c}: {sum(W["kjv"][k][0] == "and" for k in Z)}/{sum(W["geneva"][k][0] == "and" for k in Z)} of {len(Z)}')
    print(f'   {b}  ' + ';  '.join(row))
print('\n5. EXAMPLES: the first eight units of 2 Kings 23 and of 2 Chronicles 13 (1611 text, then Geneva): the opening words')
import glob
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
                if m: t = re.sub(r'\\f .*?\\f\*', ' ', m.group(2)); t = re.sub(r'\\x .*?\\x\*', ' ', t); t = re.sub(r'\\[a-z0-9+]+\*?', ' ', t); out[(BOOKS[i], ch, int(m.group(1)))] = re.sub(r'\s+', ' ', t.replace('¶', ' ')).strip()
    return out
RK, RG = raw_usfm(HOME + '/kjv/data/kjb1611'), raw_bss(HOME + '/kjv/data/bss/geneva.csv')
for b, c in (('2Kgs', 23), ('2Chr', 13)):
    for k in [k for k in sorted(U) if k[0] == b and k[1] == c][:8]: print(f'   {b} {c}:{k[2]:<3d} {" ".join(RK[k].split()[:7]):45s} | {" ".join(RG[k].split()[:7])}')
