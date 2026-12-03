# heavy.py : the heavy rows (one large class, the others together at most YH elements) at a large size m, in exact integers,
# with the rule functions of tailtab.py.  The small classes take the numbers of the table (state-MODE.pkl, sizes <= 200);
# every size near m takes:  O = o*Z, b = w*M, os = wos*M, NP = nu*Z, NU = u(r)*M  (integer parts, even),
# where u(r) is R's U(r)/M(r) from the weights by kappa+ (ulimit.py's way) or a constant.
# mode "self": o, w, wos are iterated to the values that the heavy rows at m (even) and m-1 (odd) return themselves
#              (quasi-stationary: the neighbouring sizes are given the same shares);  this is the shape of the table far out.
# mode "hyp":  o, w, wos are the constants given; the step holds at m if the rows return at most these.
# usage: heavy.py MODE YH nu U_CONST_OR_w self|hyp [U W WOS] -- m1 m2 ...
import sys, pickle, functools
print = functools.partial(print, flush=True)
from fractions import Fraction
from math import comb, lgamma, log, exp, sqrt, pi
import tailtab as tt
import __main__
__main__.Tab = tt.Tab

args = sys.argv[1:]
sep = args.index('--')
mode, YH, nu, uarg, kind = args[0], int(args[1]), Fraction(args[2]), args[3], args[4]
hyp = [Fraction(t) for t in args[5:sep]]
ms = [int(t) for t in args[sep + 1:]]
with open('state-%s.pkl' % mode, 'rb') as fh:
    T, _ = pickle.load(fh)

# weights of the patterns prime to 3 by kappa+ (as in ulimit.py)
KMAX = 300
ps = [p for p in tt.primes_upto(KMAX + 2) if p >= 5]
wt = {}
for qi, q in enumerate(ps):
    prev = 0
    s = 0
    while s + q - 1 <= KMAX:
        A = 1 + s // (q - 1)
        for p in ps[:qi]:
            A *= 2 + s // (p - 1)
        G = A - prev
        prev = A
        single = 1 if s % (q - 1) == 0 else 0
        if single:
            wt[s + q - 1] = wt.get(s + q - 1, 0) + 1
        if G - single and s + q <= KMAX:
            wt[s + q] = wt.get(s + q, 0) + G - single
        s += 1


def lc(r):          # log of c_r = M(r)/2^r
    if r < 1:
        return log(0.5)
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * log(2)


def u_of(r):        # U(r)/M(r) for odd r (need(e) <= r not imposed: an upper bound; equal to 1e-7 for r >= 101, see ulimit.out)
    if uarg != 'w':
        return Fraction(uarg)
    l0 = lc(r)
    v = sum(wt[k] * 2.0 ** (1 - k) * exp(lc(r - 2 * k + 2) - l0) for k in wt)
    return Fraction(v + 1e-9).limit_denominator(10 ** 12)


class HTab(tt.Tab):
    def mid(self, x):
        c = self._mid.get(x)
        if c is None:
            k0 = (x + 1) // 2
            v = comb(x, k0)
            c = [v]
            for j in range(1, YH + 2):
                v = v * (x - k0 - j + 1) // (k0 + j)
                c.append(v)
            self._mid[x] = c
        return c

    def E_even(self, x, y, z):
        cx, cy, cz = self.mid(x), tt.row_of(y), tt.row_of(z)
        return 2 * sum(cx[j] * cy[y // 2 + j] * cz[z // 2 + j] for j in range(1, z // 2 + 1))

    def E_odd(self, x, y, z, skip1=False):
        cx, cy, cz = self.mid(x), tt.row_of(y), tt.row_of(z)
        return 2 * sum(cx[j] * cy[(y + 1) // 2 + j] * cz[(z + 1) // 2 + j] for j in range(1 if skip1 else 0, (z - 1) // 2 + 1))


def fl(fr, x):
    v = fr.numerator * x // fr.denominator
    return v - v % 2


def build(m, o, w, wos):
    H = HTab()
    H._mid = {}
    for r in range(0, 201):
        for src, dst in ((T.b, H.b), (T.NP, H.NP), (T.NUo, H.NUo), (T.os, H.os)):
            if r in src:
                dst[r] = src[r]
    for r in range(m - YH - 2, m + 1):
        if r % 2 == 0:
            H.b[r] = tt.Z(r) + fl(o, tt.Z(r))
            H.NP[r] = fl(nu, tt.Z(r))
        else:
            H.b[r] = fl(w, tt.M(r))
            H.os[r] = fl(wos, tt.M(r))
            H.NUo[r] = fl(u_of(r), tt.M(r))
    return H


def even_heavy(H, m):
    b = H.b
    yield (m,), 'one', 0
    for c in range(2, YH + 1):
        a = m - c
        if c % 2 == 0:
            yield (a, c), '2even', b[a] * b[c] - tt.Z(a) * tt.Z(c)
        else:
            yield (a, c), '2odd', H.PP(a, c)
    for z in range(1, YH // 2 + 1):
        for y in range(z, YH - z + 1):
            x = m - y - z
            odd = [t for t in (x, y, z) if t % 2]
            if not odd:
                s, by = H.Sprime(x, y, z)
                yield (x, y, z), '3even', H.E_even(x, y, z) + s + b[x] * b[y] * b[z] - tt.Z(x) * tt.Z(y) * tt.Z(z)
            elif z == 1:
                yield (x, y, z), 'ac1', H.R5(x, y)
            else:
                ev = [t for t in (x, y, z) if t % 2 == 0][0]
                yy, zz = odd
                ii, by = H.R6(ev, yy, zz)
                yield (x, y, z), 'e2odd', ii + tt.Z(ev) * H.PP(yy, zz) + H.O(ev) * b[yy] * b[zz]


def odd_heavy(H, m):
    b = H.b
    yield (m,), 'one', 0, 0
    for c in range(2, YH + 1):
        a = m - c
        v = b[a] * b[c]
        w = v
        od, ev = (a, c) if a % 2 else (c, a)
        if ev in (2, 4):
            w = b[ev] * H.os[od]
        yield (a, c), 'two', v, w
    for z in range(1, YH // 2 + 1):
        for y in range(z, YH - z + 1):
            x = m - y - z
            odd = [t for t in (x, y, z) if t % 2]
            if len(odd) == 3:
                s, _ = H.Sprime(x, y, z)
                if z == 1:
                    r5 = H.R5(x, y)
                    v = min(r5, H.E_odd(x, y, z) + s)
                    yield (x, y, z), 'ooo1', v, min(s, r5 - 2 * tt.M(x) * tt.M(y))
                else:
                    iii = b[x] * b[y] * b[z]
                    yield (x, y, z), 'ooo', H.E_odd(x, y, z) + s + iii, H.E_odd(x, y, z, True) + s + iii
            else:
                od = odd[0]
                yy, zz = [t for t in (x, y, z) if t % 2 == 0]
                ii, _ = H.R6(od, yy, zz)
                v = ii + b[x] * b[y] * b[z]
                if z == 1:
                    v = min(v, H.R5(x, y))
                yield (x, y, z), 'eeo', v, v


def rows_at(m, o, w, wos):
    """m even: the heavy rows at m and at m - 1, all neighbouring sizes at the shares (o, w, wos)."""
    H = build(m, o, w, wos)
    Zm = tt.Z(m)
    ev = sorted(((Fraction(H.NP[m] + v, Zm), sp, kd) for sp, kd, v in even_heavy(H, m)), reverse=True)
    Mm = tt.M(m - 1)
    u = H.NUo[m - 1]
    od = [(Fraction(u + v, Mm), Fraction(u + ww, Mm), sp) for sp, kd, v, ww in odd_heavy(H, m - 1)]
    return ev, max(od), max(od, key=lambda t: t[1])


print('# table %s (sizes <= 200), YH = %d, nu = %s, u = %s, %s %s' % (mode, YH, nu, uarg, kind, [str(h) for h in hyp]))
for m in ms:
    room = exp(-lc(m)) / sqrt(m) - 1
    if kind == 'self':
        o, w, wos = Fraction(24, 100), Fraction(72, 100), Fraction(52, 100)
        for it in range(5):
            ev, bw, bo = rows_at(m, o, w, wos)
            o2, w2, wos2 = ev[0][0], bw[0], bo[1]
            if abs(o2 - o) < Fraction(1, 10 ** 7) and abs(w2 - w) < Fraction(1, 10 ** 7):
                break
            o, w, wos = o2.limit_denominator(10 ** 9), w2.limit_denominator(10 ** 9), wos2.limit_denominator(10 ** 9)
        print('m = %d: self-consistent excess o = %.5f at %s; room %.5f; share (1+o)/(1+room) = %.5f; u(m-1) = %.5f; b/M = %.5f at %s; os/M = %.5f at %s' % (
            m, float(ev[0][0]), ev[0][1], room, (1 + float(ev[0][0])) / (1 + room), float(u_of(m - 1)), float(bw[0]), bw[2], float(bo[1]), bo[2]))
    else:
        o, w, wos = hyp
        ev, bw, bo = rows_at(m, o, w, wos)
        ok = ev[0][0] <= o and bw[0] <= w and bo[1] <= wos
        print('m = %d: largest heavy row %.5f at %s (hypothesis %.5f; room %.5f) %s; b/M %.5f at %s; os/M %.5f at %s' % (
            m, float(ev[0][0]), ev[0][1], float(o), room, 'ok' if ok else 'NO', float(bw[0]), bw[2], float(bo[1]), bo[2]))
    seen = set()
    top = []
    for v, sp, kd in ev:
        if sp[1:] not in seen:
            seen.add(sp[1:])
            top.append('%s %.5f' % (sp[1:], float(v)))
        if len(top) == 8:
            break
    print('    largest families (the small classes): ' + '; '.join(top))
