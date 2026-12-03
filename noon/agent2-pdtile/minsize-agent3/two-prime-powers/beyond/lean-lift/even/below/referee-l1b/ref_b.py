# The facts (B1) to (B4) on ranges, exact integers and fractions; pi enters as 3.1415926535 < pi < 3.1415926536
# on the side that makes each test harder.
import time
from fractions import Fraction as Fr
from math import comb, isqrt

t0 = time.time()
PI_LO = Fr(31415926535, 10 ** 10); PI_HI = Fr(31415926536, 10 ** 10)
MM = 420


def M(r): return comb(r, r // 2)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def ceil2(r): return (r + 1) // 2


c = {r: Fr(M(r), 2 ** r) for r in range(1, 2 * MM + 10)}
g = {h: Fr(comb(2 * h, h), 4 ** h) for h in range(0, 3002)}

# ---------- (B1)
n = sum(1 for k in range(1, 601) if not (c.get(2 * k - 1, Fr(M(2 * k - 1), 2 ** (2 * k - 1))) == Fr(M(2 * k), 2 ** (2 * k)) == g[k]))
print(f"(B1) (a) c_(2k-1) = c_(2k) = g(k), k = 1..600: exceptions {n}")
cc = {r: Fr(M(r), 2 ** r) for r in range(1, 1204)}
okc = sum(1 for r in range(1, 1201) if cc[r + 2] / cc[r] == 1 - Fr(1, 2 * ceil2(r) + 2))
okf_even = sum(1 for r in range(2, 1201, 2) if cc[r + 2] / cc[r] == 1 - Fr(1, 2 * (r // 2) + 2))
okf_odd = sum(1 for r in range(1, 1201, 2) if cc[r + 2] / cc[r] == 1 - Fr(1, 2 * (r // 2) + 2))
print(f"     (b) c_(r+2)/c_r = 1 - 1/(2 ceil(r/2) + 2): true for {okc} of the 1200 r = 1..1200; the plan's, with floor: true for {okf_even} of the 600 even r and {okf_odd} of the 600 odd r")
print(f"         c_3/c_1 = {cc[3]/cc[1]}, c_5/c_3 = {cc[5]/cc[3]}")
nonfall = sum(1 for r in range(1, 1200) if cc[r + 3] / cc[r + 1] < cc[r + 2] / cc[r])
print(f"         the quotient falls from r to r + 1 at {nonfall} of the r = 1..1199")
eq_c = [r for r in range(1, 1200) if cc[r + 1] == cc[r]]
gt_c = [r for r in range(1, 1200) if cc[r + 1] > cc[r]]
print(f"     (c) c_(r+1) <= c_r for r = 1..1199: exceptions {len(gt_c)}; equality exactly at the odd r: {eq_c == list(range(1, 1200, 2))}; c_1 = {cc[1]}; largest c_r: {max(cc.values())}")


def R(m, t): return c[m - t] / c[m]


pairs = 0; v1 = v2 = 0; eqs = []; up1 = []; viol_e = 0
for m in range(1, MM + 1):
    for t in range(0, m):
        pairs += 1
        if R(m, t) < 1: v1 += 1
        a, b = R(m + 2, t), R(m, t)
        if a > b: v2 += 1
        if a == b: eqs.append((m, t))
        x = R(m + 1, t)
        if x > b: up1.append((m, t))
exp_eq = [(m, t) for m in range(1, MM + 1) for t in range(0, m) if t == 0 or (t == 1 and m % 2 == 0)]
exp_up = [(m, t) for m in range(1, MM + 1) for t in range(0, m) if m % 2 == 0 and t % 2 == 1]
print(f"     (d) pairs 1 <= m <= {MM}, 0 <= t <= m - 1: {pairs}; R < 1: {v1}; R(m+2,t) > R(m,t): {v2}; equality in {len(eqs)} pairs, exactly those with t = 0 or (t = 1, m even): {eqs == exp_eq}")
print(f"     (e) R(m+1,t) > R(m,t) in {len(up1)} pairs, exactly those with m even and t odd: {up1 == exp_up}")
ex = max(((R(m + 1, t) / R(m, t), m, t) for (m, t) in up1))
print(f"         largest quotient R(m+1,t)/R(m,t): {ex[0]} at m = {ex[1]}, t = {ex[2]}; at (m, t) = (26, 1): {R(27,1)/R(26,1)}, (200, 199): {R(201,199)/R(200,199)}")

# ---------- (B2)
vw = 0; vm = 0
for h in range(1, 3001):
    g2 = g[h] ** 2
    if not (g2 * PI_LO * (h + Fr(1, 2)) > 1 and g2 * PI_HI * h < 1): vw += 1
    if h < 3000:
        if not ((h + 1) * g[h + 1] ** 2 > h * g2 and (h + Fr(3, 2)) * g[h + 1] ** 2 < (h + Fr(1, 2)) * g2): vm += 1
print(f"(B2) (a) Wallis, h = 1..3000: exceptions {vw}; monotony of h g^2 (up) and (h + 1/2) g^2 (down) at every step: exceptions {vm}; at 3000: pi h g^2 = {float(PI_HI * 3000 * g[3000] ** 2):.9f}, pi (h+1/2) g^2 = {float(PI_LO * (3000 + Fr(1,2)) * g[3000] ** 2):.9f}")
vb = 0; vroom = 0; minroom = None
for m in range(1, 1201):
    c2 = cc[m] ** 2
    if m % 2 == 0:
        ok = c2 * PI_LO * (m + 1) > 2 and c2 * PI_HI * m < 2
    else:
        ok = c2 * PI_LO * (m + 2) > 2 and c2 * PI_HI * (m + 1) < 2
    if not ok: vb += 1
    if not c2 * m * PI_HI < 2: vb += 1
    # room: 1/(c_m sqrt m) - 1 > 0.253314  <=>  c_m^2 m 1.253314^2 < 1
    if not c2 * m * Fr(1253314, 10 ** 6) ** 2 < 1: vroom += 1
print(f"     (b) m = 1..1200: exceptions {vb}; room above 0.253314: exceptions {vroom}; 1.253314^2 = {float(Fr(1253314, 10**6)**2):.12f} < pi/2 > {float(PI_LO/2):.10f}: {Fr(1253314, 10**6)**2 < PI_LO / 2}")
print(f"         room at m = 1, 2, 3, 1200 (floating): {[round(float(1 / (float(cc[m]) * m ** 0.5) - 1), 7) for m in (1, 2, 3, 1200)]}")
vlo = vmid = vhi = 0; eqmid = []; odd_odd = 0; viol_oo = 0; closest = None; wallis_only_fail = 0
for m in range(1, MM + 1):
    for t in range(0, m):
        r2 = R(m, t) ** 2
        b = ceil2(m); a = ceil2(m - t)
        if not Fr(2 * b + 1, 2 * a + 1) <= r2: vlo += 1
        if not r2 <= Fr(b, a): vmid += 1
        if r2 == Fr(b, a): eqmid.append((m, t))
        if not Fr(b, a) <= Fr(m + 1, m - t): vhi += 1
        # the four parities
        if m % 2 == 0 and t % 2 == 0: assert Fr(b, a) == Fr(m, m - t)
        if m % 2 == 0 and t % 2 == 1: assert Fr(b, a) == Fr(m, m - t + 1)
        if m % 2 == 1 and t % 2 == 0: assert Fr(b, a) == Fr(m + 1, m + 1 - t)
        if m % 2 == 1 and t % 2 == 1:
            assert Fr(b, a) == Fr(m + 1, m - t)
            odd_odd += 1
            if not r2 <= Fr(m + 1, m - t): viol_oo += 1
        if t >= 1:
            qq = r2 / Fr(m + 1, m - t)
            if closest is None or qq > closest[0]: closest = (qq, m, t)
exp_eqmid = [(m, t) for m in range(1, MM + 1) for t in range(0, m) if ceil2(m - t) == ceil2(m)]
print(f"     (c) {pairs} pairs: lower bound fails {vlo}; R^2 <= ceil(m/2)/ceil((m-t)/2) fails {vmid}; <= (m+1)/(m-t) fails {vhi}; equality in the middle one in {len(eqmid)} pairs, exactly those with equal ceilings: {eqmid == exp_eqmid}")
print(f"         m and t both odd: {odd_odd} pairs, R^2 <= (m+1)/(m-t) fails {viol_oo}; closest to (m+1)/(m-t) with t >= 1: quotient of the squares {float(closest[0]):.6f} at m = {closest[1]}, t = {closest[2]}")
# is the sharper sqrt((m+1)/(m-t+1)) false somewhere for m, t odd (so that (m+1)/(m-t) cannot be bettered in that shape)?
sharper = [(m, t) for m in range(1, 60, 2) for t in range(1, m, 2) if R(m, t) ** 2 > Fr(m + 1, m - t + 1)]
print(f"         m, t odd, m < 60: R^2 > (m+1)/(m-t+1) in {len(sharper)} of {sum(1 for m in range(1, 60, 2) for t in range(1, m, 2))} pairs")

# ---------- (B3)
va = 0; na = 0
for y in range(0, 71):
    for z in range(0, 71):
        na += 1
        tot = 0
        for s in range(-min(y, z), min(y, z) + 1):
            if (y + s) % 2 == 0 and (z + s) % 2 == 0:
                tot += comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
        want = Z(y + z) if (y - z) % 2 == 0 else 0
        if tot != want: va += 1
print(f"(B3) (a) Vandermonde, 0 <= y, z <= 70: {na} pairs, exceptions {va}")


def Esum(x, y, z, lo):
    tot = 0
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if (x + s) % 2 == 0 and abs(s) >= lo:
            tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot


nb = vb1 = vb2 = eqb = 0; best = None
for x in range(2, 41, 2):
    for y in range(2, 41, 2):
        for z in range(2, 41, 2):
            nb += 1
            E = Esum(x, y, z, 1)          # even s, s != 0
            fine = comb(x, x // 2 + 1) * (Z(y + z) - Z(y) * Z(z))
            assert fine * (x + 2) == x * Z(x) * (Z(y + z) - Z(y) * Z(z))
            plan = Z(x) * (Z(y + z) - Z(y) * Z(z))
            if E > fine: vb1 += 1
            if E > plan: vb2 += 1
            if E == fine: eqb += 1
            q = Fr(E, plan)
            if best is None or q > best[0]: best = (q, x, y, z)
print(f"     (b) even x, y, z = 2..40, all {nb} ordered triples: E above the finer bound {vb1}, above the plan's {vb2}; equality with the finer in {eqb}; largest E / plan's bound {float(best[0]):.5f} at {best[1:]}")
nc = vc1 = vc2 = eqc = 0
for x in range(1, 40, 2):
    for y in range(1, 40, 2):
        for z in range(1, 40, 2):
            nc += 1
            E = Esum(x, y, z, 1)
            if E > M(x) * Z(y + z): vc1 += 1
            if E == M(x) * Z(y + z): eqc += 1
            E3 = Esum(x, y, z, 3)
            bnd = (comb(x, (x + 3) // 2) if x >= 3 else 0) * (Z(y + z) - 2 * M(y) * M(z))
            if E3 > bnd: vc2 += 1
print(f"     (c) odd x, y, z = 1..39, all {nc} ordered triples: E above M(x) Z(y+z): {vc1} (equality in {eqc}); the sum over |s| >= 3 above C(x,(x+3)/2)(Z(y+z) - 2M(y)M(z)): {vc2}")

# ---------- (B4)
n4 = v4 = 0; big = None
for a in range(1, 401):
    for b in range(1, 401):
        n4 += 1
        lhs2 = (cc[a] * cc[b] / cc[a + b]) ** 2
        # lhs^2 < 2(a+b+1)/(pi a b), pi on the hard side (upper)
        if not lhs2 * PI_HI * a * b < 2 * (a + b + 1): v4 += 1
        q = lhs2 * PI_HI * a * b / (2 * (a + b + 1))
        if big is None or q > big[0]: big = (q, a, b)
print(f"(B4) all {n4} ordered pairs 1 <= a, b <= 400: exceptions {v4}; largest quotient of the squares {float(big[0]):.6f} at {big[1:]}")

# ---------- the steps of the proof of Statement 6
def cstar(i): return Fr(M(i), 2 ** i) if i >= 1 else Fr(1, 2)
def isq_dn(x): return Fr(isqrt((x.numerator * 10 ** 60) // x.denominator), 10 ** 30)
n2 = v2 = 0; mx = None; border = []
for r in range(1, 1000, 2):
    cr = cstar(r)
    for k in range(2, 401):
        n2 += 1
        lhs = r * (cstar(r - 2 * k + 2) / cr - 1)
        psi_lo = 2 * (k - 1) * isq_dn(PI_LO * (2 * k - 1))
        if not lhs < psi_lo: v2 += 1
        q = lhs / psi_lo
        if mx is None or q > mx[0]: mx = (q, r, k)
print(f"Step 2: r (rho_k(r) - 1) < psi(k) for odd r = 1..999, k = 2..400: {n2} pairs, exceptions {v2}; largest quotient {float(mx[0]):.4f} at r = {mx[1]}, k = {mx[2]}")
for k in (2, 3, 4, 50, 101, 250):
    out = []
    for r in (4 * k - 5, 4 * k - 3):
        lhs = r * (cstar(r - 2 * k + 2) / cstar(r) - 1)
        out.append(f"r = {r}: {float(lhs):.4f}")
    print(f"        k = {k}: " + ", ".join(out) + f"; psi = {float(2 * (k - 1) * isq_dn(PI_LO * (2 * k - 1))):.4f}")
# Step 1: R(r,t)^2 <= (r+1)/(r+1-t), odd r, even t
n1 = v1 = 0
for r in range(201, 840, 2):
    for t in range(2, 199, 2):
        n1 += 1
        if not (cc[r - t] / cc[r]) ** 2 <= Fr(r + 1, r + 1 - t): v1 += 1
print(f"Step 1: R(r,t)^2 <= (r+1)/(r+1-t), odd r = 201..839, even t = 2..198: {n1} pairs, exceptions {v1}")
# numbers of part 0
print(f"(1/2)/c_r at r = 201: {float(Fr(1,2)/cc[201]):.4f}; at 10001: {float(Fr(1,2)/Fr(M(10001), 2**10001)):.4f}")
print(f"term of the pattern 5: r = 5: {float(Fr(2**(5-4), M(5))):.6f}, 7: {float(Fr(8*M(1), M(7))):.6f}, 9: {float(Fr(8*M(3), M(9))):.6f}, 201: {float(Fr(8*M(195), M(201))):.6f}, 2001: {float(Fr(8*M(1995), M(2001))):.6f}")
print(f"all {time.time()-t0:.1f} s")
