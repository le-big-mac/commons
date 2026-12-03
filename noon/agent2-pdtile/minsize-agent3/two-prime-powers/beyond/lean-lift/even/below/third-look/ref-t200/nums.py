# Forms again, from the frozen number and row files (read as data) and by exact integers, the numbers that the
# last replacements changed or added in the paragraph of quotients.
import gzip, hashlib, math, sys
from fractions import Fraction as F
from math import comb, isqrt
D = '/home/agent3/lean/lift-check/even/below/t200/'
want = {'numbers-200-star.tsv': 'aec8fde1a8c082778c691358c5937bcfaf8eaadec3a7a7b93b1ca7c3495d12c2',
        'numbers-200-circ.tsv': '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3',
        'rows-star.tsv.gz': '15ebb416a7fe462e8ad5dea2f638ca6717f32d7e5fe4bad1cf28be0da5f3e30e',
        'rows-circ.tsv.gz': 'bae8c3905e5a8fbee77275c0ede3c6de3e5d0355aa103180990dd8b0ce4facdf'}
for f, h in want.items():
    got = hashlib.sha256(open(D + f, 'rb').read()).hexdigest()
    print('sha256', f, 'as the text prints it:', got == h)
    assert got == h
Z = lambda m: comb(m, m // 2)
def six(q, mode='near'):
    q = F(q)
    if mode == 'down':
        return '%.6f' % (math.floor(q * 10**6) / 10**6)
    return '%.6f' % (round(q * 10**6) / 10**6)
def nine(q):
    return '%d.%09d' % (0, math.floor(F(q) * 10**9))

# (a) the closing bound
def xmax(m):
    x = isqrt((4**m - 1) // m)
    while (x + 1) ** 2 * m < 4**m: x += 1
    while x * x * m >= 4**m: x -= 1
    return x
def bound(m):
    return F(xmax(m) - Z(m), Z(m))
print('(a) closing bound (largest O/Z at which a size closes): 150:', nine(bound(150)), ' 200:', nine(bound(200)))
falls = all(bound(m + 2) < bound(m) for m in range(26, 400, 2))
print('    falls at every even step from 26 to 400:', falls, '; bound(400) =', nine(bound(400)), '; sqrt(pi/2) - 1 = %.6f' % (math.sqrt(math.pi / 2) - 1))
print('    4*Z(196)/Z(200) = %s' % six(F(4 * Z(196), Z(200))))

def numbers(name):
    X, NP, top = {}, {}, {}
    for l in open(D + name, encoding='utf-8'):
        if l.startswith('#') or l.startswith('size'): continue
        c = l.rstrip('\n').split('\t')
        m = int(c[0])
        if c[1] == 'even':
            NP[m] = int(c[2]); X[m] = int(c[3]); top[m] = c[4]
    return X, NP, top
def rows(name, lo):
    R = {}
    with gzip.open(D + name, 'rt', encoding='utf-8') as fh:
        head = fh.readline().rstrip('\n').split('\t')
        for l in fh:
            c = l.rstrip('\n').split('\t')
            m = int(c[0])
            if m % 2 or m < lo: continue
            R.setdefault(m, []).append((c[1], c[2], int(c[3]), int(c[4]), int(c[5]), int(c[6]), int(c[7])))
    return head, R
Xs, NPs, tops = numbers('numbers-200-star.tsv')
Xc, NPc, topc = numbers('numbers-200-circ.tsv')
head, Rs = rows('rows-star.tsv.gz', 146)
_, Rc = rows('rows-circ.tsv.gz', 146)
print('columns of a row:', head[:8])
for nm, X in (('(I*)', Xs), ('(I°)', Xc)):
    q150, q200 = F(X[150] - Z(150), Z(150)), F(X[200] - Z(200), Z(200))
    print('O/Z %s: 150: %s (%s)  200: %s (%s); falls at every step 150 to 200: %s' % (nm, six(q150), nine(q150), six(q200), nine(q200),
          all(F(X[m + 2] - Z(m + 2), Z(m + 2)) < F(X[m] - Z(m), Z(m)) for m in range(150, 200, 2))))
    print('    room in these terms at 200, exactly: %s ; the text\'s difference: %.6f' % (nine(bound(200) - q200), 0.254881 - float(six(q200))))
print('NP*(m)/Z(m), even m 150 to 200: least %s, largest %s' % (six(min(F(NPs[m], Z(m)) for m in range(150, 202, 2))), six(max(F(NPs[m], Z(m)) for m in range(150, 202, 2)))))

# (b) (I°): the quotient minus the fixed point of the row (m-4,2,2)
print('(b) (I°): O(m)/Z(m) minus the fixed point of the row (m-4,2,2):')
out = []
for m in range(170, 202, 2):
    r = [x for x in Rc[m] if x[0] == '(%d,2,2)' % (m - 4)]
    assert len(r) == 1
    split, rule, E, S, III, N, num = r[0]
    assert N == NPc[m] and num == E + S + III + N, (m, r[0])
    assert III == 4 * (Xc[m - 4] - Z(m - 4)), m
    istop = (Xc[m] - Z(m) == num)
    fp = F(N + E + S, Z(m)) / (1 - F(4 * Z(m - 4), Z(m)))
    q = F(Xc[m] - Z(m), Z(m))
    out.append((m, q - fp, istop, topc[m], rule))
print('    ' + ', '.join('%d: %s' % (m, six(d)) for m, d, _, _, _ in out))
print('    rounded down instead: ' + ', '.join('%d: %s' % (m, six(d, 'down')) for m, d, _, _, _ in out))
print('    the row is the top row at each of the 16 sizes:', all(t for _, _, t, _, _ in out), '; rules:', sorted(set(r for *_, r in out)))
print('    least %s at %d, largest %s at %d; all positive: %s' % (six(min(d for _, d, *_ in out)), min(out, key=lambda t: t[1])[0], six(max(d for _, d, *_ in out)), max(out, key=lambda t: t[1])[0], all(d > 0 for _, d, *_ in out)))
m = 200
r = [x for x in Rc[m] if x[0] == '(196,2,2)'][0]
print('    at 200: NP %s, E %s, S\' %s, III %s of Z(200), in all %s; fixed point %s; O/Z %s' % (six(F(r[5], Z(m))), six(F(r[2], Z(m))), six(F(r[3], Z(m))), six(F(r[4], Z(m))), six(F(r[6], Z(m))),
      six(F(r[5] + r[2] + r[3], Z(m)) / (1 - F(4 * Z(196), Z(m)))), six(F(Xc[m] - Z(m), Z(m)))))

# (c) (I*): the two largest rows of each even size from 150 to 200
print('(c) (I*): the two largest rows and (top - second)/Z(m):')
dist = {}
for m in range(150, 202, 2):
    rr = sorted(Rs[m], key=lambda x: -x[6])
    assert rr[0][6] == Xs[m] - Z(m)
    a = [x for x in Rs[m] if x[0] == '(%d,6,6)' % (m - 12)][0]
    b = [x for x in Rs[m] if x[0] == '(%d,2,2)' % (m - 4)][0]
    dist[m] = (rr[0][0], rr[1][0], rr[2][0], F(rr[0][6] - rr[1][6], Z(m)), F(a[6] - b[6], Z(m)))
for m in range(150, 202, 2):
    t, s, th, d, d2 = dist[m]
    print('    %d: top %s second %s third %s  distance %s  (kinds (m-12,6,6) and (m-4,2,2): %s)' % (m, t, s, th, six(d), six(d2)))
print('    tenth sizes:', ', '.join(six(dist[m][3]) for m in range(150, 201, 10)))
print('    even steps from 152 to 200 at which the distance does not fall:', [m for m in range(152, 202, 2) if not dist[m][3] < dist[m - 2][3]])
m = 200
tops_ = sorted(Rs[m], key=lambda x: -x[6])[:2]
for x in tops_:
    num = Z(m) + x[6]
    # share rounded up to five places by integers: least k with k^2 * 4^m >= num^2 * m * 10^10
    k = isqrt(num * num * m * 10**10 // 4**m)
    while k * k * 4**m < num * num * m * 10**10: k += 1
    print('    200: row %s share (rounded up) 0.%05d' % (x[0], k))
