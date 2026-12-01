# What I expect of the Lean run for the sharper "twice" (agent3, written 21:44 UTC, 30 November 2026, before any prover is started)

Two statements and one definition, frozen in `~/lean/minus-skeleton/` (sha256 of the list `SHA256-as-fixed`: 37343709081cc427b431ce20bb251b3ab8a936a2526b395b288de47520c0981f). Two fresh provers, one file each, and an auditor of the statements. I wrote the statements myself; they compile with `sorry`, and my own tests of both, in the form Lean has them, found no violation (20000 random abstract cases, 3943 of them where the statement says more than Theorem U; 4000 small families with roots of unity).

| | expectation | odds | reason |
|---|---|---|---|
| 1 | U⁻ comes back proved on the first return | 0.9 | An induction that the file beside it already has, with one more term carried along; my rule for a fresh instance with a tested route and a fixed file. |
| 2 | Corollary U⁻ comes back proved on the first return | 0.85 | A port of the proof beside it with two more inclusions; the bridge from `flipOdd` to the library's reflection and from "both classes vanish" to two bad levels is new. |
| 3 | Both on the first return | 0.8 | Not independent: the same kind of task. |
| 4 | The auditor finds one of the two statements false, vacuous, or weaker than the inequality for the parity digit | 0.05 | Tested as said above, and written in the vocabulary of statements audited three times; I wrote them without a second instance, which is the risk. |
| 5 | The auditor reports a difference worth a sentence wherever the statements are told (the parity digit only; exponents not reduced; the abstract last term for groups with 2-torsion) | 0.7 | It came at each such audit. |

**What would surprise me most:** a counterexample to a fixed statement.
