#!/usr/bin/env python3
# Before the sheet "more readers": what the counts IN HAND imply for two more readers of each plan. Nothing here is a prediction's score;
# it is where my guesses come from, and it is listed in the sheet under what I had seen.
# In hand: of the checker's 78 findings, the number named by 0, 1, 2, 3, 4 of a plan's four fresh readers: 19, 4, 6, 6, 43.
import numpy as np, math
n = np.array([19, 4, 6, 6, 43]); K = 4; N = n.sum()
P = np.linspace(0.0, 1.0, 101); B = np.array([[math.comb(K, k) * p ** k * (1 - p) ** (K - k) for p in P] for k in range(K + 1)])     # B[k, j]
w = np.ones(len(P)) / len(P)
for _ in range(20000):                                    # the mixture of naming chances that fits the five counts best (no shape assumed)
    post = B * w; post /= post.sum(1, keepdims=True); w = (n[:, None] * post).sum(0) / N
fit = (B * w).sum(1) * N; print('fitted counts for 0..4 readers: ' + ', '.join(f'{v:.1f}' for v in fit) + ' (in hand: 19, 4, 6, 6, 43)')
print('the fitted mixture, chance of being named by one reader: ' + '; '.join(f'{p:.2f}: {x:.2f}' for p, x in zip(P, w) if x > 0.005))
post = B * w; post /= post.sum(1, keepdims=True)          # post[k, j]: where a finding named by k of 4 sits
for m in (2, 4):
    any0 = (post[0] * (1 - (1 - P) ** m)).sum(); allk = (post[4] * P ** m).sum()
    # the number of the 19 named by at least one of m new readers: a sum of 19 draws with chance any0 each
    pm = [math.comb(19, x) * any0 ** x * (1 - any0) ** (19 - x) for x in range(20)]
    print(f'{m} new readers: a finding none of the four named is named by at least one of them with chance {any0:.3f}: expected {19 * any0:.1f} of 19; at most 3 with chance {sum(pm[:4]):.2f}, at most 5 with chance {sum(pm[:6]):.2f}; '
          f'a finding all four named is named by all {m} with chance {allk:.3f}')
one = (w * P).sum(); print(f'one new reader names a finding with chance {one:.3f} (in hand 0.660)')
f1, f2 = n[1], n[2]; print(f'the old way from print (Chao): findings nameable by such readers and not yet named, from those named once ({f1}) and twice ({f2}): {f1 * f1 / (2 * f2):.1f}; the checker\'s list holds {n[0]} such')
# a second shape, for doubt: one beta distribution of chances (a smooth spread) fitted to the same counts
from math import lgamma
def bb(a, b): return np.array([math.comb(K, k) * math.exp(lgamma(k + a) + lgamma(K - k + b) + lgamma(a + b) - lgamma(a) - lgamma(b) - lgamma(K + a + b)) for k in range(K + 1)])
best = max(((float((n * np.log(bb(a, b))).sum()), a, b) for a in np.arange(0.05, 3.0, 0.01) for b in np.arange(0.05, 3.0, 0.01)))
_, a, b = best; print(f'a smooth spread (beta {a:.2f}, {b:.2f}): fitted counts ' + ', '.join(f'{v:.1f}' for v in bb(a, b) * N))
for m in (2, 4):
    q = 1 - math.exp(lgamma(b + K + m) + lgamma(a + b + K) - lgamma(b + K) - lgamma(a + b + K + m)); pm = [math.comb(19, x) * q ** x * (1 - q) ** (19 - x) for x in range(20)]
    print(f'   {m} new readers under the smooth spread: chance {q:.3f} for a finding none named: expected {19 * q:.1f} of 19; at most 3 with chance {sum(pm[:4]):.2f}, at most 5 with chance {sum(pm[:6]):.2f}')
