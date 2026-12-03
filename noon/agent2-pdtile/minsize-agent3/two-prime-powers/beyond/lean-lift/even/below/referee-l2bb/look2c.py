# look2c.py -- second look: referee l2ba's estimate for the rows (a, c, 1) with odd a, c; the three rooms;
# the pairs of odd classes; the list b(1..17); the family of the old sentence in the limit
import hashlib, re, ast
from reflib import *
load_table()
# 1. the largest NP(r)/Z(r) over the even sizes
big = max((Fr(NP(r), Z(r)), r) for r in range(2, 201, 2))
print('largest NP(r)/Z(r), even r <= 200:', dec_up(big[0]), 'at', big[1], '; above 200 the constant', NU_BAR)
kap = Fr(23338, 10**6)
assert big[0] <= kap and NU_BAR <= kap
# 2. every row (a, c, 1), a >= c >= 1 odd, of every odd m from 201 to 601
cnt = 0; worst = (Fr(0), None); worst_hand = Fr(0); over = 0
for m in range(201, 602, 2):
    Mm = M(m)
    assert 2 * m * Z(m - 1) == (m + 1) * Mm          # Z(m-1) = ((m+1)/(2m)) M(m)
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        assert a % 2 == 1 and a >= c
        cnt += 1
        sp = Sprime(a, c, 1)                          # the bound for S' of (O3) = (D3) with (R4), (R4')
        hand = 4 * NP(m - 1) + NP(a + 1) * M(c)       # the referee's first bound
        assert sp <= hand, (m, a, c)
        assert Fr(hand, Mm) <= kap * (3 + Fr(2, m)), (m, a, c)      # the referee's second bound
        assert E_sum(a, c, 1, 3) == 0 and b(1) == 0   # the (O3) form of (O6) is NU(m) + S' here
        v = Fr(NU(m) + sp, Mm)
        assert v < Fr(27, 100)
        if 20 * (NU(m) + sp) > 11 * Mm:
            over += 1
        if v > worst[0]:
            worst = (v, (m, a, c, 1))
        worst_hand = max(worst_hand, Fr(NU(m) + hand, Mm))
print('rows (a, c, 1), a, c odd, odd m from 201 to 601:', cnt, '; above 11/20:', over, '; largest NU + S\' :', dec_up(worst[0]), 'at', worst[1])
print('largest NU(m) + 4 NP(m-1) + NP(a+1) M(c), in units:', dec_up(worst_hand), '; ubar(201) + 0.023338*(3 + 2/201) =', dec_up(ub(201) + kap * (3 + Fr(2, 201))))
# 3. the three rooms, rounded down
PI = Fr(314159, 100000)
ths, ws, vs = Fr(5, 4), Fr(4, 5), Fr(os_(25), M(25))
K3 = (ws * ws + 2 * ws * vs - vs * vs) / 2 + (ths - 1) * ws * ws
r2019 = sqrt_up(Fr(20, 19))
f2a = NU_BAR + ub(571) * r2019 + K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019
iii2b = K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
f2b = NU_BAR + ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + NU_BAR * r2019 + iii2b
f2b_old = NU_BAR + ub(1919) * r2019 + iii2b
def dec_down(q, places=6):
    q = Fr(q); n = (q.numerator * 10 ** places) // q.denominator
    s = '%0*d' % (places + 1, n); return s[:-places] + '.' + s[-places:]
rooms = [dec_down(Fr(1, 4) - v) for v in (f2a, f2b, f2b_old)]
print('rooms rounded down: (f\')2a %s, (f\')2b %s, first form of (f\')2b %s' % tuple(rooms))
assert rooms == ['0.010972', '0.173135', '0.005864']
# 4. the pairs of odd classes of a row that is not heavy: the plan's formula with 1/4 for the even class
def wv(s):
    if s == 'big':
        return WBAR, VBAR
    return Fr(b(s), M(s)), Fr(os_(s), M(s))
def plan(y, z):
    wy, vy = wv(y); wz, vz = wv(z)
    return (wy * wz + wy * vz + vy * wz - vy * vz) / 2 + UBAR * wy * wz
pairs = [('big', 'big')] + [('big', z) for z in range(3, 200, 2)] + [(y, z) for z in range(3, 200, 2) for y in range(max(z, 202 - z), 200, 2)]
vals = sorted(((plan(y, z), (y, z)) for y, z in pairs), reverse=True)
above = [(dec_up(v), p) for v, p in vals if v > Fr(69, 100)]
print('pairs:', len(pairs), '; above 0.69:', len(above), above, '; largest', dec_up(vals[0][0]), '; both above 200:', plan('big', 'big'),
      '; above 0.6849:', sum(1 for v, p in vals if v > Fr(6849, 10000)), '; above K3:', sum(1 for v, p in vals if v > K3))
print('the plan\'s formula with Ubar = 0.2531:', dec_up(Fr(217, 400) + Fr(2531, 10000) * Fr(9, 16)), '; with 1/4:', Fr(217, 400) + Fr(1, 4) * Fr(9, 16))
# 5. b(1..17): the text's list, the line of T200's inputs200.out, its hash
TEXT_B = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]
raw = open('/home/agent3/lean/lift-check/even/below/t200/inputs200.out', 'rb').read()
print('sha256 of t200/inputs200.out:', hashlib.sha256(raw).hexdigest())
mm = re.findall(r'^T24 Given b (\{[^}]*\})$', raw.decode(), re.M); assert len(mm) == 1
d = ast.literal_eval(mm[0])
assert [d[r] for r in range(1, 18)] == TEXT_B and [B_T[r] for r in range(1, 18)] == TEXT_B
print('b(1..17) of the text = the line "T24 Given b" of inputs200.out = my first look\'s list: equal')
# 6. the family that the old sentence named, (m - 202, 191, 11), as m grows (my reading; not a proof)
c202 = Fr(M(202), 2 ** 202); c191 = Fr(M(191), 2 ** 191)
other = c191 + NU_BAR * c202 * 2 ** 10
ii = UA * min(Fr(1), other)
iii = Fr(PP(191, 11) + Fr(1, 4) * O(191) * O(11), 2 ** 202)
print('family (m - 202, 191, 11): II part', dec_up(ii), '(the other order of (R6): factor', dec_up(other), '), III', dec_up(iii), ', sum with nu', dec_up(NU_BAR + ii + iii))
for K, name in ((Fr(69, 100), '0.69'), (K3, 'K3')):
    print('  the old sentence\'s nu + 0.190110 + K c_11 c_191 with K =', name, ':', dec_up(NU_BAR + UA + K * Fr(M(11), 2 ** 11) * c191))
print('6.95/0.8197 =', dec_up(Fr(695, 100) / Fr(8197, 10000), 3))
print('RESULT look2c done')
