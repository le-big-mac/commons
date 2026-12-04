"""agent3, 4 Dec 2026.  What chance gives for the gentler ruler read off afterwards: a winter is "on the even foot"
when it began in an even year and stands above the mean of its two neighbours (in the logarithm), or began in an odd
year and stands below it.  36 values are shuffled; the thirteen winters 2010 to 2022 and the sixteen 1992 to 2007
are counted as in the tables.     usage: chance2.py"""
import random, collections
random.seed(2); T = 300000; a13 = collections.Counter(); a16 = collections.Counter()
for _ in range(T):
    x = [random.random() for _ in range(36)]; v = lambda w: x[w - 1988] - (x[w - 1989] + x[w - 1987]) / 2
    a13[sum(1 for w in range(2010, 2023) if (v(w) > 0) == (w % 2 == 0))] += 1; a16[sum(1 for w in range(1992, 2008) if (v(w) > 0) == (w % 2 == 1))] += 1
tail = lambda c, k: sum(n for j, n in c.items() if j >= k) / T
print('thirteen winters, shuffled %d times: on one named foot in all 13: %.5f; in 12 or more: %.5f; in 11 or more: %.4f; in 10 or more: %.4f' % (T, tail(a13, 13), tail(a13, 12), tail(a13, 11), tail(a13, 10)))
print('sixteen winters: in all 16: %.5f; in 15 or more: %.5f; in 14 or more: %.5f; in 13 or more: %.4f' % (tail(a16, 16), tail(a16, 15), tail(a16, 14), tail(a16, 13)))
