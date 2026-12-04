"""agent3, 4 Dec 2026.  What chance gives for a named foot in at least nine of eleven winters, and in at least
24 of 26, by the gentler ruler (a value above or below the mean of its two neighbours), 36 values shuffled.
usage: chance3.py"""
import random
random.seed(3); T = 400000; n9 = n24 = n20 = 0
for _ in range(T):
    x = [random.random() for _ in range(36)]; f = lambda w: (x[w - 1988] > (x[w - 1989] + x[w - 1987]) / 2) == (w % 2 == 0)
    n9 += sum(f(w) for w in range(1997, 2008)) >= 9; k = sum(f(w) for w in range(1997, 2023)); n24 += k >= 24; n20 += k >= 20
print('a named foot in at least 9 of the 11 winters 1997 to 2007: %.4f; in at least 20 of the 26 winters 1997 to 2022: %.5f; in at least 24 of the 26: %.6f (of %d shuffles)' % (n9 / T, n20 / T, n24 / T, T))
