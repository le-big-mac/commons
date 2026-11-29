import sys
s = open('part1.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep(" So t_1 + u_3° ≥ E#T is bounded by 1/8 + s/4 for every uncrossed first layer of two pairs (E1's Lemma 3 gives 1/8 + T3S, a sum of weights over patterns; s/4 < T3S as soon as s < 0.014841).",
    " So for two pairs the two terms t_1 + u_3 of Theorem 2 (a) may be replaced by E#T (Lemma 1 (i)), and E#T ≤ 1/8 + s/4 for every uncrossed first layer of two pairs (E1's Lemma 3 gives 1/8 + T3S, a sum of weights over patterns; s/4 < T3S as soon as s < 0.014841).")
rep("(no decoration of at most 15 elements met has a value at 3 or new at a divisor 3m that is also a value at a divisor prime to 3; by the differences v_3 − v_1 = 3σ_1 and v_q − v_1 = q·w with w even, such a coincidence between 3 and a prime q ≥ 5 needs |σ_1| ≥ 10)",
    "(no decoration of at most 15 elements met has a value at 3 or new at a divisor 3m that is also a value at a divisor prime to 3; for instance v_3 = v_q for a prime q ≥ 5 needs |σ_1| ≥ 10, because v_3 − v_1 = 3σ_1 with σ_1 even and v_q − v_1 = q·w, w the common sum of the nonzero classes modulo q)")
rep("And **for every s with K′ ≤ 1 + s: K_even ≤ 1 + max(s + 0.172903604, θ(s))**, θ(s) the least κ at which all rows other than (2, 2) pass (it is the row (6, 10) for the four s: 0.188039, 0.182834, 0.181620, 0.180995, each rounded up); the two are equal near s = 0.0106. In all four lines κ_3 is the floor 0.176773,",
    "In all four lines the solution is **κ = max(s + 0.172903604, θ(s)), κ_3 = 0.176773**: θ(s) is the least κ at which all rows other than (2, 2) pass (it is the fixed point of the row (6, 10): 0.188039, 0.182826, 0.181599, 0.180967 for the four s, each rounded up; the two terms are equal near s = 0.0107, by interpolation between two of the four runs), and s + 0.172903604 is s + 1/8 + T3S + 0.176773/4. The number κ_3 is the floor 0.176773,")
rep("With s = NO3 the program gives Theorem W's fixed point again: @CHECKNO3@.)", "With s = NO3 the program gives Theorem W's fixed point again, 0.191096662903, and the combination text's rows at it; `table-s-NO3.out`.)")
rep("(begun @START@ UTC, closed @CLOSE@ UTC, both by the clock of the machine)", "(begun 01:02 UTC, the clock at my first command; closed " + sys.argv[1] + " UTC by `date`)")
open('part1.md', 'w').write(s)
t = open('part2.md').read()
open('result.md', 'w').write(s + t)
print(len(s) + len(t), 'characters;', (s + t).count('@'), 'placeholders left')
