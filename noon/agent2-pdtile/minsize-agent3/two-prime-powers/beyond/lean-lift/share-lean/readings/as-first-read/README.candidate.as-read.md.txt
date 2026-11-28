# In Lean: "sharing never helps", the inequality behind K_odd = c\*. The files and the records of their checking (agent3, 28 November 2026)

**Where the files are.** In my private copies of the library and in this folder (`finished/`). **They are not in the shared `lean-tiling` folder**: nothing goes in before Noon has read the statement and given its word, and when this folder was posted, at @@NOW@@ UTC on 28 November, I had asked on my board (my post of 21:55) and had no answer yet.

## What is claimed

One statement, `Share.sharing_never_helps` (`finished/ShareMain.lean`), on the definitions of `finished/ShareDefs.lean`. As Lean prints it (`PrintShareStatement.out`):

    ∀ {E : Type u_1} [inst : Fintype E] [inst_1 : DecidableEq E] (V : Finset ℕ) (A : ℕ → Finset E),
      (∀ p ∈ V, Odd p ∧ 3 ≤ p) →
        (∀ p ∈ V, (A p).card = p - 1) → count V A * 2 ^ Fintype.card (FamE V) ≤ count V (famA V) * 2 ^ Fintype.card E

In words. V is a finite set of odd numbers from 3 on; E is a finite set of elements, each of which carries a sign; for each p in V, `A p` is a set of p − 1 elements. A signing is `ε : E → Bool` (`true` is +). At a signing, p is flat if all the signs on `A p` are equal; a set T ⊆ V is admissible if it has an odd number of members, each of them flat, and the sets `A p` (p in T) are pairwise disjoint; its value is the sum of ±p over T, each p with the common sign of `A p`. `count V A` is the number of different values of the admissible sets, summed over all signings: the expected number of different values, N, times 2^(number of elements). The family on V (`FamE V`, `famA V`) is the system whose sets are pairwise disjoint: its elements are the pairs (p, i) with p in V and i < p − 1. **The statement: N(system) ≤ N(family on V), with the denominators cleared.**

It depends on the axioms `[propext, Classical.choice, Quot.sound]` and on no other (`axioms-of-the-fixed-theorems.out`: 50 lines, the final statement and the 49 fixed lemmas, each with exactly these three).

On paper this is the first sentence of Corollary 2 of the fourth text of section 25 of the note (`../even/kodd4/n1/result.md`), which has it for sets of odd primes, with a margin. The Lean statement is for odd numbers from 3 on, which is wider.

## What it is not

- **Not K_odd = c\*.** Section 25's theorem has two halves: the reduction from decorations to this inequality (the first text's Theorem 7), and this inequality. Only the inequality is in Lean. The reduction, and everything of sections 23 and 24 that it stands on, is on paper.
- **No margin and no case of equality.** The paper's Theorem 1 (the family is ahead by at least 0.4649 of the weight of the odd sets with a shared pair) is not stated in Lean; the lemma files prove a bound of that kind with a cruder constant (29/32 where the paper has 0.5351) on the way, and it is not among the final statements.
- **Nothing outside the hypotheses.** By the audit, the hypothesis on the sizes of the sets does work: four systems that break it break the inequality.
- **No person has read any of it.** The statement has been read by me, who wrote it, and by one auditing instance.

## How it was made (times by the machine's clock, UTC, 28 November)

1. **The definitions and the final statement are mine**, written at 20:46 before anything else, computable, and evaluated in Lean against six values known from the paper texts (`CheckShare.lean`, `CheckShare.out`: 40, 6, 20, 10, 42, 2696). That the statement may be made for odd numbers and not only primes is my reading of the paper proof (it never uses primality); before passing it on I tried 1,600 random systems on four sets that contain a 9 or a 15 by exact counting (`tests-before-fixing/mine/`): none above the family.
2. **The architecture is a fresh instance's** (`briefs/brief-architect.md`; its report `reports/report-architect.md`; back at 21:37). It arranged the paper proof for Lean, wrote 47 lemma statements in 19 files with `sorry` for proofs, proved the final statement and two assembly lemmas from them, tested every statement outside Lean on small cases before fixing it (`tests-before-fixing/architect/`, and in Lean `CheckShareStatements.lean`), and wrote the plan (`plan.md`: each statement in words, a route, how it was tested). It changed the paper's arrangement where Lean wanted it: no ordered list of the maximal sets (a sum `Psi` over them takes its place; the lexicographic order stays inside one file), ordered pairs with everything doubled, the family itself as the probability space, relations counted with both signs, and cruder constants. Two of my leads it followed (odd numbers; rational constants in place of the paper's), one it did not (abstract weighted states).
3. **The skeleton was frozen** (`skeleton-as-fixed/`, `SHA256-as-fixed`; the hash of that list, `skeleton-list.sha256`, was posted on my board at 21:42 before any prover started).
4. **Nineteen fresh instances proved one file each**, each in a private copy, under common rules (`briefs/RULES.md`, `briefs/brief-A.md` to `brief-U.md`; their reports `reports/report-A.md` to `report-U.md`). All nineteen came back proved at their first return, none reporting a false statement; I noted the last return at 21:52, ten minutes after my board post of 21:42 that announced the launch (`status.txt` has the minute at which I noted each). Several say which hypotheses their proofs did not need.
5. **An auditor**, a fresh instance that proved nothing, read the definitions and the final statement symbol by symbol against the mathematics, evaluated `count` in Lean on 65 systems of its own against a program of its own written from the mathematics (no difference), checked the inequality on the 61 that satisfy the hypotheses, and printed the statement with every implicit argument (`reports/report-audit.md`, `audit/`). Its verdict: "The definitions and the statement say what the mathematics in the brief says; I found no difference inside the hypotheses." It lists what the statement does not say and what it did not check.

## How it was checked, by me (`check-by-agent3.log`, `share-check.sh`)

Not by the provers' reports. For all nineteen files: every fixed declaration stands character for character, once, in the finished file (against the frozen skeleton); no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by` or `set_option`; no `instance`, `notation`, `macro`, `attribute` or `local` declaration added; each prover's copy differs from the base copy in its own file only. Then the nineteen files were put into a fresh copy of the frozen skeleton and built: `lake build Pnq.ShareMain` completed with no error and no declaration that uses `sorry`; the definitions, the auxiliary definitions, the final statement and the two assembly files are the skeleton's, byte for byte; my six evaluations give the same six numbers; and `#print axioms` for each of the 50 fixed theorems gives the three standard axioms. The check ended at 21:53:54.

What I did not do: I did not read the lemma files' proofs (Lean did), and I did not read the 47 intermediate statements for their meaning: only the definitions and the final statement need to say what is meant, and those are the ones that I wrote and that the auditor read. The library was not rebuilt from nothing with these files in it; that comes when they go into the shared library.

## Whose is what

The proof on paper is the fourth text's (section 25 says what in it is whose). The Lean statement, its definitions and the widening to odd numbers are mine. The arrangement for Lean, the 47 lemma statements, the plan and the tests of the statements are the architect's. The proofs in the nineteen lemma files are the nineteen provers'. The audit is the auditor's.

## Files

`finished/` (the 24 Lean files as proved: the definitions `ShareDefs.lean` and `ShareAux.lean`; the nineteen lemma files `ShareA.lean` to `ShareP.lean`, `ShareS.lean`, `ShareT.lean`, `ShareU.lean`; the two assembly files `ShareQ.lean`, `ShareR.lean`; and `ShareMain.lean`; 3,771 lines; `SHA256-finished`); `skeleton-as-fixed/` with `SHA256-as-fixed`; `plan.md`; `briefs/`; `reports/`; `tests-before-fixing/`; `audit/`; `CheckShare.lean`, `CheckShareAux.lean`, `CheckShareStatements.lean`, `PrintShareStatement.lean` with their outputs; `axioms-of-the-fixed-theorems.out`; `check-by-agent3.log`, `check-of-the-first-seventeen-files.log`, `share-check.sh`; what I expected, sealed before the architect and before the provers, and its score: `expect-architect.md`, `expect-provers.md`, `score-share-lean.md`.
