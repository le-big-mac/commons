"""As sums_joint.py, with the weights of Lemma J' for p = 5, q = 7 (Hoelder constants H_6, H_7 in place of 4^-5, 4^-6)."""
from fractions import Fraction as Fr
import sums_joint as sj
H6 = Fr(4097, 8388608); H7 = Fr(16385, 134217728)
old_alpha = sj.W_alpha
def W_alpha2(p, q, k):
    if (p, q) == (5, 7):
        e = Fr(1, 2**(p - 2))
        return (p - 1) * e * (H6 * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0)) + ((k - 1) * H7 * Fr(1, 2**(k - 2)) * (1 + e) if k >= 2 else 0))
    return old_alpha(p, q, k)
sj.W_alpha = W_alpha2
if __name__ == "__main__":
    for k in (1, 2, 3, 4, 5): print("k =", k, " W_alpha (Lemma J):", old_alpha(5, 7, k), float(old_alpha(5, 7, k)), "  W'_alpha (Lemma J'):", W_alpha2(5, 7, k), float(W_alpha2(5, 7, k)), "  W_beta:", sj.W_beta(5, 7, k))
    t, three, rest, detail = sj.run(True)
    print(f"Theorem 1' sum (Lemmas J, J', E7): {t} = {float(t):.9f}; K' < {1 + float(t) + 5e-7:.6f}")
    for (pj, s, l) in sorted(detail, key=lambda z: -max(z[1], z[2]))[:6]: print("   group", pj, " silent branch", float(s), " loud branch", float(l), " exact:", s, l)
    t0, _, _, _ = sj.run(False); print(f"without Lemma E7 (pattern 7 at 1/1024): {float(t0):.9f}")
    kap = lambda q: Fr(2, 4**(q - 1)) / (1 - Fr(1, 2**(q - 1)))
    for name, cq in (("c_5 = kappa_5 = 1/120", {5: kap(5)}), ("c_5 = kappa_5, c_7 = kappa_7", {5: kap(5), 7: kap(7)}), ("c_q = kappa_q for q = 5, 7, 11, 13", {q: kap(q) for q in (5, 7, 11, 13)}),
                     ("c_5 = 0.0084", {5: Fr(84, 10000)}), ("c_5 = 0.0085", {5: Fr(85, 10000)}), ("c_5 = 0.0086", {5: Fr(86, 10000)}), ("c_5 = 0.0088", {5: Fr(88, 10000)}), ("c_5 = 0.0090 (no gain: above the weights)", {5: Fr(90, 10000)}), ("none (check)", {})):
        t, _, _, _ = sj.run(True, cq); print(f"  hypothesis {name}: sum = {float(t):.9f}, K' < {1 + float(t) + 5e-7:.6f}")
    print("for comparison: product of (1 + kappa_q) over primes 5..61 =", float(__import__('math').prod(1 + float(kap(q)) for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61))))
    P3 = (1 + kap(5)) * (1 + kap(7)) * (1 + kap(11)); print("(1 + kappa_5)(1 + kappa_7)(1 + kappa_11) =", P3, float(P3))
    P2 = (1 + kap(5)) * (1 + kap(7)); print("(1 + kappa_5)(1 + kappa_7) =", P2, float(P2))
