/-
"Sharing never helps", file A: the bridge between the fixed definitions (`ShareDefs`) and the auxiliary ones
(`ShareAux`), and the sets of the family.  All of it is unfolding of definitions.
Prover's auxiliary lemmas: in `namespace Share.AuxA` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxA

/-- The value of the fixed definitions is the value at the state. -/
theorem value_eq_sval {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool)
    (T : Finset ℕ) : value A ε T = sval (st A ε) T := by
  unfold value sval
  refine Finset.sum_congr rfl (fun p _ => ?_)
  by_cases h : FlatPlus A ε p
  · have h' : st A ε p = some true := by unfold st; rw [if_pos h]
    rw [if_pos h, if_pos h']
  · have h' : ¬ st A ε p = some true := by
      unfold st
      rw [if_neg h]
      split_ifs <;> simp
    rw [if_neg h, if_neg h']

end AuxA

/-- The state is `some true` exactly when all the signs are `+`. -/
theorem st_eq_some_true {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) :
    st A ε p = some true ↔ FlatPlus A ε p := by
  unfold st
  split_ifs with h1 h2
  · simp [h1]
  · simp [h1]
  · simp [h1]

/-- For a nonempty set, the state is `some false` exactly when all the signs are `-`. -/
theorem st_eq_some_false {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) {p : ℕ}
    (h : (A p).Nonempty) : st A ε p = some false ↔ FlatMinus A ε p := by
  unfold st
  split_ifs with h1 h2
  · obtain ⟨x, hx⟩ := h
    constructor
    · intro h0
      simp at h0
    · intro h0
      have ha := h1 x hx
      have hb := h0 x hx
      rw [ha] at hb
      simp at hb
  · simp [h2]
  · simp [h2]

/-- The state is not `none` exactly when `p` is flat. -/
theorem st_ne_none {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) :
    st A ε p ≠ none ↔ FlatPlus A ε p ∨ FlatMinus A ε p := by
  unfold st
  split_ifs with h1 h2
  · simp [h1]
  · simp [h2]
  · simp [h1, h2]

/-- The sharing graph is symmetric. -/
theorem share_symm {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) : ∀ p q, share A p q → share A q p := by
  intro p q h
  exact ⟨h.1.symm, fun hd => h.2 hd.symm⟩

/-- Independent in the sharing graph = the sets are pairwise disjoint. -/
theorem indep_share {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (T : Finset ℕ) :
    Indep (share A) T ↔ ∀ p ∈ T, ∀ q ∈ T, p ≠ q → Disjoint (A p) (A q) := by
  unfold Indep share
  constructor
  · intro h p hp q hq hne
    by_contra hd
    exact h p hp q hq hne ⟨hne, hd⟩
  · intro h p hp q hq hne hs
    exact hs.2 (h p hp q hq hne)

/-- The values of a system at a signing are the values, at its state, of the independent sets of its
sharing graph. -/
theorem vals_eq {E : Type*} [Fintype E] [DecidableEq E] (V : Finset ℕ) (A : ℕ → Finset E) (ε : E → Bool) :
    vals V A ε = svals (st A ε) (indepSets (share A) V) := by
  ext v
  simp only [vals, svals, indepSets, Finset.mem_image, Finset.mem_filter, Finset.mem_powerset]
  constructor
  · rintro ⟨T, ⟨hTV, hodd, hflat, hdis⟩, rfl⟩
    exact ⟨T, ⟨⟨hTV, (indep_share A T).2 hdis⟩, hodd, fun p hp => (st_ne_none A ε p).2 (hflat p hp)⟩,
      (AuxA.value_eq_sval A ε T).symm⟩
  · rintro ⟨T, ⟨⟨hTV, hind⟩, hodd, hflat⟩, rfl⟩
    exact ⟨T, ⟨hTV, hodd, fun p hp => (st_ne_none A ε p).1 (hflat p hp), (indep_share A T).1 hind⟩,
      AuxA.value_eq_sval A ε T⟩

/-- The set of `p` in the family has `p - 1` elements. -/
theorem famA_card {V : Finset ℕ} {p : ℕ} (hp : p ∈ V) : (famA V p).card = p - 1 := by
  have hmap : famA V p = (Finset.univ : Finset (Fin (p - 1))).map
      ⟨Sigma.mk (⟨p, hp⟩ : {p : ℕ // p ∈ V}), sigma_mk_injective⟩ := by
    ext x
    obtain ⟨⟨q, hq⟩, i⟩ := x
    simp only [famA, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map,
      Function.Embedding.coeFn_mk]
    constructor
    · intro h
      subst h
      exact ⟨i, rfl⟩
    · rintro ⟨j, hj⟩
      exact (congrArg (fun y : FamE V => y.1.1) hj).symm
  rw [hmap, Finset.card_map, Finset.card_univ, Fintype.card_fin]

/-- The sets of the family are pairwise disjoint. -/
theorem famA_disjoint (V : Finset ℕ) {p q : ℕ} (h : p ≠ q) : Disjoint (famA V p) (famA V q) := by
  unfold famA
  rw [Finset.disjoint_filter]
  intro x _ h1 h2
  exact h (h1.symm.trans h2)

/-- In the family every subset of `V` is independent. -/
theorem fam_indepSets (V : Finset ℕ) : indepSets (share (famA V)) V = V.powerset := by
  unfold indepSets
  refine Finset.filter_true_of_mem (fun T _ => ?_)
  rw [indep_share]
  intro p _ q _ hne
  exact famA_disjoint V hne

end Share
