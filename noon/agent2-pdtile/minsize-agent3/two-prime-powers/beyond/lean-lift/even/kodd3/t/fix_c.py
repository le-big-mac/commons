s = open('part_a.txt').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) >= 1, old[:70]
    s = s.replace(old, new)
rep("The largest share of the \"wrong\" parity met in my runs is (1/16)·∏f_p for primes from 5 on; I do not know the best constant, and the accounting does not need it.)",
    "The largest share of the \"wrong\" parity met in my runs for primes from 5 on is (3/32)·∏f_p on Z_35, (1/16)·∏f_p on Z_385, Z_455 and Z_5005, and (257/4096)·∏f_p by the tree formula; for three primes or more I do not know the best constant, and the accounting does not need it.)")
rep("Computed (exact fractions, `supermod.out`): Δ_pq(Q) > 0 for all pairs when Q is the set of the odd primes up to 23, and up to 37.",
    "Computed (exact fractions, `supermod.out`): Δ_pq(Q) > 0 for all pairs when Q is the set of the odd primes up to 23, up to 29, up to 31 and up to 37.")
rep("**a decoration that beats c* with P = 23 or P = 37 has at least two shared pairs among Σ_3, Σ_5, …, Σ_P** (for the other P the same computation would have to be run).",
    "**a decoration that beats c* with P ≤ 37 (that is, P = 23, 29, 31 or 37) has at least two shared pairs among Σ_3, Σ_5, …, Σ_P.**")
rep("The last sentence: with exactly one shared pair and P = 23 or P = 37, K_other(D)", "The last sentence: with exactly one shared pair and P ∈ {23, 29, 31, 37}, K_other(D)")
rep(". I computed Δ_pq(Q) for these two sets Q only; for another P the same computation has to be run. ∎", ". I computed Δ_pq(Q) for these four sets Q only. ∎")
rep("which holds in exact computation for every pair of odd primes up to 37; for several shared pairs and for larger primes I have no proof.",
    "which holds in exact computation for every pair of odd primes when Q is the set of the odd primes up to 23, 29, 31 or 37; for several shared pairs and for larger primes I have no proof.")
open('part_a.txt', 'w').write(s)
b = open('part_b.txt').read()
def repb(old, new):
    global b
    assert old in b, old[:70]
    b = b.replace(old, new)
repb("The largest \"wrong\" share met anywhere is 1/16 of ∏f_p (17/64 with the prime 3), so the bound 1/2 is never approached and a mistake of a factor less than 8 in the proof would not show in the tests.",
     "The largest \"wrong\" share met for primes from 5 on is 3/32 of ∏f_p (on Z_35; 17/64 on Z_105 and 3/16 on Z_1155, with the prime 3), so the bound 1/2 is never approached and a mistake of a factor up to 5 in the proof would not show in the tests.")
repb("The best constant of Theorem 2 for primes from 5 on (1/16 in the runs; Road B has 1/8 for two primes): not attempted.",
     "The best constant of Theorem 2 for three primes or more from 5 on (at most 1/16 in the counts of signings on Z_385, Z_455, Z_5005; for two primes Road B has 1/8, attained): not attempted.")
repb("Lemma 8's δ(P) was computed for P ≤ 47 and Δ_pq for two sets Q.", "Lemma 8's δ(P) was computed for P ≤ 47 and Δ_pq for four sets Q.")
repb("(in exact computation the ratio to the weight of the odd sets containing p and q is at least 0.9465 up to 37)", "(in exact computation, for Q the odd primes up to 23, 29, 31, 37, the ratio to the weight of the odd sets containing p and q is at least 0.9465)")
open('part_b.txt', 'w').write(b)
