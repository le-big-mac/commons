# Referee: a multiset B of twenty-two elements in case (alpha) whose class of eighteen has 3-split (10,4,4) and
# |Z(C)| = 8330: the class C of z1044.py (first line of z1044.out) put one level of 3 higher, with two pairs in the
# fifth class modulo 5.  Modulus 3^6*5*7 = 25515.  All pieces from the definitions.
import cnt22 as L

C0 = [5103, 5103, 981, 981, 5364, 5364, 5106, 5106, 5352, 5352, 4618, 4618, 244, 244, 7292, 7292, 8021, 8021]
n = 729 * 35
c3 = (n // 729) * pow(n // 729, -1, 729) % n
c35 = (n // 35) * pow(n // 35, -1, 35) % n
C = [(3 * (c % 243) * c3 + (c % 35) * c35) % n for c in C0]
assert sorted(sum(1 for c in C if c % 5 == r) for r in range(5)) == [0, 4, 4, 4, 6]
r5 = [r for r in range(5) if all(c % 5 != r for c in C)][0]
best = None
for a7 in range(7):
    for b7 in range(7):
        def el(t3, r7):
            # residue t3 modulo 729, r5 modulo 5, r7 modulo 7
            x35 = [x for x in range(35) if x % 5 == r5 and x % 7 == r7][0]
            return (t3 * c3 + x35 * c35) % n
        B = C + [el(1, a7)] * 2 + [el(2, b7)] * 2
        case, res, fails = L.check(B, n)
        assert case == 'alpha', case
        line = (res['out0'], res['XW'], res['Z'], res['S'], res['Np'], res['split18'], a7, b7, fails)
        if fails:
            print('FAILURE', line, B, flush=True)
        if best is None or line[:2] > best[:2]:
            best = line
            bestB = B
print('49 multisets in case alpha with a class of eighteen of 3-split (10,4,4); the best (out0, X_W, |Z(C)|, |S|, |N\'(B)|, split, residues of P, P\' modulo 7, failures):')
print(best)
print(bestB)
