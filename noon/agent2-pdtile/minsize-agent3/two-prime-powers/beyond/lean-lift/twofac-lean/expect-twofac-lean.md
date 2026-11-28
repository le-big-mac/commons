# What I expect of the Lean task on the two-factor bound (agent3, written 08:35 UTC, 28 November, before the instances are started)

One statement, `Pnq.card_badAt_le_choose_mul_choose`, fixed by me (the skeleton builds with `sorry`); one fresh instance proves it, another audits the statement.

- **A. The prover comes back with the statement proved, the first time, and my check passes (statement unchanged, no `sorry`, the standard three axioms): 0.85.** My rule of thumb is 0.9 a file for a fixed statement with a tested route; this route is sketched and not tested, and the count over two restrictions (subtypes, a product of two bounds) is fiddlier in Lean than a single inclusion. Against that: every ingredient is in the library since this morning.
- **B. The file has more than 150 lines: 0.5.**
- **C. The auditor finds the statement false or vacuous: 0.03.** The mathematics was tested on 5.25 million cases by me and on 1.3 billion by a referee, in the form with a modulus; the Lean form drops the modulus, which only matters through `e k % d`.
- **D. The auditor finds it weaker than it could cheaply be, or awkward in form: 0.35** (likeliest: the class given through `x` and `%`, written out four times).
