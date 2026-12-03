# Referee ta, second look, run 3: the remarks about (I), each formed again.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *
from rtab2 import run_I, Ucache

EV = list(range(26, 39, 2))
S0, R0 = run_I(18, 38)
X0 = [R0[m]['X'] for m in EV]


def cl(R):
    return [closes(R[m]['X'], m) for m in EV]


def sh(R):
    return [fmt5(share_up(R[m]['X'], m)) for m in EV]


# ---- the factor on J's numbers in (I)
def lamrun(lam):
    S, R = run_I(18, 38, npfun=lambda m: 2 * ((jnp(m) * lam) // (2 * 10 ** 6)))
    return cl(R)
print('(I) factor 1.045074:', lamrun(1045074), '; 1.045075:', lamrun(1045075))
lo, hi = 1000000, 2000000
while hi - lo > 1:
    mid = (lo + hi) // 2
    if all(lamrun(mid)):
        lo = mid
    else:
        hi = mid
print('(I) largest factor in millionths with all seven closing:', lo, '; fails at', hi, 'sizes', [m for m, c in zip(EV, lamrun(hi)) if not c])
# ---- the constant in J's form in (I)
D = 10 ** 12
def crun(c):
    S, R = run_I(18, 38, npfun=lambda m: 2 * ((c * 2 ** (m - 1)) // D))
    return cl(R)
lo, hi = 4635500000, 6000000000
assert all(crun(lo)) and not all(crun(hi))
while hi - lo > 1:
    mid = (lo + hi) // 2
    if all(crun(mid)):
        lo = mid
    else:
        hi = mid
print('(I) largest c (units of 10^-12) in J form with all seven closing:', lo, '; first failing', hi, 'sizes', [m for m, c in zip(EV, crun(hi)) if not c])
# (II) again, for the sentence of part 0 item 6
def crun2(c):
    S, R = rtab.run('smaller', {}, 38, Uvals={m: Ucache(m) for m in range(25, 42, 2)}, npfun=lambda m: 2 * ((c * 2 ** (m - 1)) // D))
    return [closes(R[m]['X'], m) for m in EV], [largestX(m) - R[m]['X'] for m in EV], S.NP[26]
print('(II) c = 0.0051542:', crun2(5154200000), '; c = 0.0051543:', crun2(5154300000))

# ---- the starts
for st in (18, 16, 14, 12, 10, 8):
    S, R = run_I(st, 38)
    print('start at', st, ': shares', sh(R), 'fail', [m for m, c in zip(EV, cl(R)) if not c], '; b(16), b(17) =', S.b[16], S.b[17], '; given b up to', st - 1,
          '; os below the start', [(r, S.os[r]) for r in range(3, st, 2)])

# ---- Remark N
S, R = run_I(18, 38, nu_U_from=5)
print('U(r) for every odd r from 5 to 23 in the place of NU(r): X same', [R[m]['X'] for m in EV] == X0, '; U(5..23) =', [S.NUo[r] for r in range(5, 24, 2)],
      '; b odd', [(r, R[r]['b']) for r in range(19, 38, 2) if R[r]['b'] != R0[r]['b']], '; os', [(r, R[r]['os']) for r in range(19, 38, 2) if R[r]['os'] != R0[r]['os']],
      '; X(18..24)', [(m, R[m]['X']) for m in range(18, 25, 2) if R[m]['X'] != R0[m]['X']])
S, R = run_I(18, 38, np_J_from=18)
print('J formula for NP(18..24):', [S.NP[r] for r in (18, 20, 22, 24)], 'shares', sh(R), 'fail', [m for m, c in zip(EV, cl(R)) if not c])
for r in (18, 20, 22, 24):
    S, R = run_I(18, 38, over={('NP', r): jnp(r)})
    print('   J formula for NP(%d) alone (%d): fail' % (r, jnp(r)), [m for m, c in zip(EV, cl(R)) if not c], 'shares', sh(R))
print('J formula at 16:', jnp(16))
S, R = run_I(18, 38, over={('NP', 16): jnp(16)})
print('   J formula for NP(16) alone: fail', [m for m, c in zip(EV, cl(R)) if not c])
b, NP, NUo, os_ = read_t24_given()
def raised(name, r, base, top):
    out = []
    for idx in (0, 1):
        def t(v):
            S, R = run_I(18, 38, over={(name, r): v})
            return ([R[m]['X'] for m in EV] == X0, all(cl(R)))[idx]
        lo, hi = base, top
        assert t(lo)
        if t(hi):
            out.append('>=%d' % hi)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 4 * 2
            if t(mid):
                lo = mid
            else:
                hi = mid
        out.append(lo)
    return out
print('raised alone in (I), steps of two: [last value with no X(m) changed, last value with all seven closing]')
for r in (16, 18, 20, 22, 24):
    print('   NP(%d) = %d:' % (r, NP[r]), raised('NP', r, NP[r], 40 * NP[r] + 100))
for r in (15, 17, 19, 21, 23):
    print('   NU(%d) = %d:' % (r, NUo[r]), raised('NU', r, NUo[r], 40 * NUo[r] + 100))
