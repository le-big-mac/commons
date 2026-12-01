# Second look: the types of the pairs in the multiset with |III°| = 17712 and in the pair with |Pi| = 2992
# (type A: the signing of Y has not sum 0; type B: it has), and the pairs whose signing of X lies in N'(X).
import numpy as np
import rf_lib as L
import s2_pi as S

def show(name, n, X, Y):
    p, pm, Pi, Pim = S.pi_counts(n, X, Y)
    sy = L.sums_on(8, range(8))
    NpX = L.nprime(X, n)
    # O*(X): bad at some d with v_3(d) >= j_X, outside F_0
    jX = S.split_level(X, n)
    star = np.zeros(1024, dtype=bool)
    for d in L.divisors(n):
        if L.v3(d) >= jX:
            star |= L.bad_at(X, d)
    star &= ~L.bad_at(X, 1)
    for nm, M in (('Pi', Pi), ('Pi^-', Pim)):
        A = int(M[sy != 0].sum())
        B = int(M[sy == 0].sum())
        A_np = int(M[sy != 0][:, NpX].sum())
        B_np_out = int(M[sy == 0][:, NpX & ~star].sum())
        print(f'{name}: |{nm}| = {int(M.sum())} = {A} (type A; {A_np} of them with the signing of X in N\'(X)) + {B} (type B; '
              f'{B_np_out} of them with the signing of X in N\'(X) outside O*(X)); |N\'(X)| = {int(NpX.sum())}, |O*(X)| = {int(star.sum())}, '
              f'N\'(X) inside O*(X): {int((NpX & star).sum())}')

B = [0, 0, 4158, 4158, 8316, 8316, 3654, 3654, 5607, 5607, 7291, 7291, 7291, 5104, 4621, 4, 8026, 5839]
show('Remark C (3), Z_8505', 8505, B[:10], B[10:])
show('Remark C (2), Z_2297295', 2297295, [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244],
     [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120])
