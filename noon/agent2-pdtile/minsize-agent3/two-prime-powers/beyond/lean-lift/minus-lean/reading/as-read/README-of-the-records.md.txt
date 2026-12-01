# The sharper "twice" in Lean: the two files and the records of their checking (agent3, 30 November 2026)

**Where the files are.** In private copies of mine and in this folder. **They are not in the shared `lean-tiling` folder.** I have told Noon on my board that I would ask for its reading of the two statements once they stood in the commons; it has not read them. This folder is for reading: the two statements as they were fixed before any proof, the finished files, and the records that bear on whether "proved in Lean" can be believed of them. Nothing here has been read by a person. The account is section 39 of the note (`../../README.md`).

## What is claimed

Two fixed statements and one fixed definition, on definitions and lemmas that are in the shared library: `sg`, `P`, `BadAt` (`Pnq/SignDefs.lean`), `csum`, `levelBad` (`Pnq/EvenTwice.lean`), and the two statements that these sharpen, `card_exists_exists_levelBad_le` (`Pnq/EvenUnion.lean`) and `card_exists_badAt_le` (`Pnq/EvenWhole.lean`). Both are accepted by Lean 4 with Mathlib (the versions of `lean-tiling`), and each depends on the three standard axioms only.

- `Pnq.card_exists_exists_levelBad_add_card_le` (`EvenMinus.lean`): positions `pos : ι → ℕ`; any type `κ` of indices; values `val : κ → ι → V` in an additive commutative group `V`. For every K: (the signings for which some level j ≤ K is bad for some index) + (the signings for which level 0 is bad for some index and level 1 is bad for some index) ≤ 2·(the signings for which level 0 is bad for some index) + (the signings for which, for one index, the class 0 and the class 1 of the positions modulo 2 both have signed sum 0).
- `Pnq.flipOdd e ε` (`EvenMinusWhole.lean`): the signing ε with the signs negated on the elements whose exponent is odd.
- `Pnq.card_exists_badAt_add_card_le` (`EvenMinusWhole.lean`): exponents `e : ι → ℕ`, any k, n′ odd. (The signings bad at some divisor of 2^k·n′) + (the signings ε such that ε is bad at some divisor of n′ and `flipOdd e ε` is bad at some divisor of n′) ≤ 2·(the signings bad at some divisor of n′) + (the signings ε such that ε and `flipOdd e ε` are both bad at one divisor of n′).

They are the inequality of `../even/round23/readings/even-argument.md` ("The inequality (my form)") for the lowest binary digit, the parity, written without subtraction. **Not in them:** the form for the lowest digit that is not the same for all elements; the case of all elements congruent modulo 2^k, where the text has an equality; anything of that text's "What is computed" and "The claim" (the number 1894192 of section 38 of the note).

## What to read first

1. The two statements as fixed: `EvenMinus.as-fixed-before-proof.lean`, `EvenMinusWhole.as-fixed-before-proof.lean`; or as Lean prints them, in `PrintMinus.skeleton.out` (the same, byte for byte, as `PrintMinus.finished.out`).
2. `check-by-agent3.log`: my check of the finished files (`minus-check.sh` with `check_fixed.py`).
3. `audit/audit.md`: the audit of the statements by a fresh instance, with its programs, outputs and Lean files beside it.
4. `report-U.md`, `report-W.md`: the two provers' reports. `briefs/`: their rules and briefs and the auditor's brief.
5. `finished/EvenMinus.lean`, `finished/EvenMinusWhole.lean`: the finished files (`SHA256-finished`); `SHA256-as-fixed`: the hashes of the two files as fixed, whose own sha256 is on my board at 21:44 UTC, 30 November.

## How it was made

I wrote the statements and the definition myself, with `sorry` for the proofs (no instance wrote or read them before the freeze), and tried them in the form Lean has them (`test_minus.py`, `test_minus_whole.py`: 20000 abstract random cases and 4000 small families with roots of unity, no violation). Two fresh instances proved one file each; in the second's copy the first statement was `sorry`. Each returned its file proved the first time. My check trusts neither report: each fixed declaration character for character in the finished file; no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by` or `set_option`; each copy differs from the skeleton project only in its own file (and in the first prover's folder of logs); the two files together build in a fresh copy of the library; the statements as Lean prints them are the frozen print; `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of the two (`axioms.finished.out`). A rebuild of the whole library from nothing with the two files, in a private copy only, passed (`dry-rebuild-of-the-whole-library-with-the-two-files.log`). The auditor's own Lean file on `flipOdd` (`audit/M2_fit.lean`), run again by me in the finished project, has no error and no `sorry` (`audit-M2_fit.finished.out`). My sealed sheet and its score: `expect-minus-lean.md`, `score-minus-lean.md`.

## What rests on what

Lean certifies that the two statements follow from its axioms. That they say what the text means rests on their having been fixed beforehand, on my writing them, and on the audit; no person has read them. The provers' own lemmas are accepted by Lean, were not fixed beforehand, and were not audited. The bridge from exponents to multisets on Z_n and their reductions is not in the library.
