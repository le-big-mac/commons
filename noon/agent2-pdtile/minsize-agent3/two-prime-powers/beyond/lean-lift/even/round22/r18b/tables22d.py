"""R18b, after the reports: the sums of Theorem R22-U (f), against Theorem R22 (vi), condition by condition."""
NU = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}   # N22 (b)
H = 10254; XC4 = 4 * 172
ht = [H - NU[s] for s in sorted(NU)]
assert ht == [2732, 3120, 3012, 3110], ht
assert 2026 + XC4 == 2714 and all(2714 <= v for v in ht) and min(ht) - 2714 == 18
assert H - XC4 - 2178 == 7388 and 6780 + 120 == 6900 <= 7388
assert H - XC4 - 2180 == 7386 and 6780 <= 7386
assert 2178 + XC4 + 6780 == 9646 and 2178 + 120 + XC4 + 6780 == 9766 <= H
print('(H-T): 10254 - nu_s =', ht, '; 2026 + 688 =', 2026 + XC4, '; least room', min(ht) - 2714)
print('(H-N) with (H-E), first form: 10254 - 688 - 2178 =', H - XC4 - 2178, '; X + xi = 6780 + 120 =', 6780 + 120)
print('the clause of the second referee\'s change 1: 10254 - 688 - 2180 =', H - XC4 - 2180, '; 6780 is below it')
print('sums: 2178 + 688 + 6780 =', 2178 + XC4 + 6780, '; 2178 + 120 + 688 + 6780 =', 2178 + 120 + XC4 + 6780)
