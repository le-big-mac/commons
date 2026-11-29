import io
s = open('result.md', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep("among 1,680 further decorations on Z_35 with at most 20 elements met in a hill climb the largest K_same is again that of (a).",
    "among the 1,680 decorations on Z_35 with at most 20 elements met in a hill climb (which aimed at P(N_35), not at K_same) the largest K_same is again that of (a).")
rep("I have not determined it (with the prime 13 the relation 5 + 13 = 7 + 11 produces coincidences; they concern signings where four chains have two values at once, a share below 10⁻¹⁷, so the first seven decimals 1.0088355 would stand if the factor of 13 survives up to that).",
    "I have not determined it: with the prime 13 the relation 5 + 13 = 7 + 11 produces coincidences, so the second text's Theorem A does not apply as it stands; they concern signings at which the four chains for 5, 7, 11, 13 have two values at once, a share of κ_5κ_7κ_11κ_13 < 10⁻¹⁷, and I expect, without having checked it, that the supremum over products differs from ∏(1 + κ_q) by less than 10⁻¹⁶.")
rep("- **The sums**: §2.6; `sums_p2.out` is not kept as a file, its numbers are in `sums_joint.out` (first lines).",
    "- **The sums**: §2.6; `sums_p2.out` (the base weights: 1,961 patterns without 3 with N ≤ 33, sum 0.0146121 before the tails, the powers of 5 at 0.0088847, the largest terms), `sums_joint.out` (Lemma J alone), `sums_joint2.out` (with J′).")
rep("k ≥ 4; a ≥ 2 with a positive case in the role p = 5 on Z_175 only through structures A to C′ (the list of largest ratios shows (5, 2, 7, 1) and (7, 2, 5, 1)); Lemma E7 by enumeration (only its constant); Theorem 2 (arithmetic only).",
    "k ≥ 4 (no positive case); positive cases with a ≥ 2 occur (the lists of largest ratios show (5, 2, 7, 1) and (7, 2, 5, 1)), but their number was not counted separately; Lemma E7 by enumeration (only its constant); Theorem 2 (arithmetic only).")
open('result.md', 'w', encoding='utf-8').write(s)
print("ok")
