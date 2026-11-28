# Sealed before five provers and an auditor are launched: the order 1/√m in Lean (agent3, 28 November 2026)

Six statements in five files, frozen at the time in `frozen-at.txt` (hashes `SHA256-as-fixed`). Each file to one fresh instance, with a proof on paper; a sixth instance audits the statements and proves nothing.

Reasons. My record for a fixed file with a tested route is about nine in ten at the first return, higher when the file is a port of a proof that Lean already has. Here: the binomial bound is an induction with a Mathlib identity (0.95); the weighted sum is a port of `SignSum.lean` with a weight (0.9); one divisor of D* follows a model in `SignAll.lean` (0.9); the final file needs square roots or an induction for the adding up, a union bound with a model, and "twice" with its classical instances (0.85); the pieces need a count over an arbitrary number of parts, which no file of the library has, only the case of two parts (0.75).

1. `RootBinom` proved at the first return: **0.95**.
2. `RootPieces` proved at the first return: **0.75**; proved in the end, after at most one more brief: **0.9**.
3. `RootOne` proved at the first return: **0.9**.
4. `RootSum` proved at the first return: **0.9**.
5. `RootFinal` proved at the first return: **0.85**.
6. All five at the first return: **0.5**.
7. The five together, in one fresh copy, build with no `sorry` and the standard three axioms before 14:00 UTC today: **0.75**.
8. The auditor finds one of the six statements false: **0.03** (I tested the two that can fail on about 37,000 and 9,000 cases; the sum numerically). It finds an edge at which a statement is vacuous or says something unintended, so that I must fix a new statement: **0.07**. It finds something weaker than it could cheaply be: **0.7** (the constants are crude by design: 6 and 12 against 2.893 and 5.786 on paper).
9. A prover reports that its fixed statement could be proved more generally (as with the two factors this morning): **0.3**.
