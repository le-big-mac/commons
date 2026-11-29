from eng import values, share_bad
import odd
for P, L, D in (((3,), 3, [1, 2]), ((3, 5), 15, [5, 10, 3, 6, 9, 12]), ((3, 5, 7), 105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90]), ((3, 7), 21, [7, 14, 3, 6, 9, 12, 15, 18])):
    c1, r1 = values(D, L); c2, r2 = odd.counts(P)
    print(P, 'counts by the closed form = counts by listing all signings:', c1 == c2 and r1 == r2)
c, r = odd.counts((3, 5, 7, 11, 13)); print('five primes: r =', r, 'sum of counts / 2^r =', sum(c.values()) / 2 ** r, ' share(41) agrees with bad_count:', share_bad(c, r, 41) == odd.share((3, 5, 7, 11, 13), 41))
