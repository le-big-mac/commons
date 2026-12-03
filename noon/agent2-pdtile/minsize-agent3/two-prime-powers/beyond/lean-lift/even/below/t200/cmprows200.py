# cmprows200.py -- after my own runs: my rows of the sizes 18 to 38 with J's numbers (the run of test 1) against the
# row tables of T26's statement (I) (t26/tables-I/rows-18.txt, ..., rows-38.txt), row by row.
import gzip, re
import inputs200, core200

given = inputs200.t24_given()
J = inputs200.t26_numbers()[0]
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
core200.recursion(given, J, U, 38, rowfile='rows-test1-J.tsv.gz')
mine = {}
for line in gzip.open('rows-test1-J.tsv.gz', 'rt').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        mine[(int(f[0]), f[1])] = [int(w) for w in f[3:9]]
tot = eqnum = eqlast = eqall = 0
piece = []
for s in range(18, 39):
    n = 0
    for line in open(inputs200.BASE + '/below/t26/tables-I/rows-%d.txt' % s, encoding='utf-8').read().split('\n'):
        if not line or line.startswith('#'):
            continue
        f = [c.strip() for c in line.split('|')]
        key = (s, f[0])
        theirs = [int(f[i]) for i in range(2, 8)]
        assert key in mine, key
        m_ = mine[key]
        tot += 1; n += 1
        eqnum += m_[4] == theirs[4]
        eqlast += m_[5] == theirs[5]
        if m_ == theirs:
            eqall += 1
        else:
            piece.append((key, m_, theirs))
    assert n == len(core200.splits(s)), (s, n)
print('rows of the sizes 18 to 38 in T26\'s tables-I: %d; every one is a row of mine: yes' % tot)
print('the row\'s number equal: %d of %d; the last column (even: Z + number; odd: the number of (O6) with Remark O7) equal: %d of %d' % (eqnum, tot, eqlast, tot))
print('all six columns (E, II other, III, N, number, last) equal: %d of %d' % (eqall, tot))
only_split = sum(1 for k, a, b in piece if a[0] + a[1] == b[0] + b[1] and a[2:] == b[2:])
print('rows that differ only in how one number is split between E and "II other": %d; other differences: %d' % (only_split, len(piece) - only_split))
for k, a, b in piece[:4]:
    print('   e.g.', k, 'mine', a, 'T26', b)
assert eqnum == tot and eqlast == tot and len(piece) == only_split
