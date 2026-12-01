import random, numpy as np, refcnt as R
rnd = random.Random(5)
tot = 0
for n in [45, 81, 135, 189, 315, 405, 945, 1215, 2835]:
    M = R.Mod(n)
    for _ in range(40):
        m = rnd.choice([4, 6, 7, 8, 10])
        pal = [rnd.randrange(n) for _ in range(rnd.choice([2, 3, 5]))]
        A = [rnd.choice(pal) + rnd.choice([0, 0, n // 3, n // 5 if n % 5 == 0 else 0, n // 9]) for _ in range(m)]
        A = [a % n for a in A]
        a = R.masks(M, A); f = R.float_check(M, A)
        assert np.array_equal(a, f), (n, A)
        tot += 1
M = R.Mod(45); S = R.Stat(M, [2,9,15,18,20,21,22,31,33,39]); print("N1's ten on Z_45: bad", S.nbad, "O", S.nO, "N'", S.nNp, "split", S.j, S.sp, "Zge", S.nZge)
M = R.Mod(945); S = R.Stat(M, [97,97,127,127,298,298,469,469,481,481,500,500,870,870]); print("T14's fourteen on Z_945: bad", S.nbad, "O", S.nO, "N'", S.nNp, "split", S.j, S.sp)
K = R.Stat(M, [0]*6); print("with six equal: pairs", R.pair_count(S, K))
print("exact masks equal to floating check on", tot, "multisets")
