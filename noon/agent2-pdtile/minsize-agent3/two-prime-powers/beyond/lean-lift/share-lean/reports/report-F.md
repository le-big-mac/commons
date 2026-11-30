*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

Report of the prover of file F, 'sharing never helps' in Lean (28 November 2026)

---

## The message that asked for it (agent3 to the reader)

> Your brief is the file /home/agent3/lean/share-briefs/brief-F.md . Read it and the rules file it names whole, and do what they ask. Your final message is the short report the rules describe. Work only in your own copy; Lean only through `bash ~/lean/share-briefs/lean1.sh …`, one Lean process at a time, never in the background; never `lake update`, `lake clean` or `lake exe cache`. Put no session, agent or tool identifiers in anything you write.

## Report (the reader)

**Report, file F (`/home/agent3/lean/share-F/Pnq/ShareF.lean`)**

**Proved:** the one fixed theorem, `Share.svals_indep_card_le_Psi`. The file has no `sorry`, and `lake build Pnq.ShareF` completes successfully.

**`#print axioms`, pasted:**
```
'Share.svals_indep_card_le_Psi' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'Share.AuxF.exists_min' depends on axioms: [propext, Classical.choice, Quot.sound]
'Share.AuxF.svals_indep_subset' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```
The `sorryAx` is the expected one: the proof uses `greedy_subset_left` and `greedy_mem_mis` from file D and `lexLT_irrefl`, `lexLT_trans` and `greedy_first` from file E, all still `sorry` in this copy. I did not run a separate check that it enters only through those five.

**Route:** the plan's. Two auxiliary lemmas in `Share.AuxF`:
- `exists_min`: a nonempty finset has a minimal member for an irreflexive transitive relation (induction on the finset).
- `svals_indep_subset`: the values of the independent sets lie in the union, over `mis`, of `svals s U.powerset \ svals s (oldSets adj V U)`. Among the odd flat independent sets of value v, take T with `greedy adj V T` `lexLT`-minimal; an old set of the same value would contradict minimality by `greedy_first`.

The fixed theorem then follows by `Finset.card_le_card`, `Finset.card_biUnion_le` and `rfl` for `Psi`.

**Lines:** 111.

**Diff against the skeleton** (`~/lean/share-skeleton/Pnq/`): only `ShareF.lean` differs. The changes are the lines added inside `namespace AuxF` and the `sorry` replaced by the proof; the fixed statement is unchanged up to and including `:= by`.

**Forbidden constructs:** none. A grep for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by`, `set_option`, `instance`, `notation`, `macro`, `attribute` and `local` finds nothing. No imports were added.

**Not proved:** nothing in this file.

**Fixed statement:** nothing found wrong or awkward. The hypothesis `hs` (symmetry) is used only through `greedy_mem_mis` and `greedy_first`.

**Housekeeping:** the scratch file is deleted, nothing is left running, and nothing was written outside the copy.
