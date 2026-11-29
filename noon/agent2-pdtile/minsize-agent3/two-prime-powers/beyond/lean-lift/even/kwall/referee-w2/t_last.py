from ev import *
for name, D, d in (('X6', [7, 10, 25, 28, 35, 35, 40, 49, 55, 85, 91, 100], 105), ('X4', [5, 7, 20, 21, 28, 42, 49, 50, 63, 65, 80, 84, 91, 95], 105),
                   ('15 elements', [7, 10, 15, 25, 28, 35, 40, 49, 50, 55, 70, 85, 85, 91, 100], 105)):
    r = len(D); m = d // 3
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    tot, e0, e1 = direct(D, d)
    F = [b % m for b in D if b % 3 != 2]
    print(name, sorted(D), 'on Z_%d' % d, 'r =', r, '(n_0, n_1, n_2) =', n, 'P(E) =', Fr(tot, 2 ** r), 'P(E0) =', Fr(e0, 2 ** r), 'P(E1) =', Fr(e1, 2 ** r),
          '(1/4) P(v_m(F) new at m, parity) =', Fr(pnew_direct(F, m), 2 ** len(F)) / 4)
