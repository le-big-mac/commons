# Referee, second look: (a) the author's rows file against my rows in the reading that its program uses
# (X^B = xi(n) + 0.118569 from 28 on); (b) the new numbers of the text, with more places; (c) what the table uses.
import sys, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-combination')
from fractions import Fraction as Fr
import mytable as M
KP = M.KP
def Rk(r, g=None, U=None):
    return r.t1 + (r.U if U is None else U) + r.zeta * KP + (r.g if g is None else g) * (1 + KP)
rs = M.rows('W1', 'D', 'W2', flat_tail=False)
mine = {str(r.label).replace("'", ''): r for r in rs}
# (a)
pat = re.compile(r'^\s+(\([^)]*\))\s+t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) Phi (\S+)\s+R (\S+)\s+P (\S+)\s*$')
seen = 0; bad = 0; keys = set(); firstbad = None
for line in open('/home/agent3/lean/lift-check/even/kwall/mine/combine_all.rows.out'):
    m = pat.match(line)
    if not m: continue
    seen += 1; r = mine[m.group(1)]; keys.add(m.group(1))
    my = ('%.6f' % float(r.t1), '%.7f' % float(r.U), '%.6f' % float(r.zeta), '%.6f' % float(r.g), '%.6f' % float(r.phi),
          '%.7f' % float(Rk(r)), '%.7f' % float(r.P))
    if my != m.groups()[1:]:
        bad += 1
        if firstbad is None: firstbad = (m.group(1), my, m.groups()[1:])
print('(a) rows of the author\'s file read: %d; different pairs: %d; all my %d rows met: %s; rows with a printed entry that differs from mine: %d %s' % (
    seen, len(keys), len(mine), keys == set(mine), bad, firstbad))
# (b)
d = {r.label: r for r in rs}
for lab in [(6, 6), (6, 10), (10, 10)]:
    r = d[lab]
    print('(b) %-9s with the product bound R(kappa_p) = %s ; with Lemma D %s ; P = %s' % (lab, M.fl(Rk(r, g=r.gp), 9), M.fl(Rk(r), 9), M.fl(r.P, 9)))
r = d[(2, 6)]
print('(b) (2, 6) with U_1*: %s ; with 0.0218474: %s' % (M.fl(Rk(r), 9), M.fl(Rk(r, U=M.UW2), 9)))
six = [r for r in rs if any((not isinstance(x, int)) or x >= 6 for x in r.label)]
w = min(six, key=lambda r: KP - min(Rk(r), r.P))
print('(b) rows with a class of six or more: %d; least room %s at %s' % (len(six), M.fl(KP - min(Rk(w), w.P), 9), w.label))
print('(b) (4/3)(1/8 + 0.0183225) = %s ; U_1* = %s' % (M.fl(Fr(4, 3) * (Fr(1, 8) + Fr(183225, 10**7)), 12), M.fl(M.U1S, 13)))
thr = min((KP - r.t1 - r.zeta * KP - r.g * (1 + KP), 'R', r.label) if True else None for r in rs if r.U != M.U1S and KP - r.phi - M.U2B < KP - r.t1 - r.zeta * KP - r.g * (1 + KP))
# exact: a row with n1+n2 > 8 passes with the constant u iff u <= max(room of R, room of P) + (nothing): u <= max(kp - t1 - zeta kp - g(1+kp), kp - Phi - U2)
lim = min((max(KP - r.t1 - r.zeta * KP - r.g * (1 + KP), KP - r.phi - M.U2B), r.label) for r in rs if r.U != M.U1S)
print('(b) largest constant for u_A (pairs with n1 + n2 > 8) with which every row passes: %s exactly, at %s' % (M.fl(lim[0], 10), lim[1]))
# (c) y: only ten elements get a bound, y* = x* from twelve on
def run(ymap=None, xdrop=()):
    oy = M.ystar; ox = dict(M.XBAR)
    if ymap is not None:
        M.ystar = lambda n, x, yopt: Fr(0) if n <= 8 else (ymap(n, x))
    for n in xdrop: del M.XBAR[n]
    saveXW1 = M.XW1
    def XW1(n, flat_tail):
        if n in (2, 4): return Fr(0)
        if n in (6, 8): return Fr(1, 32)
        if n in M.XBAR: return min(M.XBAR[n], M.XB(n, flat_tail))
        return M.XB(n, flat_tail)
    M.XW1 = XW1
    rr = M.rows('W1', 'D', 'W2', flat_tail=False)
    M.ystar = oy; M.XBAR.clear(); M.XBAR.update(ox); M.XW1 = saveXW1
    return [r.label for r in rr if min(r.t1 + r.U + r.zeta * KP + r.g * (1 + KP), r.P) > KP]
print('(c) y*(10) = 0.04996, y* = x* from twelve elements on: rows failing', run(lambda n, x: Fr(4996, 10**5) if n == 10 else x))
print('(c) y*(10) = 0.04997, y* = 0.014671 from twelve on: rows failing', run(lambda n, x: Fr(4997, 10**5) if n == 10 else min(M.Y0, x)))
print('(c) y* = x* from ten on (no number of Lemma B): rows failing', run(lambda n, x: x))
for n in (10, 12, 14, 16, 18):
    print('(c) W1\'s value for %d elements alone replaced by W3\'s X^B: rows failing %s' % (n, run(xdrop=(n,))))
print('(c) W1\'s values for 20 to 30 all replaced by W3\'s X^B: rows failing', run(xdrop=(20, 22, 24, 26, 28, 30)))
ronly = [r.label for r in rs if r.P > KP]
print('(c) rows whose P is above kappa_p: %d, largest size %d; rows with a size of twenty or more: %d, of them with P <= kappa_p: %d' % (
    len(ronly), max(max(l) for l in ronly), sum(1 for r in rs if any((not isinstance(x, int)) or x >= 20 for x in r.label)),
    sum(1 for r in rs if any((not isinstance(x, int)) or x >= 20 for x in r.label) and r.P <= KP)))
