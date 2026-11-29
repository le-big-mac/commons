"""Joint A (2): the number behind "adding H(11, kappa_11) and H(13, kappa_13): 1.009271".
A RERUN of role P2's own programs (p2/sums_joint.py, sums_joint2.py, imported, not rewritten), with more digits
and the exact fraction; run with -B so that no compiled file is written in p2/.  Not an independent computation."""
import sys
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/agent3/lean/lift-check/even/kpairs/p2")
import sums_joint as sj
import sums_joint2  # sets sj.W_alpha to the Lemma J' form for (5, 7)

def kap(q): return Fr(2, 4**(q - 1)) / (1 - Fr(1, 2**(q - 1)))
def dec(x, n=15):
    # truncated decimal of a nonnegative fraction
    s = x.numerator * 10**n // x.denominator
    t = str(s).rjust(n + 1, "0")
    return t[:-n] + "." + t[-n:]

print("kappa_5 =", kap(5), " kappa_7 =", kap(7), " kappa_11 =", kap(11), " kappa_13 =", kap(13))
for name, cq in (("none", {}), ("5", {5: kap(5)}), ("5, 7", {5: kap(5), 7: kap(7)}), ("5, 7, 11", {q: kap(q) for q in (5, 7, 11)}),
                 ("5, 7, 11, 13", {q: kap(q) for q in (5, 7, 11, 13)}), ("5..31 (all nine primes with listed patterns)", {q: kap(q) for q in (5, 7, 11, 13, 17, 19, 23, 29, 31)})):
    t, _, _, _ = sj.run(True, cq)
    print(f"hypotheses H(q, kappa_q) for q = {name}: sum = {dec(t)} (truncated)", " < 0.009271:", t < Fr(9271, 10**6), " < 0.009281:", t < Fr(9281, 10**6), " < 0.009809:", t < Fr(9809, 10**6))
    if name == "5, 7, 11, 13": print("   exact:", t)
# the constant of Theorem 2: sum - c_5 on the interval
for c in (kap(5), Fr(84, 10000), Fr(88, 10000)):
    t, _, _, _ = sj.run(True, {5: c}); print("c_5 =", dec(c), " sum - c_5 =", dec(t - c))
