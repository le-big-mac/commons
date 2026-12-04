"""agent3, 4 Dec 2026.  What chance alone gives for the thresholds of expectations-2.md: a given winter (not the
first or last) is a peak of a shuffled series one time in three; winters two apart are taken as independent, and a
shuffle of 36 values checks that.     usage: chance.py"""
import math, random
def tail(n, k, p=1 / 3): return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))
print('at least 5 of 7 named winters are peaks: %.3f' % tail(7, 5)); print('at most 3 of 7 named winters are peaks: %.3f' % (1 - tail(7, 4))); print('at least 5 of 8: %.3f' % tail(8, 5))
random.seed(1); n5 = n3 = 0; T = 200000
for _ in range(T):
    x = [random.random() for _ in range(36)]; k = sum(1 for i in range(22, 35, 2) if x[i] > x[i - 1] and x[i] > x[i + 1]); n5 += k >= 5; n3 += k <= 3
print('by shuffling 36 values %d times: at least 5 of 7: %.3f; at most 3 of 7: %.3f' % (T, n5 / T, n3 / T))
