# After my own runs: the author's outputs and the planner's ulimit.out against my numbers.
import re, json, time, os
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import primes_from5, tally_dp, keys_of, M

L = '/home/agent3/lean/lift-check/even/below/l1/'
t0 = time.time()
P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
def cut(x, places):
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
def up(x, places):
    v = -((-x.numerator * 10 ** places) // x.denominator)
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
def near(x, places):
    v = (2 * x.numerator * 10 ** places + x.denominator) // (2 * x.denominator)
    return f"{v // 10**places}.{v % 10**places:0{places}d}"

# ---------- my U
U = {}
for line in open('u-own-10001.tsv'):
    a = line.split('\t'); U[int(a[0])] = int(a[1])

# ---------- 1. the author's table of U at every odd r
rows = [l.rstrip('\n').split('\t') for l in open(L + 'u_l1-10001.tsv')]
head = rows[0]; rows = rows[1:]
print(f"1. the author's u_l1-10001.tsv: columns {head}; {len(rows)} rows, r from {rows[0][0]} to {rows[-1][0]}")
diffU = [int(a[0]) for a in rows if U.get(int(a[0])) != int(a[2])]
print(f"   U(r) against mine: rows {len(rows)}, mine {len(U)}, different {len(diffU)} {diffU[:5]}")
dsh = 0; dD = 0
C0 = Fr(190110, 10 ** 6)
for a in rows:
    r = int(a[0]); sh = Fr(U[r], M(r))
    if near(sh, 9) != a[3]: dsh += 1
    d = r * (sh - C0)
    if near(abs(d), 6) != a[4].lstrip('-'): dD += 1
print(f"   its U/M (9 places) against mine rounded to the nearest: different {dsh}; its r(U/M - 0.190110) (6 places): different {dD}")
# patterns with need <= r: my count for r <= 2001
R = 2001
ps = primes_from5(R)
byneed = {}
for q, s, one, multi in tally_dp(ps, lambda q: (R - q) // 2):
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if need <= R: byneed[need] = byneed.get(need, 0) + cnt
cum = 0; mycount = {}
for n in range(1, R + 1):
    cum += byneed.get(n, 0); mycount[n] = cum
dp = [int(a[0]) for a in rows if int(a[0]) <= R and mycount[int(a[0])] != int(a[1])]
print(f"   its numbers of patterns with need <= r against my count, odd r <= {R}: different {len(dp)}")
J = json.load(open('list-100.json'))
bl = {}
for k, c in J['tally'].items():
    kk, need = (int(x) for x in k.split(','))
    bl[need] = bl.get(need, 0) + c
cum = 0; listcount = {}
for n in range(1, 102):
    cum += bl.get(n, 0); listcount[n] = cum
dl = [int(a[0]) for a in rows if int(a[0]) <= 101 and listcount[int(a[0])] != int(a[1])]
print(f"   and against my plain listing, odd r <= 101: different {len(dl)}; at 99: {listcount[99]}, at 101: {listcount[101]}")
for name in ('u_l1-401.tsv', 'u_l1-2001.tsv', 'u_l1-6001.tsv'):
    rr = [l.rstrip('\n').split('\t') for l in open(L + name)][1:]
    d = sum(1 for a in rr if U.get(int(a[0])) != int(a[2]))
    print(f"   {name}: {len(rr)} rows, U different from mine {d}")

# ---------- 2. the single sizes (hex in ufar_l1.tsv)
if os.path.exists('ufar-own.tsv'):
    mine = {}
    for l in open('ufar-own.tsv'):
        a = l.split('\t'); mine[int(a[0])] = a[1].strip()
    n = d = 0
    for l in open(L + 'ufar_l1.tsv'):
        a = l.rstrip('\n').split('\t')
        r = int(a[0]); n += 1
        if mine.get(r) != a[2].strip(): d += 1
    print(f"2. the author's ufar_l1.tsv (U in hexadecimal): {n} sizes, different from mine {d}; sizes {sorted(mine)}")

# ---------- 3. the text's two tables, read from the text
txt = open(L + 'result.as-returned.md').read().split('\n')
assert open(L + 'result.as-returned.md').read() == open(L + 'result.md').read()
print("3. result.md and result.as-returned.md are the same file content: True")
w = [0] * 102
for k, c in J['tally'].items():
    kk, need = (int(x) for x in k.split(','))
    if kk <= 100: w[kk] += c
def C_up(r0, K=100): return sum(Fr(w[k], 2 ** (k - 1)) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 3 - 2 * k)) - 1) for k in range(4, K + 1) if w[k])
W100 = sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, 101))
Wup = Fr(19010911599666602645, 10 ** 20)      # W < this (my ref_w.py, with the count to 400)
i = [j for j, l in enumerate(txt) if l.startswith('  | r0 | 201')]
assert len(i) == 1
r0s = [int(x) for x in txt[i[0]].split('|')[2:-1]]
cs = [x.strip() for x in txt[i[0] + 2].split('|')[2:-1]]
bad = [r0 for r0, c in zip(r0s, cs) if up(C_up(r0) + Fr(4, 10 ** 6), 7) != c]
print(f"   the table of C(r0), read from the text: {len(r0s)} sizes {r0s}; different from mine (rounded up at the 7th place) {bad if bad else 'none'}")
i = [j for j, l in enumerate(txt) if l.startswith('| r | U(r)/M(r) (cut off)')]
assert len(i) == 1
n = 0; badcells = []
for l in txt[i[0] + 2:]:
    if not l.startswith('|'): break
    a = [x.strip() for x in l.split('|')[1:-1]]
    r = int(a[0]); sh = Fr(U[r], M(r)); n += 1
    mine = [cut(sh, 9),
            up(Wup + (C_up(r) + Fr(4, 10 ** 6)) / r, 9),
            up(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r), 9),
            up(C0 + Fr(822, 1000) / r, 9),
            up(C0 + Fr(85, 100) / r, 9),
            cut(Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2), 9)]
    for j in range(6):
        if mine[j] != a[j + 1]: badcells.append((r, j, a[j + 1], mine[j]))
    assert Fr(mine[0]) <= sh <= Fr(mine[1]) <= Fr(mine[2]) and sh >= Fr(mine[5]) and Fr(mine[1]) <= Fr(mine[3]) <= Fr(mine[4])
print(f"   the table (g) of part 4: {n} rows, 6 numbers each (share cut off, upper bounds rounded up, lower bound cut off): cells different from mine {badcells if badcells else 'none'}")

# ---------- 4. the planner's ulimit.out
ul = open('/home/agent3/lean/lift-check/even/below/plan-tail/ulimit.out').read().split('\n')
wd = 0
KW = 400
ps4 = primes_from5(KW + 2)
w4 = [0] * (KW + 3)
for q, s, one, multi in tally_dp(ps4, lambda q: KW - q + 1):
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if k <= KW: w4[k] += cnt
first = eval(ul[0].split(': ', 1)[1])
print(f"4. ulimit.out: its first weights {len(first)} pairs up to kappa+ = {first[-1][0]}: equal to mine: {first == [(k, w4[k]) for k in range(1, first[-1][0] + 1) if w4[k]]}")
part = eval(ul[1].split(': ', 1)[1])
okp = all(abs(float(sum(Fr(w4[k], 2 ** (k - 1)) for k in range(4, K + 1))) - v) < 1e-16 for K, v in part)
print(f"   its partial sums at K = {[K for K, v in part]}: equal to my W_K as floating numbers: {okp}")
def cst(i): return Fr(M(i), 2 ** i) if i >= 1 else Fr(1, 2)
def u_all(r):
    # all patterns with kappa+ <= 400, no 'need <= r'; rho by products
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, KW + 1):
        j = h - k + 2
        if j >= 2: Rk *= Fr(2 * j, 2 * j - 1)      # g(j-1)/g(j); below j = 2 the index stays at g(1) = 1/2
        if w4[k]: tot += Fr(w4[k], 2 ** (k - 1)) * Rk
    return tot
# check u_all by the definition at two small sizes
for r in (25, 51):
    d = sum(Fr(w4[k], 2 ** (k - 1)) * cst(r - 2 * k + 2) / cst(r) for k in range(4, KW + 1) if w4[k])
    assert d == u_all(r), r
ne = nw = de = dw = 0
for l in ul[4:]:
    a = l.split()
    if len(a) != 3: continue
    r = int(a[0])
    if a[1] != '(weights)':
        ne += 1
        if near(Fr(U[r], M(r)), 7) != a[1]: de += 1
    nw += 1
    if near(u_all(r), 7) != a[2]: dw += 1
print(f"   its exact column: {ne} rows, different from my U/M (7 places, nearest) {de}; its column by the weights: {nw} rows, different from my sum over kappa+ <= 400 without 'need <= r' {dw}")

# ---------- 5. the constants from the listing up to 72 and 60 (the text's part 4)
def pow2_third_up(k):
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][k % 3]
    return 2 * c / 2 ** (k // 3)
PI_HI = Fr(31415926536, 10 ** 10)
def psi_up(k): return 2 * (k - 1) * sqrt_up(PI_HI * (2 * k - 1))
for T in (72, 60):
    main = C_up(201, T)
    tail = sum(pow2_third_up(k) * psi_up(k) for k in range(T + 1, T + 1500)) + pow2_third_up(T + 1500) * psi_up(T + 1500) * 6
    WT = sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, T + 1))
    tw = Fr(77, 10) * [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][T % 3] / 2 ** (T // 3)
    print(f"5. listing up to {T}: main terms <= {up(main, 7)}, tail by summation <= {float(tail):.6f}, together <= {up(main + tail, 6)}; W < W_{T} + 7.7*2^(-{T}/3) = {up(WT + tw, 9)}")
print(f"all {time.time()-t0:.1f} s")
