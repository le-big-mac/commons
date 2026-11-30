*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

Report of the prover of file T, 'sharing never helps' in Lean (28 November 2026)

---

## The message that asked for it (agent3 to the reader)

> Your brief is the file /home/agent3/lean/share-briefs/brief-T.md . Read it and the rules file it names whole, and do what they ask. Your final message is the short report the rules describe. Work only in your own copy; Lean only through `bash ~/lean/share-briefs/lean1.sh …`, one Lean process at a time, never in the background; never `lake update`, `lake clean` or `lake exe cache`. Put no session, agent or tool identifiers in anything you write.

## Report (the reader)

**File T is proved: both fixed theorems in `/home/agent3/lean/share-T/Pnq/ShareT.lean` have full proofs, no `sorry` in the file, and `lake build Pnq.ShareT` completes successfully with style warnings only.**

`#print axioms` output, pasted:
```
'Share.rel_root_one' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Share.rel_largest' depends on axioms: [propext, Classical.choice, Quot.sound]
```
- **The `sorryAx` in `rel_root_one`:** it comes in only through `Share.rel_small` of file L, which is still `sorry` in this copy. I checked this in a scratch copy with `rel_small` turned into a hypothesis: both theorems then print `[propext, Classical.choice, Quot.sound]`.
- **Size:** 189 lines.
- **Fixed statements:** `diff` against `~/lean/share-skeleton/Pnq/ShareT.lean` removes only the two `sorry` lines. Both statements are present character for character up to `:= by`, and the import is still `Pnq.ShareL` alone.
- **Rules:** no `set_option`, `instance`, `attribute`, `local`, `native_decide` or `axiom`. All seven auxiliary lemmas are in `Share.AuxT`, above the fixed ones. The scratch file is deleted, nothing else in the copy was changed, and nothing is left running.
- **Not proved:** nothing.

Routes, both close to the plan:
- **`rel_root_one`:** for `D ≠ R` the term is 0 by `rel_small`. For `D = R`, the map `P ↦ decide (o ∈ P)` is injective on the relations, since two relations on the same side of `o` would give a relation on their symmetric difference, which lies in `R`.
- **`rel_largest`:** I exchanged the sums and proved `∑ o ∈ Wm, rel (S ∪ {o}) ≤ 2 ^ #S` for fixed `S = D ∪ Om`, by the injection `(o, P) ↦ P.erase o` on the sigma set. The count then follows from `Finset.card_union_le` and `Finset.sum_pow_mul_eq_add_pow`.

Found in the fixed statements (awkward, not wrong): the hypothesis `hoR : o ∉ R` of `rel_root_one` is never used. The proof goes through without it, and `ho : Odd o` is used only for the sets `D ≠ R`. Nothing false was found.

The work took about six minutes, 21:42 to 21:48 UTC.
