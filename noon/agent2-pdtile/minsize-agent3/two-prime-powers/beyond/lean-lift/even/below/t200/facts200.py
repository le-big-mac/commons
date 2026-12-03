# facts200.py -- facts for the text, read from the two files of numbers and the files of rows (nothing typed).
import gzip, hashlib
from math import comb
def load(tag):
    d = {}
    for line in open('numbers-200-%s.tsv' % tag).read().split('\n'):
        if not line or line.startswith('#') or line.startswith('size'):
            continue
        f = line.split('\t')
        d[int(f[0])] = f
    return d
for tag in ('star', 'circ'):
    d = load(tag)
    od = [r for r in d if r % 2]
    print(tag, 'odd sizes', min(od), max(od), len(od), 'even sizes 26..200:', len([m for m in d if m % 2 == 0 and m >= 26]))
    print('  b(r) row not (r-2,1,1):', [r for r in od if d[r][4] != '(%d,1,1)' % (r - 2)])
    print('  rules of the b rows:', sorted(set(d[r][5] for r in od)))
    print('  os row not (r-5,5):', [(r, d[r][8]) for r in od if d[r][8] != '(%d,5)' % (r - 5)])
    print('  rules of the os rows:', sorted(set(d[r][9] for r in od)))
    for r in od:
        NU, b, os_ = int(d[r][2]), int(d[r][3]), int(d[r][7])
        assert b == NU + comb(r - 1, (r - 1) // 2) + int(d[r - 1][2])          # NU(r) + Z(r-1) + NP(r-1)
        if r >= 23:
            assert os_ == NU + 8 * int(d[r - 5][3]), r                             # NU(r) + b(5) * b(r-5)
    print('  b(r) = NU(r) + Z(r-1) + NP(r-1) at every odd r: asserted; os(r) = NU(r) + 8 b(r-5) for r >= 23: asserted')
    sh = lambda r, i: int(d[r][i]) / comb(r, r // 2)
    print('  b/M:', ' '.join('%d:%.5f' % (r, sh(r, 3)) for r in (19, 21, 23, 25, 27, 29, 39, 49, 59, 79, 99, 149, 199)))
    print('  os/M:', ' '.join('%d:%.5f' % (r, sh(r, 7)) for r in (19, 21, 23, 25, 27, 29, 39, 49, 59, 79, 99, 149, 199)))
    print('  NU/M:', ' '.join('%d:%.5f' % (r, sh(r, 2)) for r in (19, 21, 23, 25, 27, 29, 39, 49, 59, 79, 99, 149, 199)))
    mono_b = [r for r in od if r >= 27 and sh(r, 3) >= sh(r - 2, 3)]
    mono_o = [r for r in od if r >= 27 and sh(r, 7) >= sh(r - 2, 7)]
    print('  b/M not falling from r-2 to r, r >= 27:', mono_b, '; os/M not falling:', mono_o)
    ev = [m for m in d if m % 2 == 0 and m >= 26]
    print('  NP/Z at 26, 40, 100, 200:', ' '.join('%d:%.5f' % (m, int(d[m][2]) / comb(m, m // 2)) for m in (26, 40, 100, 200)))
    print('  (X-Z)/Z at 26, 30, 40, 100, 200:', ' '.join('%d:%.5f' % (m, (int(d[m][3]) - comb(m, m // 2)) / comb(m, m // 2)) for m in (26, 30, 40, 100, 200)))
    shs = [(d[m][10], m) for m in ev]
    print('  shares not falling from m-2 to m (m >= 28):', [m for m in ev if m >= 28 and d[m][10] >= d[m - 2][10]])
    print('  all close:', all(d[m][12] == 'yes' for m in ev), ' largest share', max(shs), ' smallest', min(shs))
    # counts of rows by rule
    cnt = {}
    n = 0
    for line in gzip.open('rows-%s.tsv.gz' % tag, 'rt'):
        f = line.split('\t')
        if f[0] == 'size':
            continue
        n += 1
        cnt[f[2]] = cnt.get(f[2], 0) + 1
    print('  rows in the file:', n, ' by rule:', sorted(cnt.items()))
    print('  number of first splits: even sizes 26..200:', sum(1 for _ in []), )
