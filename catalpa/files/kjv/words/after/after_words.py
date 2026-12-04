# Looks made AFTER the sealed scoring of the sheet on rendering choices (none of this was sealed).   usage: python -I after_words.py > after_words.out   (needs numpy)
import sys, os, csv, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wcore as w, common
BOOKS = w.BOOKS; ms = w.Markers(w.HERE + '/out/markers.tsv'); msb = w.Markers(w.HERE + '/out/markers-bishops.tsv')
B, G, K = ms.states('bishops'), ms.states('geneva'), ms.states('kjv1769')
REV = {}
for name, bs in (('Parker', 'Gen Exod'), ('Pierson', 'Lev Num Job Prov'), ('Alley', 'Deut'), ('Davies', 'Josh Judg Ruth 1Sam 2Sam'), ('Sandys', '1Kgs 2Kgs 1Chr 2Chr'), ('unnamed', 'Ezra Neh Esth'), ('T. B.', 'Ps'), ('Perne', 'Eccl Song'),
                 ('Horne', 'Isa Jer Lam'), ('Bentham', 'Ezek Dan'), ('Grindal', 'Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal')):
    for b in bs.split(): REV[b] = name
def going_by_book(m, T, C1, C2):
    """by book: verses where the two held versions have different words of a marker and the target has one of them; how many of them have the first held version's word"""
    n = np.zeros(len(BOOKS)); g = np.zeros(len(BOOKS))
    for j in range(len(m)):
        t, c1, c2 = T[j], C1[j], C2[j]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
        if k.any(): bk = w.BOOK[m.U[j][k]]; np.add.at(n, bk, 1); np.add.at(g, bk, t[k] == c1[k])
    return n, g
nk, gk = going_by_book(ms, K, B, G); nb, gb = going_by_book(msb, msb.states('bishops'), msb.states('geneva'), msb.states('coverdale'))
print('1. BY BOOK. Left: where the Bishops\' and Geneva have different words of a marker and the 1769 King James has one of them, how often it has the Bishops\' (verses).')
print('   Right: the Bishops\' Bible in the King James\'s place (its own markers): where Geneva and Coverdale have different words, how often the Bishops\' has Geneva\'s; and who revised the book for the Bishops\' Bible, by Moulton.')
for i, b in enumerate(BOOKS):
    if nk[i] >= 15 or nb[i] >= 15: print(f'   {b:5s} {common.COMPANY(b)}   {gk[i] / nk[i] if nk[i] else float("nan"):.3f} ({int(nk[i]):4d})      {gb[i] / nb[i] if nb[i] else float("nan"):.3f} ({int(nb[i]):4d})   {REV[b]}')
grp = (('Genesis to Deuteronomy', BOOKS[:5]), ('Joshua to 2 Samuel', BOOKS[5:10]), ('Kings', BOOKS[10:12]), ('Chronicles', BOOKS[12:14]), ('Ezra, Nehemiah, Esther', BOOKS[14:17]), ('Job', ['Job']), ('Psalms', ['Ps']), ('Proverbs, Ecclesiastes, Song', BOOKS[19:22]),
       ('Isaiah, Jeremiah, Lamentations', BOOKS[22:25]), ('Ezekiel to Malachi', BOOKS[25:]))
print('   by stretch of books, the same two shares:')
for nm, bs in grp:
    ix = [BOOKS.index(b) for b in bs]; print(f'   {nm:32s} {gk[ix].sum() / nk[ix].sum():.3f} ({int(nk[ix].sum()):4d})      {gb[ix].sum() / nb[ix].sum():.3f} ({int(nb[ix].sum()):4d})')
ok = (nk >= 15) & (nb >= 15); print(f'   over the {int(ok.sum())} books with 15 such verses or more of each kind, the two shares go together at {np.corrcoef((gk / np.where(nk > 0, nk, 1))[ok], (gb / np.where(nb > 0, nb, 1))[ok])[0, 1]:+.2f}')
print('\n2. SOME SINGLE MARKERS, by stretch of books: verses where the 1769 King James has x, has y; and among those verses, what the Bishops\' and Geneva have (x, y or neither)')
def one(unit, x, y):
    j = [i for i, m in enumerate(ms.M) if m['unit'] == unit and m['x'] == x and m['y'] == y][0]; print(f'   {unit} {ms.M[j]["hebrew"]}: {x} / {y}')
    for nm, bs in grp:
        k = np.isin(w.BOOK[ms.U[j]], [BOOKS.index(b) for b in bs]); t = K[j][k]; b_, g_ = B[j][k], G[j][k]
        if (t < 2).sum() < 5: continue
        cell = lambda s, v: '/'.join(str(int(((t == s) & (v == q)).sum())) for q in (0, 1, 2))
        print(f'      {nm:32s} King James {x} {int((t == 0).sum()):3d} (the Bishops\' x/y/other {cell(0, b_)}; Geneva {cell(0, g_)}),  {y} {int((t == 1).sum()):3d} (the Bishops\' {cell(1, b_)}; Geneva {cell(1, g_)})')
for u, x, y in (('2534:Ns', 'furi', 'wrath'), ('1471a:Np', 'nations', 'heathen'), ('3293a:Ns', 'forest', 'wod'), ('3519:Ns', 'glori', 'honour'), ('2617a:Ns', 'merci', 'kindns'), ('1121a:Np', 'children', 'sons'), ('4421:Ns', 'war', 'batl'), ('8269:Np', 'princs', 'captains')):
    try: one(u, x, y)
    except IndexError: print(f'   (no marker {u} {x}/{y})')
print('\n3. WHICH PSALTER IS IN THE BISHOPS\' FILE?  Psalm 23:1-2 in the Bishops\' file, Coverdale\'s and Geneva\'s')
def raw(path):
    out = {}
    for row in csv.reader(open(path, encoding='utf-8')):
        if len(row) == 6 and row[0].isdigit() and int(row[2]) <= 39: out[(BOOKS[int(row[2]) - 1], int(row[3]), int(row[4]))] = row[5]
    return out
for nm in ('bishops', 'coverdale', 'geneva'):
    R = raw(common.PATH[nm]); print(f'   {nm:9s} {R[("Ps", 23, 1)]} | {R[("Ps", 23, 2)]}')
