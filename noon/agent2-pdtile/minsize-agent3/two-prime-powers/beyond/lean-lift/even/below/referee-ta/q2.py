# Referee ta, T200, run 2: my numbers against the author's files (u-odd.tsv, numbers-200-*.tsv, rows-*.tsv.gz) and the printed numbers against the files.
import sys, gzip, re, pickle, collections
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab3 import *

T = '/home/agent3/lean/lift-check/even/below/t200/'
bad = 0


def res(ok, text):
    global bad
    if not ok:
        bad += 1
    print('RESULT %s: %s' % ('holds' if ok else 'FAILS', text))


# ---- u-odd.tsv
n = 0
du = []
for line in open(T + 'u-odd.tsv', encoding='utf-8'):
    c = line.rstrip('\n').split('\t')
    if not c[0].isdigit():
        continue
    m = int(c[0]); n += 1
    if (int(c[1]), int(c[2])) != U_fast(m):
        du.append(m)
res(n == 98 and not du, 'u-odd.tsv: %d lines (odd m from 5 to 199), U and the count of patterns equal to mine; different: %s' % (n, du))

txt = open(T + 'result.as-returned.md', encoding='utf-8').read()
one = ' '.join(txt.split())
star, circ = read_sa()


def tup(s):
    return tuple(int(t) for t in re.findall(r'\d+', s))


for name, sym, tab in (('star', r'\*', star), ('circ', '°', circ)):
    P = pickle.load(open('my-%s.pkl' % name, 'rb'))
    print('=== statement', name)
    # ---- numbers file
    lines = open(T + 'numbers-200-%s.tsv' % name, encoding='utf-8').read().split('\n')
    head = lines[0]
    res(('os(15) = %d at (10, 5)' % P['os'][15]) in head and ('os(17) = %d at (12, 5)' % P['os'][17]) in head, 'first line of the file has my os(15), os(17)')
    F = {}
    nl = 0
    dn = []
    for l in lines[2:]:
        if not l.strip():
            continue
        c = l.split('\t')
        m = int(c[0]); nl += 1
        F[m] = c
        if m % 2 == 0:
            mine = ['even', str(P['NP'][m]), str(P['X'][m]), P['at'][m], str(P['X'][m] - Z(m)), fmt5(share_up(P['X'][m], m)), str(largestX(m)), 'yes' if closes(P['X'][m], m) else 'no']
            theirs = [c[1], c[2], c[3], [tup(c[4])], c[6], c[10], c[11], c[12]]
        else:
            mine = ['odd', str(P['NUo'][m]), str(P['b'][m]), P['at'][m], str(P['b'][m]), str(P['os'][m]), P['osat'][m]]
            theirs = [c[1], c[2], c[3], [tup(c[4])], c[6], c[7], [tup(c[8])]]
        if mine != theirs:
            dn.append((m, mine, theirs))
    res(nl == 183 and not dn, 'numbers-200-%s.tsv: %d lines (sizes 18 to 200), every one equal to mine (NP or NU, X or b, the largest row and its number, share, largest X, closes; os and its row); different: %s' % (name, nl, dn[:3]))
    res(all(F[m][12] == 'yes' for m in range(26, 201, 2)), 'column closes: yes at each of the 88 even sizes 26..200')
    # ---- printed numbers against the file (= against mine)
    seg_a = one[one.index('**Theorem T200 (I\\*)'):one.index('**Theorem T200 (I°)')] if name == 'star' else one[one.index('**Theorem T200 (I°)'):one.index('**Which numbers differ between')]
    xs = re.findall(r'X' + sym + r'\((\d+)\) = (\d+)', seg_a)
    okx = all(int(v) == P['X'][int(m)] for m, v in xs)
    res(len(xs) == 24 and okx, 'theorem (a): %d printed X(m), all equal to the file and to mine' % len(xs))
    tr = re.findall(r'r = (\d+): (\d+), (\d+), (\d+)', seg_a)
    okt = all((int(b), int(o), int(u)) == (P['b'][int(r)], P['os'][int(r)], P['NUo'][int(r)]) for r, b, o, u in tr)
    res(len(tr) == 27 and okt, 'theorem (b): %d printed triples, all equal to the file and to mine' % len(tr))
    # part 0 table
    nt = 0
    okt = True
    for line in txt.split('\n'):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 9 and c[0].isdigit():
            m = int(c[0]); nt += 1
            col = c[1:5] if name == 'star' else c[5:9]
            mine = [str(tab[m]), str(P['X'][m]), fmt5(share_up(P['X'][m], m)), '(' + ','.join(map(str, P['at'][m][0])) + ')']
            if col != mine:
                okt = False
                print('   DIFF part 0', m, col, mine)
    res(nt == 19 and okt, 'part 0 table: %d lines, the four columns of this statement equal to mine' % nt)
    # part 6: shares at every even size
    key = '**The shares at every even size, (I\\*)**' if name == 'star' else '**The shares at every even size, (I°):**'
    i = one.index(key)
    seg = one[i:i + 2600]
    seg = seg[:seg.index('. **') + 1] if '. **' in seg else seg
    sh = re.findall(r'(\d+): (0\.\d{5})', seg)
    oks = all(fmt5(share_up(P['X'][int(m)], int(m))) == v for m, v in sh)
    res(len(sh) == 88 and oks and [int(m) for m, v in sh] == list(range(26, 201, 2)), 'part 6: %d printed shares, each my share rounded up' % len(sh))
    # every printed share an upper value, and not the nearest
    up_ne_near = [m for m in range(26, 201, 2) if share_up(P['X'][m], m) != share_near(P['X'][m], m)]
    print('   sizes where rounded up differs from rounded to the nearest:', len(up_ne_near), 'of 88')
    # ---- rows
    mine_f = gzip.open('my-rows-%s.tsv.gz' % name, 'rt')
    their_f = gzip.open(T + 'rows-%s.tsv.gz' % name, 'rt', encoding='utf-8')
    their_f.readline()
    nrow = same = 0
    kinds = collections.Counter()
    labels = collections.Counter()
    other = []
    for lm, lt in zip(mine_f, their_f):
        a = lm.rstrip('\n').split('\t')
        b = lt.rstrip('\n').split('\t')
        nrow += 1
        m = int(a[0])
        assert int(b[0]) == m and tup(b[1]) == tup(a[1]), (a[:2], b[:2])
        mv = a[4:10]
        tv = b[3:9]
        mark_t = ('*' if len(b) > 9 and b[9].strip() else '') + ('o' if len(b) > 10 and b[10].strip() else '')
        labels[(a[2], a[3], b[2])] += 1
        if mv == tv and a[10] == mark_t:
            same += 1
        else:
            what = tuple(nm for nm, x, y in zip(('E', 'II', 'III', 'N', 'number', 'last'), mv, tv) if x != y) + (('mark',) if a[10] != mark_t else ())
            kinds[(m % 2, a[2], a[3], what)] += 1
            if set(what) - {'E', 'II'} or int(mv[0]) + int(mv[1]) != int(tv[0]) + int(tv[1]):
                other.append((a, b))
    rest = mine_f.readline() or their_f.readline()
    res(nrow == 233836 and not rest, 'rows-%s.tsv.gz: %d rows compared, same sizes and splits in the same order' % (name, nrow))
    print('   equal in E, II other, III, N, the number, the last column and both marks:', same, '; different:', nrow - same)
    print('   kinds of difference (parity, my kind, my term, columns):', dict(kinds))
    res(not other, 'no row differs in III, N, the number, the last column or a mark, and E + II is the same in every row; exceptions: %s' % other[:2])
    print('   labels of the author against my kind and term:')
    for k in sorted(labels):
        print('      ', k, labels[k])
print('RESULT lines FAILS:', bad)
