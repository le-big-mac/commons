# Referee copy A: the row (6, 10) of the wall table at the wall's kappa_p, in exact fractions, from the formulas of
# combination-wall.md §2 (route R with Lemma D's form with bounds), to see how the printed 0.1882981 is rounded.
from fractions import Fraction as Fr
from math import comb
def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)
c = lambda n: P(n, 0)
def t1(a, b): return sum(P(a, w) * P(b, w) for w in range(-a, a + 1) if w != 0)
U1 = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)  # E1's exact fraction (equal to my own sum, sums_ref.out)
kp = Fr(4, 3) * (Fr(1, 8) + U1)
Uo = Fr(218474, 10 ** 7)
x = {6: Fr(1, 32), 10: Fr(17, 256)}; h = {6: Fr(3, 16), 10: Fr(35, 256)}; y = {6: Fr(0), 10: Fr(14671, 10 ** 6)}
def lemD(s, e): return x[s] * c(e) + x[s] * x[e] + h[s] * x[e] + (c(s) - h[s]) * y[e]
def prod(a, b): return x[a] * c(b) + c(a) * x[b] + x[a] * x[b]
for (a, b) in [(6, 10), (6, 6), (10, 10)]:
    g = min(prod(a, b), max(lemD(a, b), lemD(b, a)))
    R = lambda k: t1(a, b) + Uo + c(a) * c(b) * k + g * (1 + k)
    print((a, b), "t1 %.6f zeta %.6f g %.6f  R(kappa_p) = %.12f  slope %.6f" % (float(t1(a, b)), float(c(a) * c(b)), float(g), float(R(kp)), float(c(a) * c(b) + g)))
    if (a, b) == (6, 10):
        print("   R(6,10) <= 0.1882981 exactly:", R(kp) <= Fr(1882981, 10 ** 7), "  <= 0.1882982:", R(kp) <= Fr(1882982, 10 ** 7))
        delta = Fr(1920417943680092625472833270420923088061998655, 1829994966144129801748015875372012184522759077888)
        kss = Fr(4, 3) * (Fr(1, 8) + U1 - delta)
        print("   kappa** = %.12f ; R(6,10) at kappa**: %.12f ; room below kappa**: %.7f" % (float(kss), float(R(kss)), float(kss - R(kss))))
