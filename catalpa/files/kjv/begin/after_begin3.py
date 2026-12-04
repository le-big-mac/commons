# Looks made AFTER both scorings, following the checker's read of the draft (check-kjv-4.md): counts behind the page's tables, and three figures it asked for.
# usage: python -I after_begin3.py > after_begin3.out   (needs numpy)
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
W = {'kjv': eng.load_usfm(HOME + '/kjv/data/kjb1611'), 'geneva': eng.load_bss(HOME + '/kjv/data/bss/geneva.csv'), 'bishops': eng.load_bss(HOME + '/kjv/data/bss/bishops.csv')}
U = [k for k, m in first.items() if m.startswith('HC/') and seen[k] == 1 and k not in inpair and all(W[v].get(k) for v in W)]
K = np.array([W['kjv'][k][0] == 'and' for k in U]); G = np.array([W['geneva'][k][0] == 'and' for k in U]); B = np.array([W['bishops'][k][0] == 'and' for k in U])
bk = np.array([k[0] for k in U]); chn = np.array([k[1] for k in U]); nar = np.array([re.match(r'HC/V.w', first[k]) is not None for k in U])
co = lambda b: 'W' if b in BOOKS[:12] else 'C' if b in BOOKS[12:22] else 'O'
Wb = BOOKS[:12]; Cb = ['1Chr', '2Chr', 'Ezra', 'Neh', 'Esth']; Ob = ['Isa', 'Jer', 'Ezek', 'Dan', 'Hos', 'Amos', 'Zech']; KGS = ['1Kgs', '2Kgs']; CHR = ['1Chr', '2Chr']
print('1. BY BOOK, THE COUNTS (books with 40 units or more): units; units beginning with And in the 1611 King James, in Geneva, in the Bishops\'')
for b in BOOKS:
    k = bk == b
    if k.sum() >= 40: print(f'   {b} {co(b)} {int(k.sum())} {int(K[k].sum())} {int(G[k].sum())} {int(B[k].sum())}')
print('\n2. WHERE THE TWO OLDER BIBLES DISAGREE ABOUT And: units where only the Bishops\' has it, units where only Geneva has it; the share of both in which the 1611 text goes with the Bishops\'')
dis = B != G
for nm, g in (('Kings', KGS), ('Chronicles', CHR), ('Westminster\'s twelve', Wb), ('Cambridge\'s five histories', Cb), ('Oxford\'s seven', Ob)):
    k = np.isin(bk, g) & dis; print(f'   {nm:26s} {int((k & B).sum()):5d} {int((k & G).sum()):5d}   {float((K[k] == B[k]).mean()):.3f}')
print('\n3. OXFORD\'S FIRST WORD where it is not the Bishops\' first word: how often it is Geneva\'s')
fw = lambda v: np.array([W[v][k][0] for k in U]); fk, fg, fb = fw('kjv'), fw('geneva'), fw('bishops')
for nm, g in (('Oxford, all its books', BOOKS[22:]), ('Isaiah', ['Isa']), ('Cambridge\'s five histories', Cb), ('Westminster\'s twelve', Wb)):
    k = np.isin(bk, g) & (fk != fb); print(f'   {nm:26s} {int(k.sum()):5d} units where the 1611 first word is not the Bishops\'; Geneva\'s in {float((fk[k] == fg[k]).mean()):.3f}')
print(f'\n4. STORY-TELLING VERSES (the Hebrew begins with the narrative verb form): {int(nar.sum())} of {len(U)} units; in Kings {int((nar & np.isin(bk, KGS)).sum())}, in Chronicles {int((nar & np.isin(bk, CHR)).sum())}')
lists = (bk == '1Chr') & (((chn >= 1) & (chn <= 9)) | ((chn >= 23) & (chn <= 27)))
f = lambda X, Y, bs, m: np.mean([X[(bk == b) & m].mean() - Y[(bk == b) & m].mean() for b in bs])
print(f'\n5. THE BISHOPS\' LESS GENEVA, books as units, Westminster\'s twelve less Cambridge\'s five: all units {f(B, G, Wb, np.ones(len(U), bool)) - f(B, G, Cb, np.ones(len(U), bool)):+.3f}; without the lists of 1 Chronicles {f(B, G, Wb, ~lists) - f(B, G, Cb, ~lists):+.3f}; story-telling verses {f(B, G, Wb, nar) - f(B, G, Cb, nar):+.3f}')
print(f'   the King James less the Bishops\', books as units: Westminster\'s twelve {f(K, B, Wb, np.ones(len(U), bool)):+.3f}; Oxford\'s seven {f(K, B, Ob, np.ones(len(U), bool)):+.3f}')
print('\n6. THE BISHOPS\' BIBLE IN THE KING JAMES\'S PLACE, the six statements of the sheet (the Bishops\' share less Geneva\'s for a; B2 cannot be asked)')
bg = lambda g, m=None: B[np.isin(bk, g) & (np.ones(len(U), bool) if m is None else m)].mean() - G[np.isin(bk, g) & (np.ones(len(U), bool) if m is None else m)].mean()
b1 = bg(KGS) - bg(CHR); b5 = bg(['1Sam', '2Sam']) - bg(KGS); ab = {b: B[bk == b].mean() - G[bk == b].mean() for b in Wb + Cb + Ob}; mW, mC, mO = (np.mean([ab[b] for b in g]) for g in (Wb, Cb, Ob))
print(f'   B1 Kings less Chronicles {b1:+.3f}: would hold.  B3 Westminster\'s twelve less Cambridge\'s five {mW - mC:+.3f}: would hold.  B4: 7 of 6,188 relabellings (after_begin2.out): would hold.')
print(f'   B5 Samuel against Kings {b5:+.3f} in size against {b1:+.3f}: would {"hold" if abs(b5) < b1 else "fail"}.  B6 Westminster\'s twelve {mW:+.3f}, Oxford\'s seven {mO:+.3f}: would {"hold" if mW > mO else "fail"}.')
print('\n7. AT THE LINE ITSELF, at equal older Bibles (the share with And in the 1611 text within the four cases of what the Bishops\' and Geneva have, weighed by the two sides\' pooled shares of the cases; ranges: whole chapters drawn again)')
cell = (2 * B.astype(int) + G.astype(int)); ch = np.array([f'{k[0]} {k[1]}' for k in U])
def std(z, wts): return sum(wts[c] * K[z[cell[z] == c]].mean() for c in range(4) if (cell[z] == c).any()) / sum(wts[c] for c in range(4) if (cell[z] == c).any())
def contrast4(m1, m2, nb=1000):
    ix = np.where(m1 | m2)[0]; wts = np.bincount(cell[ix], minlength=4) / len(ix); f = lambda z: std(z[m1[z]], wts) - std(z[m2[z]], wts); val = f(ix); cl = ch[ix]; members = [ix[cl == c] for c in np.unique(cl)]; rng = np.random.default_rng(20261204); out = []
    for _ in range(nb):
        z = np.concatenate([members[j] for j in rng.integers(0, len(members), len(members))])
        if m1[z].any() and m2[z].any(): out.append(f(z))
    out.sort(); return f'{val:+.3f} ({out[int(0.025 * len(out))]:+.3f} to {out[int(0.975 * len(out)) - 1]:+.3f}); {int(m1.sum())} and {int(m2.sum())} units'
kg = np.isin(bk, KGS); k2 = bk == '2Kgs'; c1 = bk == '1Chr'; c2 = bk == '2Chr'; cr = np.isin(bk, CHR)
for nm, m1, m2 in (('2 Kings less 1 Chronicles', k2, c1), ('2 Kings less 1 Chronicles without its lists (chapters 1 to 9, 23 to 27)', k2, c1 & ~lists), ('Kings less Chronicles', kg, cr), ('Kings less Chronicles without the lists', kg, cr & ~lists), ('Kings less 2 Chronicles', kg, c2),
                   ('Genesis less Exodus', bk == 'Gen', bk == 'Exod'), ('Genesis to Leviticus less Numbers to 2 Kings', np.isin(bk, BOOKS[:3]), np.isin(bk, BOOKS[3:12]))):
    print(f'   {nm:72s} {contrast4(m1, m2)}')
print('   the four cases in Chronicles without the lists: ' + '; '.join(f'{nm} {K[cr & ~lists & (cell == c)].mean():.3f} ({int((cr & ~lists & (cell == c)).sum())})' for c, nm in ((3, 'both have And'), (2, 'the Bishops\' only'), (1, 'Geneva only'), (0, 'neither'))))
print('   the four cases in Cambridge\'s five histories and Oxford\'s seven are in after_begin2.out, part 4')
print(f'\n8. AGAINST THE BISHOPS\', Westminster\'s twelve books together: And in the 1611 text where the Bishops\' has another word {int((np.isin(bk, Wb) & K & ~B).sum())}; another word where the Bishops\' has And {int((np.isin(bk, Wb) & ~K & B).sum())}')
print('   the 1611 text less the Bishops\', by book, in a hundred: ' + '; '.join(f'{b} {100 * (K[bk == b].mean() - B[bk == b].mean()):+.1f}' for b in Wb))
print('\n9. THE FOUR CASES, with counts: verses in the case, and of them how many begin with And in the 1611 text (both older Bibles have And; the Bishops\' only; Geneva only; neither)')
for nm, m in (('Westminster\'s twelve', np.isin(bk, Wb)), ('Cambridge\'s five histories', np.isin(bk, Cb)), ('Oxford\'s seven', np.isin(bk, Ob)), ('Kings', kg), ('Chronicles', cr), ('Chronicles without the lists', cr & ~lists), ('Chronicles, the lists alone', cr & lists)):
    print(f'   {nm:30s} ' + '; '.join(f'{int((m & (cell == c) & K).sum())} of {int((m & (cell == c)).sum())} ({100 * K[m & (cell == c)].mean():.1f})' for c in (3, 2, 1, 0)))
print(f'   all Oxford\'s books: the 1611 first word is Geneva\'s first word in {int((np.isin(bk, BOOKS[22:]) & (fk == fg)).sum())} of {int(np.isin(bk, BOOKS[22:]).sum())} units ({100 * (fk == fg)[np.isin(bk, BOOKS[22:])].mean():.1f})')
