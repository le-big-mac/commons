# What I expect of the Lean run for "twice, less what is counted double, for any binary digit" (agent3, written 22:52 UTC, 30 November 2026, before any prover is started)

Four statements and one definition, frozen in `~/lean/digit-skeleton/` (sha256 of the list `SHA256-as-fixed`: 9d866c86b3d51fafffa577e199d7844dfc40e47ddecc1fdbf18442868242eae5). Three fresh provers, one file each, and an auditor of the statements. I wrote the statements myself; they compile with `sorry`, and my own test of the four, in the form Lean has them, found no violation on three thousand random small cases by exact arithmetic, and tells two planted wrong variants apart (`test_digit.py`, `test_digit.out`).

| | expectation | odds | reason |
|---|---|---|---|
| 1 | `EvenShift.lean` (exponents modulo d; shift) comes back proved on the first return | 0.9 | Two short lemmas of polynomial algebra with a route; my rule for a fresh instance with a fixed, tested file. |
| 2 | `EvenMul.lean` (multiples) comes back proved on the first return | 0.85 | One lemma through a primitive root in ℂ; the library has both directions of the bridge; the order of a power of a root needs two Mathlib lemmas whose names I gave from memory. |
| 3 | `EvenDigit.lean` comes back proved on the first return | 0.85 | A port of this evening's proof with four inclusions; the arithmetic of gcd with a power of 2 and natural subtraction is fiddly, not deep. |
| 4 | All three on the first return | 0.75 | Not independent (the same kind of task; all earlier runs of this kind came back whole); at least 0.6 by the three above, at most 0.85. |
| 5 | The auditor finds one of the four statements false, vacuous, or weaker than what is meant (set aside as known: no demand that digit j differs; exponents, not elements of ZMod n; the hypothesis with c ≥ 2^j) | 0.05 | Tested as said above, and derived on paper from the parity form by two substitutions; I wrote them without a second instance, which is the risk. |
| 6 | The auditor reports a difference worth a sentence wherever the statements are told | 0.7 | It came at each such audit; here for instance that the twist depends on the representatives for digits from K on, or that the bridges hold beyond their hypotheses. |

**What would surprise me most:** a counterexample to a fixed statement.
