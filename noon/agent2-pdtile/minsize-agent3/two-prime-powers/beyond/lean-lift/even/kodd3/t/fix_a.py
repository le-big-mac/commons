import re
s = open('part_a.txt').read()
old = "I expect that the loss always exceeds the gain (§6, §7: loss at least (1/2)·f_p·f_q, gain at most about 0.02·f_p·f_q by the count of Lemma 8), and in 5,880 + 3,134 + 3,060 decorations with shared singles on Z_105, Z_165, Z_385 none came near the family (§3); but I have no proof."
assert old in s
new = "For ONE shared pair this is reduced to an inequality about the family alone, Δ_pq(Q) ≥ 0 (Proposition 9), which holds in exact computation for every pair of odd primes up to 37; for several shared pairs and for larger primes I have no proof. In the runs of `t_share.py` (§3; evidence, no theorem) no decoration with a shared single on Z_105, Z_165 or Z_385 is above the family, and the best ones are below it by exactly the weight of the odd sets that contain the two sharing primes (1/512, 1/8192, 1/131072)."
s = s.replace(old, new)
old2 = "**Not proved.** K_odd = c*."
assert old2 in s
add9 = """>
> **(9) Proposition 9 (exactly one shared pair).** In the setting of (7), let Q := S ∪ {3}, Σ_3 := {b_1, b_2}, and suppose that exactly one pair p ≠ q of Q has Σ_p ∩ Σ_q ≠ ∅. Then the bound of Proposition 7 holds with K_Q − Δ_pq(Q) in place of K_Q, where Δ_pq(Q) := K_Q − K_(Q∖{p}) − K_(Q∖{q}) + K_(Q∖{p, q}) is a number of the family alone. Computed (exact fractions, `supermod.out`): Δ_pq(Q) > 0 for all pairs when Q is the set of the odd primes up to 23, and up to 37. So, with (8): **a decoration that beats c* with P ≤ 37 has at least two shared pairs among Σ_3, Σ_5, …, Σ_P.** (Not proved: Δ_pq(Q) ≥ 0 in general, and the case of several shared pairs.)

"""
s = s.replace(old2, add9 + old2, 1)
# the proof of Proposition 9, appended to 2.7
proof9 = """*Proposition 9.* By (6)(a), (b), (c) the values of D met at divisors composed of 3 and S lie in { v_1 + Σ_(p ∈ T) e_p p : T ⊆ F̂, T aligned }, and an aligned T does not contain both p and q. Let V_p, V_q, V_0 be the sets of the sums over the odd-sized T ⊆ F̂ without q, without p, without both. The values of the other parity in question lie in V_p ∪ V_q, and #(V_p ∪ V_q) ≤ #V_p + #V_q − #V_0 because V_0 ⊆ V_p ∩ V_q. On Q ∖ {q} no two of the sets Σ meet, so the flat primes and signs there have the family's law and E #V_p = K_(Q∖{q}); likewise E #V_q = K_(Q∖{p}), E #V_0 = K_(Q∖{p,q}). The rest of the proof of Proposition 7 is unchanged. The last sentence: with exactly one shared pair and P ≤ 37, K_other(D) ≤ K_P − Δ_pq + NC_∞ − NC(S) − f_(P⁺)/4 = c* + δ(P) − f_(P⁺)/4 − Δ_pq < c* (for P < 37 use that K_Q is the family's value and the computation for the primes up to 23 and up to 37 only: **I computed Δ for these two sets Q only, so the sentence is proved for P = 23 and P = 37**, and for the other P between them it needs the same computation, which I did not run). ∎

"""
s = s.rstrip('\n') + '\n\n' + proof9
# make the statement match what was computed
s = s.replace("**a decoration that beats c* with P ≤ 37 has at least two shared pairs among Σ_3, Σ_5, …, Σ_P.**", "**a decoration that beats c* with P = 23 or P = 37 has at least two shared pairs among Σ_3, Σ_5, …, Σ_P** (for the other P the same computation would have to be run).")
open('part_a.txt', 'w').write(s)
print('ok', len(s))
