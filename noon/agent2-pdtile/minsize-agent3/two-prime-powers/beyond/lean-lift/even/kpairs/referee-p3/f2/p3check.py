# Referee copy F2: Theorem 3 and Theorem 6 of p3/result.md from my own table (mytable.py).
import sys
from fractions import Fraction as Fr
from mytable import rows, small, U2, FLOOR, U1S

NO3 = Fr(2545794537956797235606656634003482876713, 174224571863520493293247799005065324265472)
R1S = Fr(2545794537956797235606656634003482876713, 696898287454081973172991196020261297061888)
R1A = Fr(2501130529712235417594803574361536207657, 348449143727040986586495598010130648530944)
REST = Fr(103253375486522787, 1801439850948198400000)

def up12(x):   # round up at the twelfth place
    q = 10 ** 12
    n = x * q
    k = n.numerator // n.denominator
    if Fr(k) < n: k += 1
    return Fr(k, q)

def table(s, T3S, T3A, tag):
    R = rows(s)            # y*(n) = min(s, x*(n)) for n >= 10
    out = []
    maxslope = Fr(0)
    for lab, t, z, g, Ph, gp, gD in R:
        U = s + (T3S if small(lab) else T3A)
        slope = z + g
        maxslope = max(maxslope, slope)
        kR = (t + U + g) / (1 - slope)
        P = Ph + U + U2
        out.append(dict(lab=lab, t=t, U=U, z=z, g=g, gp=gp, gD=gD, kR=kR, P=P, need=min(kR, P), route='R' if kR <= P else 'P'))
    out.sort(key=lambda r: -r['need'])
    print(f"=== {tag}: s = {float(s):.12f}  T3S = {float(T3S):.12f}  T3A = {float(T3A):.12f}")
    print(f"  rows {len(out)}; largest slope {float(maxslope):.6f}; slope < 1 in every row: {maxslope < 1}")
    # Theorem 3
    kstar = max(FLOOR, out[0]['need'])
    form = Fr(4, 3) * (Fr(1, 8) + s + T3S)
    print(f"  Theorem 3: kappa*(s) = {float(kstar):.15f} (rounded up at 12th: {float(up12(kstar)):.12f}); K_even < {float(1+kstar):.9f}; binding {out[0]['lab']} route {out[0]['route']}; equals (4/3)(1/8+s+T3S): {kstar == form}; (4/3)(1/8+T3S) = {float(Fr(4,3)*(Fr(1,8)+T3S)):.12f}")
    for r in out[:7]:
        Rk = r['t'] + r['U'] + r['z'] * kstar + r['g'] * (1 + kstar)
        print(f"     {str(r['lab']):12s} least kappa {float(r['need']):.9f} route {r['route']}  t1 {float(r['t']):.6f} U {float(r['U']):.7f} c1c2 {float(r['z']):.6f} g {float(r['g']):.6f} (prod {float(r['gp']):.6f} D {float(r['gD']):.6f})  R(kappa*) {float(Rk):.6f} P {float(r['P']):.6f}")
    # every row passes at kstar
    bad = [r['lab'] for r in out if min(r['t'] + r['U'] + r['z'] * kstar + r['g'] * (1 + kstar), r['P']) > kstar]
    print("  rows failing at kappa*:", len(bad))
    nR = sum(1 for r in out if r['route'] == 'R')
    print("  rows whose least kappa comes by route R:", nR)
    # Theorem 6
    others = [r for r in out if r['lab'] != (2, 2)]
    r22 = [r for r in out if r['lab'] == (2, 2)][0]
    theta = max(FLOOR, others[0]['need'])
    print(f"  theta(s) (all rows other than (2,2) pass) = {float(theta):.15f}, row {others[0]['lab']} route {others[0]['route']}; next {others[1]['lab']} {float(others[1]['need']):.9f}; {others[2]['lab']} {float(others[2]['need']):.9f}")
    def check(kappa, k3, T22):
        C1 = kappa >= FLOOR and k3 >= FLOOR
        worst = None; C2 = True; attain_const = 0
        for r in others:
            Rk = r['t'] + r['U'] + r['z'] * kappa + r['g'] * (1 + kappa)
            rho = min(Rk, r['P'])
            if rho >= Fr(247776, 10**6): attain_const += 1
            if not (rho <= kappa and rho - s <= k3): C2 = False
            if worst is None or rho > worst[0]: worst = (rho, r['lab'], 'R' if Rk <= r['P'] else 'P')
        a = Fr(1, 8) + T22 + k3 / 4
        R22 = r22['t'] + s + T3S + r22['z'] * kappa + r22['g'] * (1 + kappa)
        C3 = a <= k3 and min(s + a, R22) <= kappa
        return C1, C2, C3, worst, s + a, R22, attain_const
    for T22, nm in ((T3S, 'T3S (Theorem 6)'), (s / 4, 's/4 (statement 7 (a))')):
        k3 = max(FLOOR, Fr(4, 3) * (Fr(1, 8) + T22))
        # least kappa: kappa >= theta, kappa >= min(s + 1/8 + T22 + k3/4, kR(2,2)), and k3 >= rho - s for the other rows
        kap = max(theta, min(s + Fr(1, 8) + T22 + k3 / 4, r22['kR']))
        C1, C2, C3, worst, row22, R22, ac = check(kap, k3, T22)
        print(f"  [{nm}] least kappa = {float(kap):.15f}  (up at 12th {float(up12(kap)):.12f}), K_even < {float(1+kap):.9f}; kappa_3 = {float(k3):.9f}; C1 {C1} C2 {C2} C3 {C3}")
        print(f"       row (2,2): s+1/8+T+k3/4 = {float(row22):.12f}; R_22(kappa) = {float(R22):.12f}; largest other row: {worst[1]} route {worst[2]} at {float(worst[0]):.12f}; (largest other) - s = {float(worst[0]-s):.9f}; rows where rho >= 0.247776: {ac}")
        print(f"       binding: {'(2,2)' if s + Fr(1,8) + T22 + k3/4 >= theta else str(others[0]['lab'])}")
    return out

def printed_pair(s, T3S, T3A, kappa, k3):
    R = rows(s)
    C2 = True; worst = None; nfail = []
    for lab, t, z, g, Ph, gp, gD in R:
        U = s + (T3S if small(lab) else T3A)
        Rk = t + U + z * kappa + g * (1 + kappa)
        P = Ph + U + U2
        rho = min(Rk, P)
        if lab == (2, 2):
            R22 = Rk
            continue
        if not (rho <= kappa and rho - s <= k3):
            C2 = False; nfail.append(lab)
        if worst is None or rho > worst[0]: worst = (rho, lab)
    a = Fr(1, 8) + T3S + k3 / 4
    C1 = kappa >= FLOOR and k3 >= FLOOR
    C3 = a <= k3 and min(s + a, R22) <= kappa
    print(f"  printed pair kappa {float(kappa):.12f} kappa_3 {float(k3):.6f} at s {float(s):.6f}: C1 {C1} C2 {C2} (failing rows {nfail[:5]}) C3 {C3}; row(2,2) {float(s+a):.12f}; largest other {worst[1]} {float(worst[0]):.12f}")

if __name__ == '__main__':
    what = sys.argv[1]
    T3Sx, T3Ax = R1S + REST, R1A + REST
    T3Sp, T3Ap = Fr(3710353, 10 ** 9), Fr(7235210, 10 ** 9)
    print("NO3+R1S+REST == U_1*:", NO3 + R1S + REST == U1S, "; NO3+R1A+REST =", float(NO3 + R1A + REST), "; T3S exact", float(T3Sx), "T3A exact", float(T3Ax), "; NO3+REST", float(NO3 + REST))
    ss = {'14671': Fr(14671, 10 ** 6), '100': Fr(1, 100), '89': Fr(89, 10 ** 4), '8334': Fr(8334, 10 ** 6), 'NO3': NO3}
    printed = {'14671': Fr(188038919640, 10 ** 12), '100': Fr(182903603146, 10 ** 12), '89': Fr(181803603146, 10 ** 12), '8334': Fr(181237603146, 10 ** 12)}
    s = ss[what]
    table(s, T3Sx, T3Ax, f"s={what}, exact fractions for T3")
    if what in printed:
        printed_pair(s, T3Sx, T3Ax, printed[what], FLOOR)
        print("  -- with the printed (rounded) T3S, T3A:")
        table(s, T3Sp, T3Ap, f"s={what}, printed decimals for T3")
        printed_pair(s, T3Sp, T3Ap, printed[what], FLOOR)
