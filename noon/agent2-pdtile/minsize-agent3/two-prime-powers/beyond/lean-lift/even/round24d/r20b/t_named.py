"""R20b: named multisets through frame24.analyse (every clause of the frame ASSERTED): U22's referee's multiset on Z_1785 on
which eta is not one-to-one on S (read from U22's text), and the planner's six multisets of pairs of sp24.py on Z_93555
(their residues as that program builds them), with the planner's counts ASSERTED (my counter against the planner's).
usage: t_named.py"""
import time
import cnt24b as c, frame24, struct24
t0 = time.time()
n = 1785
B = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394]
B, j0 = frame24.order_row(B, n); assert B[20:22] == [85, 49] and B[22:24] == [1715, 1394]
r = frame24.analyse(B, n, j0)
print('U22\'s referee\'s multiset on Z_1785: B modulo 5 %s; |S| = %d, eta takes %d values on S, %d of them twice; |N\'(A)| = %d, |Exc(A)| = %d, with opposite signs on P: %d; eta\': %d values, %d twice; T %d, W %d, N\' %d; Bad minus F_0: %d; divisors e of S: %s' % (
    struct24.sizes(B, 5), r['S'], r['eta_values_A'], r['eta_twice_A'], r['NA'], r['ExcA'], r['ExcPA'], r['eta_values_A2'], r['eta_twice_A2'], r['T'], r['W'], r['Np'], r['out_F0'], r['S_divisors']))
assert r['S'] == 7202 and r['eta_values_A'] == 7200 and r['eta_twice_A'] == 2
print('ASSERTED: |S| = 7202 = 7200 values of eta + 2 taken twice (the referee\'s count), and every clause of the frame')
C = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; P, P2 = 45826, 65846; n = 93555
CASES = [
 ('A1 (8,4,4,4,4), P u P\' a class of four', {P: 1, P2: 1}, [4, 0, 2, 2, 2], 7682, 3205646),
 ('A2 (8,4,4,4,4), both pairs inside the eight', {P: 0, P2: 0}, [2, 2, 2, 2, 2], 4106, 3202070),
 ('A3 (10,4,4,4,2), P u P\' a class of four', {P: 1, P2: 1}, [5, 0, 2, 2, 1], 7234, 3203350),
 ('A4 (10,4,4,4,2), both pairs inside the ten', {P: 0, P2: 0}, [3, 2, 2, 2, 1], 3842, 3199958),
 ('A5 (6,6,6,4,2), both pairs inside one six', {P: 0, P2: 0}, [1, 3, 3, 2, 1], 4114, 3200350),
 ('A6 (6,6,4,4,4), P in a six, P\' in a four', {P: 0, P2: 2}, [2, 3, 1, 2, 2], 514, 3198622)]
for name, r5, counts, expS, exptot in CASES:
    r5 = dict(r5); k = 0
    for cls, cnt in enumerate(counts):
        for _ in range(cnt): r5[C[k]] = cls; k += 1
    assert k == 10
    pr = [c.crt([p % 243, r5[p], p % 7, p % 11], [243, 5, 7, 11]) for p in C + [P, P2]]
    B = [x for x in pr for _ in (0, 1)]
    B, j0 = frame24.order_row(B, n)
    r = frame24.analyse(B, n, j0)
    extra = ''
    if struct24.sizes(B, 5) == [6, 6, 4, 4, 4]:
        out = struct24.check(r); extra = ' | struct24.check: placement %s, all its clauses hold' % out['pl']
    print('%s: %d bad signings; T %d + S %d + W %d + N\' %d; X_W %d, |Z(C)| %d; eta twice %d%s' % (name, r['total'], r['T'], r['S'], r['W'], r['Np'], r['XW'], r['ZC'], r['eta_twice_A'], extra), flush=True)
    assert r['S'] == expS and r['total'] == exptot
print('ASSERTED: the planner\'s six values of |S| and six totals; every clause of the frame on all seven multisets; %.0f s' % (time.time() - t0))
