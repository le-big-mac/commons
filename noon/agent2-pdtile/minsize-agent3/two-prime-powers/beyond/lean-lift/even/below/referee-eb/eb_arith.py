# referee eb: the arithmetic of the joining, in integers (and exact fractions for the constants)
import re, sys, hashlib
from math import comb, isqrt
from fractions import Fraction as Fr

E = '/home/agent3/lean/lift-check/even/'
CIRC = E + 'below/t200/numbers-200-circ.tsv'
STAR = E + 'below/t200/numbers-200-star.tsv'
INP = E + 'below/t200/inputs200.out'
SANP = E + 'below/sa/np-star.tsv'
T24 = E + 'round24e/t24/result.final.md'

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def share_up(X, m, places):
    # least s with s/10^places >= X*sqrt(m)/2^m
    num = X * X * m * 10 ** (2 * places)
    den = 4 ** m
    q = -(-num // den)          # ceil(num/den)
    s = isqrt(q)
    if s * s < q:
        s += 1
    # s is least with s^2 >= ceil(num/den) i.e. s^2*den >= num
    assert s * s * den >= num and (s == 0 or (s - 1) * (s - 1) * den < num)
    return s

def fmt(s, places):
    return '%d.%0*d' % (s // 10 ** places, places, s % 10 ** places)

def read_table(p):
    rows = {}
    for ln in open(p, encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('size'):
            continue
        f = ln.rstrip('\n').split('\t')
        assert len(f) == 13, len(f)
        r = int(f[0])
        assert f[1] == ('even' if r % 2 == 0 else 'odd')
        rows[r] = f
    return rows

print('sha256 circ', sha(CIRC))
print('sha256 star', sha(STAR))
print('sha256 inputs200.out', sha(INP))
print('sha256 sa np-star.tsv', sha(SANP))
print('sha256 T24 final', sha(T24))

res = {}
for name, p in (('circ', CIRC), ('star', STAR)):
    rows = read_table(p)
    assert sorted(rows) == list(range(18, 201)), (min(rows), max(rows), len(rows))
    ev = [m for m in range(26, 201, 2)]
    assert len(ev) == 88
    fail = []
    best = (0, None)
    sharediff = []
    largestdiff = []
    closesno = []
    for m in ev:
        X = int(rows[m][3])
        if not X * X * m < 4 ** m:
            fail.append(m)
        s = share_up(X, m, 5)
        if s > best[0]:
            best = (s, m)
        if fmt(s, 5) != rows[m][10]:
            sharediff.append(m)
        L = isqrt((4 ** m - 1) // m)
        assert L * L * m < 4 ** m and (L + 1) * (L + 1) * m >= 4 ** m
        if str(L) != rows[m][11]:
            largestdiff.append(m)
        if rows[m][12] != 'yes':
            closesno.append(m)
        assert comb(m, m // 2) <= X <= 2 ** m
    print(name, 'even 26..200: sizes', len(ev), 'failing X^2*m<4^m:', fail, 'largest share', fmt(best[0], 5), 'at', best[1],
          '| share column differs at', sharediff, '| largest-X column differs at', largestdiff, '| closes not yes at', closesno)
    # 18..24
    e2 = [18, 20, 22, 24]
    out = []
    for m in e2:
        X = int(rows[m][3])
        ok = X * X * m < 4 ** m
        out.append((m, X, ok, fmt(share_up(X, m, 5), 5), rows[m][10]))
    print(name, 'even 18..24 (m, b, b^2*m<4^m, share up, file share):', out)
    # odd 19..199
    od = list(range(19, 200, 2))
    assert len(od) == 91
    fail = []
    best = (0, None)
    for r in od:
        b = int(rows[r][3])
        if not b * b * r < 4 ** r:
            fail.append(r)
        s = share_up(b, r, 5)
        if s > best[0]:
            best = (s, r)
        assert int(rows[r][7]) <= b <= 2 ** r      # os <= b
        assert int(rows[r][2]) <= b                 # NU <= b
    print(name, 'odd 19..199: sizes', len(od), 'failing b^2*r<4^r:', fail, 'largest share', fmt(best[0], 5), 'at', best[1])
    res[name] = rows

# the two files agree at 18..25 and in NU at every odd size
c, s = res['circ'], res['star']
print('circ and star: same b at 18..25:', all(c[r][3] == s[r][3] for r in range(18, 26)),
      '| same NU at every odd size:', all(c[r][2] == s[r][2] for r in range(19, 200, 2)),
      '| X_circ > X_star at every even 26..200:', all(int(c[m][3]) > int(s[m][3]) for m in range(26, 201, 2)))
# the row (r-2,1,1): b(r) = NU(r) + Z(r-1) + NP(r-1) at odd r (a sentence of T200), where does it hold
for name in ('circ', 'star'):
    rows = res[name]
    holds = [r for r in range(19, 200, 2) if int(rows[r][3]) == int(rows[r][2]) + comb(r - 1, (r - 1) // 2) + int(rows[r - 1][2])]
    print(name, 'b(r) = NU(r)+Z(r-1)+NP(r-1) holds at', len(holds), 'odd sizes of 91; not at', [r for r in range(19, 200, 2) if r not in holds])

# sa's table
sa = {}
hdr = None
for ln in open(SANP, encoding='utf-8'):
    f = ln.rstrip('\n').split('\t')
    if f[0] == 'm':
        hdr = f
        continue
    sa[int(f[0])] = f
assert hdr[1] == 'NP*(m)' and hdr[18].startswith('NP°'), (hdr[1], hdr[18])
print('sa header col 2:', hdr[1], '| col 19:', hdr[18], '| sizes in sa file:', min(sa), 'to', max(sa), len(sa))
dc = [m for m in range(26, 201, 2) if c[m][2] != sa[m][18]]
ds = [m for m in range(26, 201, 2) if s[m][2] != sa[m][1]]
print('NP column of circ against sa col 19 at 88 sizes: differing at', dc)
print('NP column of star against sa col 2  at 88 sizes: differing at', ds)
print('NP° >= NP* at every even 26..200:', all(int(sa[m][18]) >= int(sa[m][1]) for m in range(26, 201, 2)),
      '| all even numbers:', all(int(sa[m][18]) % 2 == 0 and int(sa[m][1]) % 2 == 0 for m in range(26, 201, 2)))

# the numbers of T24's "Given": typed by me from the joining text's quotation, cut from T24's final text, and the line of inputs200.out
typed = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]
t24 = open(T24, encoding='utf-8').read().replace('\n', ' ')
hits = [mm for mm in re.finditer(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', t24)]
print('T24 final: places of the list "**b(r)** = … for r = 1, …, 23":', len(hits))
cut = [int(x) for x in hits[0].group(1).split(',')]
inp = open(INP, encoding='utf-8').read()
mm = re.search(r'^T24 Given b (\{.*\})$', inp, re.M)
d = eval(mm.group(1))
lst = [d[i] for i in range(1, 24)]
print('typed == cut from T24:', typed == cut, '| cut from T24 == inputs200.out line:', cut == lst, '| length', len(cut))
mm = re.search(r'^NP (\{.*\})$', inp, re.M); NPg = eval(mm.group(1))
mm = re.search(r'^NU (\{.*\})$', inp, re.M); NUg = eval(mm.group(1))
print('file NP(18..24) == inputs NP:', all(int(c[m][2]) == NPg[m] for m in (18, 20, 22, 24)),
      '| file NU(19,21,23) == inputs NU:', all(int(c[r][2]) == NUg[r] for r in (19, 21, 23)))
mm = re.search(r'^R U \((\{.*?\})', inp, re.M); RU = eval(mm.group(1))
print('file NU(25..39) == inputs "R U":', all(int(c[r][2]) == RU[r] for r in range(25, 40, 2)))
b = {i: typed[i - 1] for i in range(1, 18)}
fail = [m for m in range(1, 18) if not b[m] * b[m] * m < 4 ** m]
print('m <= 17: failing b^2*m<4^m:', fail)
sh = {m: share_up(b[m], m, 5) for m in range(1, 18)}
print('m <= 17 shares (rounded up):', ', '.join('%d: %s' % (m, fmt(sh[m], 5)) for m in range(1, 18)))
be = max((sh[m], m) for m in range(2, 17, 2)); bo = max((sh[m], m) for m in range(1, 18, 2))
print('largest share even m<=16:', fmt(be[0], 5), 'at', be[1], '| odd m<=17:', fmt(bo[0], 5), 'at', bo[1])
print('b(m) >= Z(m) at even m <= 16:', all(b[m] >= comb(m, m // 2) for m in range(2, 17, 2)),
      '| b(m) - Z(m):', [b[m] - comb(m, m // 2) for m in range(2, 17, 2)])
# the table's bounds against the values that T24's "Given" has for 18..23 (not taken by T200): bound >= value?
print('table b(18..23) >= T24 Given b(18..23):', [(r, int(c[r][3]), typed[r - 1], int(c[r][3]) >= typed[r - 1]) for r in range(18, 24)])
# b(m) >= Z(m): the table against the lower side
print('least X°(m)/Z(m) over even 26..200 (rounded down, 4 places):',
      min((int(c[m][3]) * 10000 // comb(m, m // 2), m) for m in range(26, 201, 2)),
      'largest:', max((int(c[m][3]) * 10000 // comb(m, m // 2), m) for m in range(26, 201, 2)))

# above 200
PI_LO = Fr(31415926535, 10 ** 10)
PI_HI = Fr(31415926536, 10 ** 10)
print('(25/16)*(2/pi) < 0.997356^2 with pi > 3.1415926535:', Fr(25, 16) * 2 / PI_LO < Fr(997356, 10 ** 6) ** 2,
      '| with 0.99736:', Fr(25, 16) * 2 / PI_LO < Fr(99736, 10 ** 5) ** 2,
      '| 0.997355^2 < (25/16)*(2/pi) with pi < 3.1415926536 (so 0.997356 is the rounding up):', Fr(997355, 10 ** 6) ** 2 < Fr(25, 16) * 2 / PI_HI,
      '| 0.997356 < 1:', True)
print('(9/16)*(2/pi) < 0.598414^2:', Fr(9, 16) * 2 / PI_LO < Fr(598414, 10 ** 6) ** 2,
      '| 0.598413^2 < (9/16)*(2/pi):', Fr(598413, 10 ** 6) ** 2 < Fr(9, 16) * 2 / PI_HI)
TOP = 20000
Z = comb(202, 101)
fail5 = []; failw = []; prev = None; notrising = []
at = {}
m = 202
p4 = 4 ** 202
while m <= TOP:
    # (5/4) c_m sqrt(m) < 1  <=>  25 Z^2 m < 16 4^m
    if not 25 * Z * Z * m < 16 * p4:
        fail5.append(m)
    # c_m^2 m < 2/pi, by c_m^2*m*PI_HI < 2
    if not Z * Z * m * PI_HI.numerator < 2 * p4 * PI_HI.denominator:
        failw.append(m)
    # rising: c_m^2 m < c_(m+2)^2 (m+2)
    if m in (202, 4000, 20000):
        at[m] = share_up(5 * Z, m, 6)   # 5Z*sqrt(m)/2^m /4
    Z2 = Z * (m + 1) * (m + 2) // ((m // 2 + 1) ** 2)
    assert Z2 * ((m // 2 + 1) ** 2) == Z * (m + 1) * (m + 2)
    if not Z * Z * m * 16 < Z2 * Z2 * (m + 2):
        notrising.append(m)
    Z = Z2; p4 *= 16; m += 2
print('even 202..%d: sizes %d; failing 25*Z^2*m < 16*4^m: %s; failing c_m^2*m < 2/pi (pi<3.1415926536): %s; share not rising at: %s' % (TOP, (TOP - 202) // 2 + 1, fail5, failw, notrising))
print('  (5/4)*c_m*sqrt(m) rounded up to 6 places: ', {k: '%.6f' % (v / 4 / 10 ** 6) for k, v in at.items()}, ' raw (4x, 6 places up):', at)
# exact 6-place rounding up of (5/4) c_m sqrt m: least s with s/10^6 >= 5 Z sqrt(m) / (4*2^m)
def up6(numer_coef, denom_coef, M, m):
    # least s with (s/10^6)^2 * denom_coef^2 * 4^m >= numer_coef^2 * M^2 * m
    num = numer_coef ** 2 * M * M * m * 10 ** 12
    den = denom_coef ** 2 * 4 ** m
    q = -(-num // den)
    s = isqrt(q)
    if s * s < q:
        s += 1
    return s
for mm_ in (202, 4000, 20000):
    print('  (5/4)c_m sqrt m at', mm_, '=', fmt(up6(5, 4, comb(mm_, mm_ // 2), mm_), 6), '(rounded up)')
fail3 = []; failw = []; notrising = []
for r in range(201, TOP, 2):
    pass
r = 201; M = comb(201, 100); p4 = 4 ** 201
cnt = 0
while r <= TOP + 1:
    cnt += 1
    if not 9 * M * M * r < 16 * p4:
        fail3.append(r)
    if not M * M * r * PI_HI.numerator < 2 * p4 * PI_HI.denominator:
        failw.append(r)
    # M(r+2) = M(r) * (r+1)(r+2) / (((r+1)/2) * ((r+3)/2))   [M(r) = C(r,(r-1)/2)]
    k = (r - 1) // 2
    M2 = M * (r + 1) * (r + 2) // ((k + 1) * (r + 1 - k))
    assert M2 * ((k + 1) * (r + 1 - k)) == M * (r + 1) * (r + 2)
    if not M * M * r * 16 < M2 * M2 * (r + 2):
        notrising.append(r)
    M = M2; p4 *= 16; r += 2
assert M == comb(r, (r - 1) // 2)
print('odd 201..%d: sizes %d; failing 9*M^2*r < 16*4^r: %s; failing c_r^2*r < 2/pi: %s; share not rising at: %s' % (TOP + 1, cnt, fail3, failw, notrising))
for rr in (201, 3999, 20001):
    print('  (3/4)c_r sqrt r at', rr, '=', fmt(up6(3, 4, comb(rr, rr // 2), rr), 6), '(rounded up)')
# L1's Statement 2 (b) at small sizes, both sides, with the rational bounds of pi
bad = []
for m_ in range(1, 2001):
    Mm = comb(m_, m_ // 2)
    c2 = Fr(Mm * Mm, 4 ** m_)
    if m_ % 2 == 0:
        lo, hi = Fr(2) / (PI_LO * (m_ + 1)), Fr(2) / (PI_HI * m_)
    else:
        lo, hi = Fr(2) / (PI_LO * (m_ + 2)), Fr(2) / (PI_HI * (m_ + 1))
    if not (lo < c2 < hi):
        bad.append(m_)
print('L1 2(b) both sides at m = 1..2000 (with pi between 3.1415926535 and 3.1415926536): failing at', bad[:10], 'count', len(bad))
print('RESULT: eb_arith done')
