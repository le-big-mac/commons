# Referee 2: what the paper's own tools would give for the shares if the layers were cut at mu <= m-1
# (a remark for the author; not a statement of the paper).  Exact arithmetic.
from fractions import Fraction as Fr
from math import comb

def primes_upto(N):
    return [p for p in range(2, N + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
ODDPR = [p for p in primes_upto(2100) if p > 2]
def a(u):
    r = 1
    for p in ODDPR:
        if p > 2 * u + 1:
            break
        r *= 1 + (2 * u) // (p - 1)
    return r
UM = 1000
A = [a(u) for u in range(UM + 1)]
W = [Fr(0)]
for u in range(1, UM + 1):
    W.append(W[-1] + Fr(A[u] - A[u - 1], 4 ** u))
WUP = W[UM] + Fr(5, 2) * Fr(5, 7) ** UM
c = lambda s: Fr(comb(s, s // 2), 2 ** s)

# even m >= 14: bad share <= c_m + W_{(m-2)/2} - 1/16
vals = [(m, c(m) + W[(m - 2) // 2] - Fr(1, 16)) for m in range(14, 2 * UM, 2)]
mx = max(vals, key=lambda x: x[1])
print("even m in [14, %d): largest c_m + W_{(m-2)/2} - 1/16 is at m=%d: %s = %.6f ; good share >= %s = %.6f"
      % (2 * UM, mx[0], mx[1], float(mx[1]), 1 - mx[1], float(1 - mx[1])))
print("  first values:", [(m, str(v), round(float(v), 5)) for m, v in vals[:4]])
# for even m >= 20: c_m + W - 1/16 <= c_20 + WUP - 1/16
print("  c_20 + W(upper) - 1/16 = %.6f  < 1973/2048 = %.6f : %s ; c_m decreasing so this covers all even m >= 20"
      % (float(c(20) + WUP - Fr(1, 16)), float(Fr(1973, 2048)), c(20) + WUP - Fr(1, 16) < Fr(1973, 2048)))
print("  c_14 + W_6 - 1/16 =", c(14) + W[6] - Fr(1, 16), "; c_16 + W_7 - 1/16 =", c(16) + W[7] - Fr(1, 16), "; c_18 + W_8 - 1/16 =", c(18) + W[8] - Fr(1, 16))
# even m = 8, 10, 12 with prop:three
for m in (8, 10, 12):
    v = c(m) + W[(m - 2) // 2] - Fr(1, 16)
    print("  m=%d: c_m + W_{(m-2)/2} - 1/16 = %s ; good share >= %s (paper: %s)" % (m, v, 1 - v, 1 - c(m) - W[(m - 2) // 2]))
# odd m: bad share <= W_{(m-1)/2} (- 1/16 for m >= 7)
print("odd m: 1 - W_{(m-1)/2} for m=1..15:", [(m, str(1 - W[(m - 1) // 2])) for m in range(1, 16, 2)])
# plain union bound c_m + W < 1 from which even m on?
print("least even m with c_m + W(upper) < 1:", next(m for m in range(2, 200, 2) if c(m) + WUP < 1),
      "; least even m0 with c_m + W_{(m-2)/2} < 1 for all even m in [m0, %d):" % (2 * UM),
      max(m for m in range(2, 2 * UM, 2) if c(m) + W[(m - 2) // 2] >= 1) + 2)
# the constant of Theorem C that the proof gives
V = [Fr(0)]
for u in range(1, UM + 1):
    V.append(V[-1] + Fr((A[u] - A[u - 1]) * (2 * u + 5), 2 * 4 ** u))
VUP = V[UM] + (Fr(5 * UM, 2) + 15) * Fr(5, 7) ** UM
print("1 + V in [%.10f, %.10f]; (1+V)^2 <= %.6f ; so the proof of thm:Codd gives the constant 5.39 (29.05 squared) in place of 6 (36)"
      % (float(1 + V[UM]), float(1 + VUP), float((1 + VUP) ** 2)))
print("  with it the inequality is trivial for m <=", int((1 + VUP) ** 2))
