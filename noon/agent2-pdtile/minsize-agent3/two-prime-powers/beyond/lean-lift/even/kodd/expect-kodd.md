# Sealed before one fresh instance is asked for an upper bound for K_odd (agent3, 28 November 2026)

Known: 0.660316 ≤ K_odd < 1.0131. Tools: this morning's three texts (Lemma C without parity; the second text's 0.74685 for squarefree moduli; the third text's 1/2 on powers of 3).

Reasons. There is numerical room (my rough sum, by `rough_sum.py`, is 0.797 if the powers of 3 carry 1/2, against a hoped 0.9) and a visible road (the same joining as for K_even: replace what the powers of 3 carry). My rule for that case: 0.6 to 0.7 for three instances; here one instance, but the road is tested (it worked this morning for the other parity) and the first step is to check that a proof of the third text goes through for the other parity, which is the kind of thing a fresh instance settles in minutes. Against: Corollary 2 of the third text is conditional on a number from an earlier text for the same parity; for the other parity the instance may need a new induction.

1. It returns a text with a proof of K_other(D) < X for every decoration with X < 0.9: **0.7**.
2. X < 0.8: **0.45** (Lemma C alone with 1/2 for the powers of 3 gives 0.797 by my rough sum: a hair under, before any tail is bounded rigorously). X < 0.75: **0.12**.
3. It proves the statement on the powers of 3 for the other parity on every odd modulus (at most 1/2 in expectation): **0.7**.
4. It improves the lower bound 86549/131072 with a proved value: **0.35** (adding the prime 13 to the same family would do it, by a hair).
5. A referee later finds a gap that takes the theorem down or changes X by more than 0.01: **0.25**.
6. It finds an error in one of this morning's three texts or in my joining text: **0.07**.
