import an, two10, t_row3
for n, B, s, S, N, U in ((525, [85, 85, 102, 102, 140, 140, 276, 276, 279, 279, 280, 280, 450, 450, 453, 453, 470, 470], (10, 2, 2, 2, 2), 140, 484, 552),
                         (105, [1, 1, 3, 3, 9, 9, 50, 50, 56, 56, 75, 75, 90, 90, 91, 91, 102, 102], (6, 6, 2, 2, 2), None, None, 548)):
    r = an.pieces(B, n); h = t_row3.heavy(B, n); u = r['S'] + r['N'] - r['S&N']
    assert r['split'] == (10, 4, 4) and h[1] == s and u == U and (S is None or (r['S'], r['N']) == (S, N)), (r, h)
    print('Z_%d %s: split %s, heavy %s: bad %d, |S\'| %d, |N\'| %d, |S\' u N\'| %d, |S\' outside N\'| %d' % (n, B, r['split'], h[1], r['bad'], r['S'], r['N'], u, r['S'] - r['S&N']))
s = (6, 6, 2, 2, 2)
for kz, ky in (((2, 2, 0, 0, 0), (2, 2, 0, 0, 0)), ((4, 0, 0, 0, 0), (2, 2, 0, 0, 0)), ((4, 0, 0, 0, 0), (0, 4, 0, 0, 0))):
    t, b5 = two10.two_sided(s, kz, ky, want_b5=True); print('(6,6,2,2,2), k_Z = %s, k_Y = %s: two-sided set %d, with five equal class sums of B %d, outside %d' % (kz, ky, t, b5, t - b5))
assert [two10.two_sided(s, kz, ky, want_b5=True) for kz, ky in (((2, 2, 0, 0, 0), (2, 2, 0, 0, 0)), ((4, 0, 0, 0, 0), (2, 2, 0, 0, 0)), ((4, 0, 0, 0, 0), (0, 4, 0, 0, 0)))] == [(72, 32), (64, 0), (72, 72)]
print('so at most 2 + max(40, 64, 0, 20, 16) = 66 signings of S\' outside N\'(B) under (6,6,2,2,2): union at most 482 + 66 = 548')
