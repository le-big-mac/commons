# famlim.py : the limits (m -> infinity) of the heavy rows, family by family, and their fixed points.
# A family is the pair (y, z) of the small classes of a row (m - y - z, y, z); the large class has the excess o,
# N' <= nu*C everywhere near m, NU <= u*M for the odd sizes near m (u = 0.190109 = the limit of R's U(r)/M(r), ulimit.out).
# In units of C(m, m/2), as m -> infinity (every ratio c_(m-t)/c_m -> 1, 2^x/C -> infinity):
#   three even classes:   nu + e0 + (b_y b_z (1+o) - Z_y Z_z)/2^(y+z) + S'(nu)
#       e0 = (Z(y+z) - Z(y)Z(z))/2^(y+z);  S' from (R4), (R4'), rule D with the terms that stay bounded
#   one even (large) and two odd classes:  nu + k*u + (PP(y,z) + o*b_y*b_z)/2^(y+z),
#       k = min(1, (M(z)+NP(y+z)/2)/2^z, (M(y)+NP(y+z)/2)/2^y)        ((R6); (R6'') grows like sqrt(m) there)
#   two classes (m - c, c): c even: nu + (b_c (1+o) - Z_c)/2^c;  c odd: nu + (w (b_c + os_c) + v (b_c - os_c))/2^(c+1)
# The fixed point of a family: the o with row(o) = o.  Small classes: the numbers of the table (state-MODE.pkl).
import sys, pickle
import tailtab as tt
import __main__
__main__.Tab = tt.Tab

mode = sys.argv[1]
UINF = float(sys.argv[2]) if len(sys.argv) > 2 else 0.190109
with open('state-%s.pkl' % mode, 'rb') as fh:
    T, _ = pickle.load(fh)
ROOM = (3.141592653589793 / 2) ** 0.5 - 1
YH = 64


def three_even(y, z, nu):
    t = y + z
    e0 = (tt.Z(t) - tt.Z(y) * tt.Z(z)) / 2 ** t
    beta = T.b[y] * T.b[z] / 2 ** t
    cc = tt.Z(y) * tt.Z(z) / 2 ** t
    npt = T.NP[t] / 2 ** t
    cy, cz = tt.M(y) / 2 ** y, tt.M(z) / 2 ** z
    uX = nu * min(cy, cz)
    tY = nu * T.NP[t] / 2 ** (z + 1)
    tZ = nu * T.NP[t] / 2 ** (y + 1)
    uY = min(tY, nu * cz, npt)
    uZ = min(tZ, nu * cy, npt)
    s = min(uX + uY + uZ + min(tY, tZ), tY + uX + uZ, tZ + uX + uY, uX + uY + uZ + nu)
    a = nu + e0 + beta - cc + s
    return a, beta


def even_two_odd(y, z, nu, u):
    t = y + z
    k = min(1.0, (tt.M(z) + T.NP[t] // 2) / 2 ** z, (tt.M(y) + T.NP[t] // 2) / 2 ** y)
    return nu + k * u + T.PP(y, z) / 2 ** t, T.b[y] * T.b[z] / 2 ** t, k


def table(nu, u, show=8):
    fams = []
    for z in range(2, YH // 2 + 1):
        for y in range(z, YH - z + 1):
            if y % 2 == 0 and z % 2 == 0:
                a, beta = three_even(y, z, nu)
                fams.append((a / (1 - beta), 'three even', (y, z), a, beta))
            elif y % 2 == 1 and z % 2 == 1 and z >= 3:
                a, beta, k = even_two_odd(y, z, nu, u)
                fams.append((a / (1 - beta), 'even, two odd (k=%.3f)' % k, (y, z), a, beta))
    fams.sort(reverse=True)
    return fams[:show]


print('room for the excess in the limit: sqrt(pi/2) - 1 = %.6f; u = %.6f; small classes from the table of mode %s' % (ROOM, UINF, mode))
for nu in (0.0117, 0.02, 0.025, 0.031934, 0.032088, 0.03281, 0.0336, 0.035):
    top = table(nu, UINF)
    print('nu = %.6f: largest fixed point %.5f (room left %.5f, share (1+o)/sqrt(pi/2) = %.5f)' % (
        nu, top[0][0], ROOM - top[0][0], (1 + top[0][0]) / (1 + ROOM)))
    print('    ' + '; '.join('%s %s %.5f' % (f[2], f[1], f[0]) for f in top))
    te = [f for f in table(nu, UINF, 10 ** 6) if f[1] == 'three even'][:4]
    print('    three even classes alone: ' + '; '.join('%s %.5f (row = %.5f + %.5f*o)' % (f[2], f[0], f[3], f[4]) for f in te))
# the critical family in closed form
a, beta, k = even_two_odd(11, 11, 0.0, UINF)
print('RESULT family (11,11): row -> nu + %.0f*u + %.7f + %.7f*o  (PP(11,11) = %d, b(11) = %d, os(11) = %d, 2^22 = %d)' % (
    k, a - k * UINF, beta, T.PP(11, 11), T.b[11], T.os[11], 2 ** 22))
numax = ROOM * (1 - beta) - (a)
print('RESULT in the limit the family (11,11) closes iff nu + u < %.6f, that is nu < %.6f at u = %.6f' % (
    ROOM * (1 - beta) - (a - k * UINF), numax, UINF))
lo, hi = 0.0, 0.1
for _ in range(60):
    mid = (lo + hi) / 2
    if table(mid, UINF, 1)[0][0] < ROOM:
        lo = mid
    else:
        hi = mid
print('RESULT largest nu with every fixed point (y + z <= %d) below the room: %.6f' % (YH, lo))
for nu in (0.03281, 0.031934):
    lo, hi = 0.0, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        if table(nu, mid, 1)[0][0] < ROOM:
            lo = mid
        else:
            hi = mid
    print('RESULT at nu = %.6f the largest u (limit share of NU at odd sizes) with every fixed point below the room: %.6f' % (nu, lo))
