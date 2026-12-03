# Referee ta, run 4: the lists "raised alone", (D4), the constant in J's form, other readings (point 5).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *

Uv = {m: U_of(m)[0] for m in range(25, 42, 2)}
EV = list(range(26, 39, 2))
OD = list(range(25, 38, 2))
S0, R0 = rtab.run('smaller', {}, 38, Uvals=Uv, keep=True)
X0 = [R0[m]['X'] for m in EV]
b0 = [R0[r]['b'] for r in OD]
o0 = [R0[r]['os'] for r in OD]


def state(**kw):
    S, R = rtab.run('smaller', {}, 38, Uvals=Uv, **kw)
    X = [R[m]['X'] for m in EV]
    return X == X0, all(closes(R[m]['X'], m) for m in EV), [m for m in EV if not closes(R[m]['X'], m)]


def raised(name, r, base, top, b24=False):
    out = []
    for idx in (0, 1):
        lo, hi = base, top
        def t(v):
            if b24:
                return state(b24=v)
            return state(over={(name, r): v})
        assert t(lo)[idx], (name, r)
        if t(hi)[idx]:
            out.append('>=%d' % hi)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 4 * 2
            if t(mid)[idx]:
                lo = mid
            else:
                hi = mid
        out.append(lo)
    return out

b, NP, NUo, os_ = read_t24_given()
print('raised alone (steps of two): [last value with no X(m) changed, last value with all seven closing]')
for r in (6, 8, 10, 12, 14, 16, 18, 20, 22):
    print('  b(%d) = %d:' % (r, b[r]), raised('b', r, b[r], 4 * b[r] + 100))
for r in (16, 18, 20, 22, 24):
    print('  NP(%d) = %d:' % (r, NP[r]), raised('NP', r, NP[r], 40 * NP[r] + 100))
print('  b(6) = 24:', state(over={('b', 6): 24}))

# (D4): second and third term for II_ne in the rows of mixed parity
old = rtab.R6pp
def R6pp_d4(S, x, y, z):
    return min(S.NU(x + y) * M(z), S.NU(x + z) * M(y)) + min(S.P(y + z) * 2 ** x, S.NU(x + y) * 2 ** z, S.NU(x + z) * 2 ** y)
rtab.R6pp = R6pp_d4
S, R = rtab.run('smaller', {}, 38, Uvals=Uv, keep=True)
rtab.R6pp = old
print('(D4) added: X same', [R[m]['X'] for m in EV] == X0, 'b same', [R[r]['b'] for r in OD] == b0, 'os same', [R[r]['os'] for r in OD] == o0,
      '; rows changed:', sum(1 for m in range(25, 39) for q, q0 in zip(R[m]['rows'], R0[m]['rows']) if q['num'] != q0['num']))

# the constant in J's form
for c in (51543, 51544):
    S, R = rtab.run('smaller', {}, 38, Uvals=Uv, npfun=lambda m: 2 * ((c * 2 ** (m - 1)) // 10 ** 7))
    print('NP(m) = 2*floor(0.00%d * 2^(m-1)): close' % c, [closes(R[m]['X'], m) for m in EV])

# other reading: even rows (a, c, 1) also under (R6), (R6'') with z = 1 (Statement 4's (R6) names no least size)
olde = rtab.even_row
def even_row2(S, sp, opt):
    q = olde(S, sp, opt)
    if q['kind'] == 'R5':
        a, c, one = sp
        x, y = (a, c) if a % 2 == 0 else (c, a)
        v, by = rtab.II_mixed(S, x, y, 1, opt)
        if v < q['II']:
            q['num'] -= q['II'] - v
            q['II'] = v
            q['by'] = by + ' beside R5'
    return q
rtab.even_row = even_row2
S, R = rtab.run('smaller', {}, 38, Uvals=Uv, keep=True)
rtab.even_row = olde
print('even rows (a,c,1) with (R6), (R6") beside (R5): X same', [R[m]['X'] for m in EV] == X0,
      '; rows smaller:', sum(1 for m in EV for q, q0 in zip(R[m]['rows'], R0[m]['rows']) if q['num'] < q0['num']))

# os(23) and what it takes; os(21) needed
Sb = base_store('smaller')
print('os below 25 (smaller for each size):', sorted(Sb.os.items()))
print('rule numbers for os, with O7, 3..23:', sorted(Sb.ruleos.items()))
print('largest rows by the rule 3..23:', sorted(Sb.rulerow.items()))
print('os(23) row (18,5): NU(23) + b(18)*b(5) =', NUo[23] + b[18] * b[5], '; (21,2) with os(21) =', Sb.os[21], ':', NUo[23] + b[2] * Sb.os[21], '; os(21) at most', (701110 - NUo[23]) // 2, 'for 701110')
# the 23-row of twenty-six
Sx = base_store('smaller')
Sx.NP[26] = jnp(26)
print('PP(23,3) with os(23) = 701110:', PP(Sx, 23, 3), '; with 737202:', end=' ')
Sx.os[23] = 737202
print(PP(Sx, 23, 3), '; with b(23):', end=' ')
Sx.os[23] = b[23]
print(PP(Sx, 23, 3))
