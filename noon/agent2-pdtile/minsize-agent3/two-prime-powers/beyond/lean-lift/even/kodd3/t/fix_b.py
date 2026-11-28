s = open('part_a.txt').read()
def rep(old, new):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new)
rep("In the setting of Proposition S let e | L′ have two or more primes, all with rank 1 in its pattern or not, n = the number of its primes, Π_e := ∏_(p | e) f_p.",
    "In the setting of Proposition S let e | L′ be a divisor with n ≥ 2 primes (any levels), Π_e := ∏_(p | e) f_p.")
rep("The last sentence: with exactly one shared pair and P ≤ 37, K_other(D)", "The last sentence: with exactly one shared pair and P = 23 or P = 37, K_other(D)")
rep(" (for P < 37 use that K_Q is the family's value and the computation for the primes up to 23 and up to 37 only: **I computed Δ for these two sets Q only, so the sentence is proved for P = 23 and P = 37**, and for the other P between them it needs the same computation, which I did not run). ∎",
    ". I computed Δ_pq(Q) for these two sets Q only; for another P the same computation has to be run. ∎")
open('part_a.txt', 'w').write(s)
