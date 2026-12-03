# Route B experiment: the Rules of the table texts (T24's statement 1, which says its proofs do not use the number
# of elements), run for every m from 25 on, with exact values for r <= 24 and the recursion's own bounds beyond.
# Odd m: rules written out by the planner from Lemma T, (G), (H) by the same arguments (see plan-below.md); they are
# checked here against the exact values for odd m <= 23 (the bound must not be below the exact value).
# usage: rulesrun.py MMAX MODE [verbose]
#   MODE = text            prime-to-3 parts by the texts' termwise bounds (root/one Lemmas C, E, F; root/three B, B+)
#   MODE = crude           prime-to-3 parts by root/one's Lemma B alone
#   MODE = nu:NU_E:NU_O    NP(r) = NU_E*Z(r) (even r >= 26), |N| <= NU_O*M(r) (odd r >= 25)
# Shares for the prime-to-3 parts are floating point (rounded up by 1e-9 relative); the recursion is in integers.
import sys
from math import comb, isqrt

MMAX = int(sys.argv[1]); MODE = sys.argv[2]; VERB = len(sys.argv) > 3 and sys.argv[3] == 'v'
DFAC = 1.0
for suf, fac in (('+D0', 0.0), ('+DH', 0.5)):
    if MODE.endswith(suf): MODE = MODE[:-len(suf)] + '+D'; DFAC = fac
DPLUS = MODE.endswith('+D')
if DPLUS: MODE = MODE[:-2]
TOP = MMAX + 2
C = [[comb(n, k) for k in range(n + 1)] for n in range(TOP + 1)]
Mr = [comb(r, r // 2) for r in range(TOP + 1)]
Zr = [comb(r, r // 2) if r % 2 == 0 else 0 for r in range(TOP + 1)]
cf = [1.0] + [Mr[r] / 2.0 ** r for r in range(1, TOP + 1)]

def c1(x):   # root/one's convention: c_r = 1 for r <= 0
    return 1.0 if x <= 0 else cf[x]
def cs(x):   # root/three's convention: c*_r = 1/2 for r <= 0
    return 0.5 if x <= 0 else cf[x]

primes = [p for p in range(5, TOP + 1) if all(p % q for q in range(2, isqrt(p) + 1))]
NCAP = 41

def gamma(m, N):
    best = 0.0
    for r in range(1, (m - 1) // 2 + 1):
        v = 2 * c1(r) * c1(max(m - 2 * r, r) - 2 * (N - 3))
        if v > best: best = v
    return best
def LC(m, N, memo={}):
    if N > m: return 0.0
    key = (m, N)
    if key not in memo: memo[key] = 2.0 ** (-(N - 2)) * gamma(m, N)
    return memo[key]
def Fb(m, p, k, g):
    if k + p - 1 > m: return 0.0
    best = 0.0
    smax = m - (-(-m // (p * k)))
    for s in range(0, smax + 1):
        v = c1(m - s) * min(g, 2 * c1(-(-s // 2) - 2 * (k + p - 4)))
        if v > best: best = v
    return 2.0 ** (-(k + p - 3)) * best
def PPE(m, p, j):
    G = 1 + (j - 1) * (p - 1); q = max(2, p - 2); g = 2.0 ** (-(p - 2))
    if p >= 11: return LC(m, G + p - 1)
    vals = [min(LC(m, k + p - 1), Fb(m, p, k, g)) for k in range(G, G + q)]
    vals.append(LC(m, G + q + p - 1))
    return max(vals)

def cnt_le(q, s):   # patterns prime to 3 with largest prime q and s(e) <= s
    if s < 0: return 0
    n = 1 + s // (q - 1)
    for p in primes:
        if p >= q: break
        n *= 2 + s // (p - 1)
    return n

def prime_to_3_share(m, mode):
    # bound for the share of signings bad at some e > 1 prime to 3 (even m: and not of sum 0)
    tot = 0.0; parts = {}
    for q in primes:
        if q > m: break
        s = 0
        while q + s <= m:     # N = s + q <= m is necessary for a positive share
            n_all = cnt_le(q, s) - cnt_le(q, s - 2)
            n_pp = 1 if s % (q - 1) == 0 else 0
            n_comp = n_all - n_pp
            N = s + q; kap = N - 1
            if mode == 'crude':
                t = 2.0 ** (-(N - 2)) * cf[-(-m // N)]
                tot += n_all * t
                parts[(q, s)] = n_all * t
            else:
                need_pp = q + 2 * s
                need_c = q + 2 * s if s > 0 else q + 1
                h1 = 2.0 ** (1 - kap) * cs(m - 2 * kap + 2)
                h2 = 2.0 ** (-kap) * cs(m - 2 * kap)
                lc = LC(m, N) if N <= NCAP else float('inf')
                tp = 0.0
                if n_pp and m >= need_pp:
                    j = 1 + s // (q - 1)
                    if m % 2 == 0 and N + 8 <= NCAP:
                        tp = min(h1, PPE(m, q, j))
                    else:
                        tp = min(h1, lc)
                tc = n_comp * min(h2, lc) if (n_comp and m >= need_c) else 0.0
                tot += tp + tc
                parts[(q, s)] = (tp, tc)
            s += 2
    return tot, parts

# ---- exact inputs (T24's "Given") ----
b = [0] * (TOP + 1)
for r, v in enumerate([0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526,
                       219190, 248462, 836930, 947100, 3206110], start=1):
    b[r] = v
NP = [0] * (TOP + 1)
for r, v in zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]): NP[r] = v
NU = [0] * (TOP + 1)
for r, v in zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]): NU[r] = v
for r in range(2, 25, 2): NU[r] = Zr[r] + NP[r]
os_ = [0] * (TOP + 1)
for r, v in zip(range(3, 22, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346, 215998]): os_[r] = v
os_[23] = b[23]
if MODE == 'check24': os_[21] = b[21]      # T24's table takes the trivial os(21)
EXACT = 24

def O(r): return b[r] - Zr[r]

def E_sum(x, y, z, only=None):
    par = x % 2; tot = 0
    for s in range(-z, z + 1):
        if (s - par) % 2: continue
        if par == 0 and s == 0: continue
        if only is not None and abs(s) not in only: continue
        tot += C[x][(x + s) // 2] * C[y][(y + s) // 2] * C[z][(z + s) // 2]
    return tot

def S_prime(x, y, z):
    tX = NP[x + y] * NP[x + z] // 2; tY = NP[x + y] * NP[y + z] // 2; tZ = NP[x + z] * NP[y + z] // 2
    uX = min(tX, NP[x + y] * Mr[z], NP[x + z] * Mr[y])
    uY = min(tY, NP[x + y] * Mr[z], NP[y + z] * Mr[x])
    uZ = min(tZ, NP[x + z] * Mr[y], NP[y + z] * Mr[x])
    best = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    if DPLUS:
        dd = min(tX, tY, tZ, NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x)
        best = min(best, uX + uY + uZ + int(DFAC * dd))
    return best

def PP(a, c):
    return b[a] * b[c] - (b[a] - os_[a]) * (b[c] - os_[c]) // 2

def R6(x, y, z):   # x: the class whose parity differs from the two others (y, z of one parity)
    v1 = NU[x + y] * min(NU[x + z] // 2, Mr[z] + NP[y + z] // 2, 2 ** z)
    v2 = NU[x + z] * min(NU[x + y] // 2, Mr[y] + NP[y + z] // 2, 2 ** y)
    v3 = min(NU[x + y] * Mr[z], NU[x + z] * Mr[y]) + NP[y + z] * 2 ** x
    return min(v1, v2, v3)

def rows_even(m):
    out = [((m,), 0, 0, 0)]
    for c in range(1, m // 2 + 1):
        a = m - c
        if c == 1: out.append(((a, c), 0, 0, 0))
        elif a % 2 == 0: out.append(((a, c), 0, 0, b[a] * b[c] - Zr[a] * Zr[c]))
        else: out.append(((a, c), 0, 0, PP(a, c)))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            if z == 1:
                out.append(((x, y, z), 0, NU[x + 1] * NU[y + 1] // 2, 0))
            elif x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
                III = b[x] * b[y] * b[z] - Zr[x] * Zr[y] * Zr[z]
                out.append(((x, y, z), E_sum(x, y, z), S_prime(x, y, z), III))
            else:
                ev = [t for t in (x, y, z) if t % 2 == 0][0]
                od = [t for t in (x, y, z) if t % 2 == 1]
                II = R6(ev, od[0], od[1])
                III = Zr[ev] * PP(od[0], od[1]) + O(ev) * b[od[0]] * b[od[1]]
                out.append(((x, y, z), 0, II, III))
    return out

def rows_odd(m):
    # returns (split, II, III, II_without_sums_pm3)
    out = [((m,), 0, 0, 0), ((m - 1, 1), 0, 0, 0)]
    for c in range(2, m // 2 + 1):
        a = m - c
        out.append(((a, c), 0, b[a] * b[c], 0))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            III = b[x] * b[y] * b[z]
            if x % 2 == 1 and y % 2 == 1 and z % 2 == 1:
                Sp = S_prime(x, y, z)
                II = E_sum(x, y, z) + Sp
                IIo = E_sum(x, y, z, only=set(range(3, z + 1, 2))) + Sp
                if z == 1:
                    r5 = NU[x + 1] * NU[y + 1] // 2
                    II = min(II, r5); IIo = min(IIo, r5)
                out.append(((x, y, z), II, III, IIo))
            elif z == 1:
                r5 = NU[x + 1] * NU[y + 1] // 2
                out.append(((x, y, z), r5, 0, r5))
            else:
                od = [t for t in (x, y, z) if t % 2 == 1][0]
                ev = [t for t in (x, y, z) if t % 2 == 0]
                II = R6(od, ev[0], ev[1])
                out.append(((x, y, z), II, III, II))
    return out

def set_prime_to_3(m):
    if m <= EXACT: return
    if MODE.startswith('best:'):
        sh, _ = prime_to_3_share(m, 'text')
        val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
        if m % 2 == 0: val = min(val, int(float(MODE.split(':')[1]) * 2.0 ** m) + 1)
    elif MODE.startswith('mix:'):
        _, sa, nb, no = MODE.split(':')
        if m % 2 == 0: val = int(min(float(sa) * 2.0 ** m, float(nb) * Zr[m])) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('abs:'):
        _, sa, no = MODE.split(':')
        if m % 2 == 0: val = int(float(sa) * 2.0 ** m) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('nu2:'):
        _, na, m1, nb, no = MODE.split(':')
        if m % 2 == 0: val = int(float(na if m <= int(m1) else nb) * Zr[m]) + 1
        else:
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    elif MODE.startswith('nu:'):
        _, ne, no = MODE.split(':')
        if m % 2 == 0: val = int(float(ne) * Zr[m]) + 1
        elif no in ('text', 'crude'):
            sh, _ = prime_to_3_share(m, no)
            val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
        else: val = int(float(no) * Mr[m]) + 1
    else:
        sh, _ = prime_to_3_share(m, MODE)
        val = int(sh * (1 + 1e-9) * 2.0 ** m) + 1
    if m % 2 == 0:
        NP[m] = val; NU[m] = Zr[m] + val
    else:
        NU[m] = val

def rho(m): return b[m] / 2.0 ** m * m ** 0.5

worst_even = (0, 0); first_fail = None
for m in range(5, MMAX + 1):
    set_prime_to_3(m)
    if m % 2 == 0:
        if m < 12: continue
        rows = rows_even(m)
        tot = [(E + II + III + NP[m], sp, E, II, III) for (sp, E, II, III) in rows]
        tot.sort(reverse=True)
        target = isqrt((1 << (2 * m)) // m) - Zr[m]
        over = [t for t in tot if t[0] > target]
        w = tot[0]
        if m <= EXACT:
            if VERB or m == 24:
                print(f"check even m={m}: Rules' largest row {w[1]} = {w[0]} outside sum 0 (E {w[2]}, II other {w[3]}, III {w[4]}, N' {NP[m]});"
                      f" exact b - Z = {O(m)}; bound >= exact: {w[0] >= O(m)}")
            if m == 24 and MODE == 'check24':
                for t in sorted(tot, key=lambda t: t[1], reverse=True): print("  row", t[1], "E", t[2], "II", t[3], "III", t[4], "row", t[0])
            continue
        b[m] = Zr[m] + w[0]
        r = rho(m); z = float(Zr[m])
        if r > worst_even[0]: worst_even = (r, m)
        if r >= 1 and first_fail is None: first_fail = m
        if VERB:
            print(f"m={m:4d} bound*sqrt(m)/2^m = {r:.5f}  excess/Z = {w[0]/z:.4f} (room {target/z:.4f})  worst row {w[1]}: E {w[2]/z:.4f} II' {w[3]/z:.4f} III {w[4]/z:.4f} N' {NP[m]/z:.4f}"
                  f"  rows over target: {len(over)} of {len(tot)}" + (f" e.g. {[t[1] for t in over[:6]]}" if over else ""))
    else:
        rows = rows_odd(m)
        tot = [(NU[m] + II + III, sp, II, III, NU[m] + IIo + III) for (sp, II, III, IIo) in rows]
        w = max(tot); osb = max(t[4] for t in tot)
        if m <= 23:
            ok = w[0] >= b[m]
            if VERB or not ok:
                print(f"check odd m={m}: planner's odd rules give {w[0]} at row {w[1]} (N {NU[m]}, II {w[2]}, III {w[3]}); exact {b[m]}; bound >= exact: {ok};"
                      f" os by rule {osb}, os given {os_[m]}")
            if m == 23: os_[m] = min(b[m], osb)
            continue
        b[m] = w[0]; os_[m] = min(b[m], osb)
        if 'oddpsi' in sys.argv:
            b[m] = isqrt((97020 ** 2 << (2 * m)) // (m * 10 ** 10)); os_[m] = b[m]
        if VERB:
            z = float(Mr[m])
            print(f"m={m:4d} (odd) bound*sqrt(m)/2^m = {rho(m):.5f}  worst row {w[1]}: N {NU[m]/z:.4f} II {w[2]/z:.4f} III {w[3]/z:.4f} (units of M(m)); os/b = {os_[m]/b[m]:.4f}")
print(f"MODE {MODE}{'+D' if DPLUS else ''}{'' if DFAC == 1.0 else ' HYPOTHETICAL factor %.1f on D' % DFAC} MMAX {MMAX}: largest bound*sqrt(m)/2^m over even m from 26 to {MMAX}: {worst_even[0]:.5f} at m = {worst_even[1]};"
      f" first even m with bound*sqrt(m)/2^m >= 1: {first_fail}; last even m: {rho(MMAX - MMAX % 2):.5f}")
