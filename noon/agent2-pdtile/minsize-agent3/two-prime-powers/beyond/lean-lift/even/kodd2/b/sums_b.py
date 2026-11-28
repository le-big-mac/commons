"""The numbers of Road B, in exact fractions, every decimal rounded against me (upper bounds up, lower bounds down).
f_p = 2^-(p-2); h_p = (1/2) 4^-(p-2) / (2^(p-1) - 1); J(p, g) = 1 + floor((g-1)/(p-1)).
Tail of the primes above 199: sum over odd n >= 201 of 2^-(n-2) = (4/3) 2^-199 =: tau."""
from fractions import Fraction as Fr
from math import floor
def up(x, n=12): return float(Fr(int(x * 10**n) + 1, 10**n))
def dn(x, n=12): return float(Fr(int(x * 10**n), 10**n))
def isprime(n): return n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))
PR = [p for p in range(5, 200) if isprime(p)]
f = {p: Fr(1, 2**(p - 2)) for p in PR}
tau = Fr(4, 3) / 2**199
A5_lo = sum(f.values()); A5_up = A5_lo + tau
H_up = sum(Fr(1, 2) * Fr(1, 4**(p - 2)) / (2**(p - 1) - 1) for p in PR) + tau
P2_lo = Fr(0); s = Fr(0)
for p in PR: P2_lo += s * f[p]; s += f[p]
P2_up = P2_lo + A5_up * tau        # pairs with the larger prime above 199
assert A5_up < Fr(16, 100)
# h(p, q) = sum over (a, b) != (0, 0) of min(2^-a(p-1), 2^-b(q-1)) (a, b = ranks minus one); largest at (5, 7)
def h_up(p, q, N=40):
    x, y = Fr(1, 2**(p - 1)), Fr(1, 2**(q - 1))
    tot = sum(min(x**a, y**b) for a in range(N + 1) for b in range(N + 1)) - 1
    tail = sum((a + 3) * Fr(1, 16)**a for a in range(N + 1, N + 60)) * 2 + sum((2 * b + 3) * Fr(1, 64)**b for b in range(N + 1, N + 60)) * 2
    return tot + tail              # the tails are for (5, 7); for larger primes the terms are smaller
h57 = h_up(5, 7)
print('h(5,7) <', up(h57), ' so 1/4 + h <', up(Fr(1, 4) + h57), ' and 9/32 + h <', up(Fr(9, 32) + h57), ' (both must be <= 1/2)')
assert Fr(9, 32) + h57 < Fr(1, 2) and Fr(1, 4) + h57 < Fr(1, 2)
print('h(5,11) <', up(h_up(5, 11)), ' h(7,11) <', up(h_up(7, 11)))
# sums over patterns without 3, by the number of primes: summation by parts over odd g
G0 = 301
C0 = C3 = Fr(0)
for g in range(1, G0 + 1, 2):
    x = [(1 + (g - 1) // (p - 1)) * f[p] for p in PR]
    Pi = Fr(1); e1 = Fr(0); e2 = Fr(0)
    for xp in x: Pi *= 1 + xp; e2 += e1 * xp; e1 += xp
    big = Pi * 2 * g * tau                      # patterns with a prime above 199: Pi * (exp(g tau) - 1) <= Pi * 2 g tau
    w = Fr(3, 4) / 2**(g - 1)
    C0 += w * (Pi - 1 - e1 + big); C3 += w * (Pi - 1 - e1 - e2 + big)
gtail = Fr(3, 2) * Fr(59, 100)**(G0 + 2) / (1 - Fr(59, 100))   # g > G0: F(g) <= exp(0.16 g) < 1.18^g, 2 (1.18/2)^g
C0 += gtail; C3 += gtail
PiAll_up = Fr(1)
for p in PR: PiAll_up *= 1 + f[p]
PiAll_up *= 1 + 2 * tau
SQ3_up = PiAll_up - 1 - A5_lo - P2_lo            # squarefree patterns with three primes or more (upper bound)
print('A_5 <', up(A5_up), ' H <', up(H_up), ' sum over pairs of f_p f_q: between', dn(P2_lo), 'and', up(P2_up), ' half of it <', up(P2_up / 2))
print('C_0 (two primes or more, without 3) <', up(C0), '  [the text: 0.004731339]')
print('C_3 (three primes or more, without 3) <', up(C3), ' of which squarefree <', up(SQ3_up), ' and with a rank >= 2 <', up(C3 - (SQ3_up - 3 * tau)))
print('patterns with exactly two primes and some rank >= 2: C_0 - C_3 - pairs <', up(C0 - P2_lo - (C3 - 2 * gtail - Fr(1, 10**40))), ' (removed by Theorem P)')
old = Fr(1, 2) + A5_up + H_up + C0 - P2_lo / 2
new = Fr(1, 2) + A5_up + H_up + P2_up / 2 + C3
newnoH = Fr(1, 2) + A5_up + P2_up / 2 + C3
sqf = Fr(1, 2) + PiAll_up - 1 - P2_lo / 2
print('bound of shape (S11) in the text: 1/2 + A_5 + H + C_0 - corr_S <', up(old))
print('with Theorem P:                  1/2 + A_5 + H + (1/2) pairs + C_3 <', up(new))
print('with Theorem P and WITHOUT H (only if H is removed by another proof): 1/2 + A_5 + (1/2) pairs + C_3 <', up(newnoH))
print('squarefree bound (referee B):    1/2 + prod(1 + f_p) - 1 - corr_S <', up(sqf), '; the difference to the line above <', up(newnoH - (Fr(1, 2) + A5_lo + P2_lo / 2 + SQ3_up - 3 * tau)))
print('sqrt(2/pi) * bounds: <', up(Fr(797884561, 10**9) * new, 9), 'and <', up(Fr(797884561, 10**9) * newnoH, 9))
# NOT a bound (no tail): the sum h_S of 2^-(G-1) over the rank vectors other than (1, ..., 1), for S = all primes from 5 to 397,
# by parts: sum over odd g <= 399 of (3/4) 2^-(g-1) (N(g) - 1), N(g) = prod over the primes 5 <= pi <= g of J(pi, g)
PR2 = [p for p in range(5, 400) if isprime(p)]
hs = Fr(0)
for g in range(3, 400, 2):
    N = 1
    for p in PR2:
        if p <= g: N *= 1 + (g - 1) // (p - 1)
    hs += Fr(3, 4) / 2**(g - 1) * (N - 1)
print('partial sum (g <= 399, no tail, not a bound) of h_S for S = all primes from 5 on:', float(hs))
