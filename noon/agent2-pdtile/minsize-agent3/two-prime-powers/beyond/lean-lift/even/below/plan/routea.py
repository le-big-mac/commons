# Route A: the threshold that the proof of Theorem L (limits.md, part 3) gives when its constants are followed as written,
# with K_even <= 1.182175 and the numbers of root/one's part 4 (cnt(N) for N <= 21 and the total Sigma_h < 2.62509).
# Floating point; an estimate in powers of ten, not a statement.
from math import sqrt, pi, log2, ceil
cnt = {3: 1, 5: 3, 7: 6, 9: 8, 11: 17, 13: 47, 15: 42, 17: 97, 19: 218, 21: 260}
SIG = 2.62509; K = 1.182175; ROOM = sqrt(pi / 2)       # 1/(sqrt(m) c_m) >= sqrt(pi/2)
primes = [3, 5, 7, 11, 13, 17, 19]
head = 0.0; M0 = 0
print("share of the room: sqrt(pi/2) - K_even = %.5f; three epsilons must fit in it: eps < %.5f" % (ROOM - K, (ROOM - K) / 3))
for N0 in sorted(cnt):
    head += cnt[N0] * sqrt(N0) * 2.0 ** (-(N0 - 2)); M0 += cnt[N0]
    tail = SIG - head                                   # upper bound for the far patterns, N(d*) > N0
    if tail >= (ROOM - K) / 3: 
        print(f"N0 = {N0}: the far patterns may weigh up to {tail:.4f}: too much"); continue
    # choose eps between tail and (ROOM-K)/3; the factor sqrt((m+2)/(m-R)) must fit into what is left
    best = None
    for i in range(1, 200):
        eps = tail + (((ROOM - K) / 3) - tail) * i / 200
        left = (ROOM - 3 * eps) / K                     # need sqrt((m+2)/(m-R)) <= left
        if left <= 1: continue
        delta = eps / M0
        t = ceil(8 / (pi * delta ** 2))                 # 2 c_t < delta with c_t <= sqrt(2/(pi t))
        R = M0 * t
        m_a = (left ** 2 * R + 2) / (left ** 2 - 1)     # from (m+2)/(m-R) <= left^2
        R0 = 1
        for p in primes:
            if p <= N0: R0 *= p
        m_b = t * R0 * 60.0                             # 2^(-m/(t R0)) < delta*sqrt(2/(pi(m+2))): start, then iterate
        for _ in range(50): m_b = t * R0 * log2(1 / (delta * sqrt(2 / (pi * (m_b + 2)))))
        cand = (max(m_a, m_b), eps, t, R, m_a, m_b)
        if best is None or cand < best: best = cand
    m, eps, t, R, m_a, m_b = best
    print(f"N0 = {N0}: far patterns < {tail:.4f}; M0 = {M0} patterns; best eps = {eps:.4f}: t = {t:.3g}, R = M0*t = {R:.3g}; "
          f"m >= {m_a:.3g} (heavy factor) and m >= {m_b:.3g} (many cells): threshold about {m:.2g}")
# one pattern alone (d = 3), tolerance delta: the least t with 2 c_t < delta, and m >= about 50 t
for delta in (0.02, 0.01, 0.005):
    t = ceil(8 / (pi * delta ** 2)); left = (ROOM - 3 * delta) / K
    print(f"one pattern only, tolerance {delta}: t = {t}, and (m+2)/(m-t) <= {left**2:.4f} needs m >= {(left**2 * t + 2) / (left**2 - 1):.3g}")
