s = open('part1.md').read()
a = "For a + ≥ 1: D_t"; assert a in s; s = s.replace(a, "For a ≥ 1: D_t")
a = "its event A_e is empty (s_1 = s_2 = 0 on E_1)"; assert a in s
s = s.replace(a, "its event A_e is empty (its E_1 says that the sums of the two top classes are equal, and one of them is the empty sum 0)")
a = "The constant 1/2 is attained: {1, 2} on Z_3.)"; assert a in s
s = s.replace(a, "E N = 1/2 for {1, 2} on Z_3, i = 1, 𝓜 = {1}: the bound is within σ₀ of the best possible.)")
open('part1.md', 'w').write(s); print("ok")
