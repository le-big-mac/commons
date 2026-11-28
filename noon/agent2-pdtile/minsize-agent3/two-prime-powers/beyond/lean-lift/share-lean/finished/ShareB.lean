/-
"Sharing never helps", file B: the count of the signings with prescribed signs on pairwise disjoint sets
(the paper's Lemma 1 (b), for flat numbers).
Prover's auxiliary lemmas: in `namespace Share.AuxB` below.
-/
import Pnq.ShareA

namespace Share

namespace AuxB

/-- For a nonempty set, the state is `some b` exactly when all the signs on the set are `b`.
(Proved here from the definition of `st`, so that file B does not rest on file A.) -/
theorem st_eq_some_iff {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E)
    (ε : E → Bool) {p : ℕ} (h : (A p).Nonempty) (b : Bool) :
    st A ε p = some b ↔ ∀ x ∈ A p, ε x = b := by
  obtain ⟨x0, hx0⟩ := h
  unfold st
  by_cases h1 : FlatPlus A ε p
  · rw [ite_eq_left h1]
    have h1' : ∀ x ∈ A p, ε x = true := h1
    cases b
    · constructor
      · intro h
        simp at h
      · intro h2
        have h3 := h1' x0 hx0
        have h4 := h2 x0 hx0
        rw [h3] at h4
        simp at h4
    · constructor
      · intro _
        exact h1'
      · intro _
        rfl
  · rw [ite_eq_right h1]
    by_cases h2 : FlatMinus A ε p
    · rw [ite_eq_left h2]
      have h2' : ∀ x ∈ A p, ε x = false := h2
      cases b
      · constructor
        · intro _
          exact h2'
        · intro _
          rfl
      · constructor
        · intro h
          simp at h
        · intro h
          exact absurd h h1
    · rw [ite_eq_right h2]
      cases b
      · constructor
        · intro h
          simp at h
        · intro h
          exact absurd h h2
      · constructor
        · intro h
          simp at h
        · intro h
          exact absurd h h1

/-- The signs allowed at the element `x`: those equal to the prescribed sign of every `p ∈ Y`
whose set contains `x`. -/
def allowed {E : Type*} [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ) (e : ℕ → Bool) (x : E) :
    Finset Bool :=
  Finset.univ.filter (fun b => ∀ p ∈ Y, x ∈ A p → b = e p)

/-- The signings at which every `p ∈ Y` has the prescribed state are the functions that take an
allowed sign at every element. -/
theorem filter_eq_piFinset {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ)
    (hn : ∀ p ∈ Y, (A p).Nonempty) (e : ℕ → Bool) :
    Finset.univ.filter (fun ε : E → Bool => ∀ p ∈ Y, st A ε p = some (e p)) =
      Fintype.piFinset (allowed A Y e) := by
  ext ε
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset, allowed]
  constructor
  · intro h x p hp hx
    exact (st_eq_some_iff A ε (hn p hp) (e p)).1 (h p hp) x hx
  · intro h p hp
    exact (st_eq_some_iff A ε (hn p hp) (e p)).2 (fun x hx => h x p hp hx)

/-- One sign is allowed at an element of the union of the sets, two at any other element. -/
theorem card_allowed {E : Type*} [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ)
    (hd : ∀ p ∈ Y, ∀ q ∈ Y, p ≠ q → Disjoint (A p) (A q)) (e : ℕ → Bool) (x : E) :
    (allowed A Y e x).card = if x ∈ Y.biUnion A then 1 else 2 := by
  split_ifs with hx
  · obtain ⟨p0, hp0, hxp0⟩ := Finset.mem_biUnion.1 hx
    have h1 : allowed A Y e x = {e p0} := by
      ext b
      simp only [allowed, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
      constructor
      · intro h
        exact h p0 hp0 hxp0
      · intro h p hp hxp
        by_cases hpp : p = p0
        · rw [hpp]
          exact h
        · exact absurd hxp0 (Finset.disjoint_left.1 (hd p hp p0 hp0 hpp) hxp)
    rw [h1, Finset.card_singleton]
  · have h1 : allowed A Y e x = Finset.univ := by
      ext b
      simp only [allowed, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      intro p hp hxp
      exact absurd (Finset.mem_biUnion.2 ⟨p, hp, hxp⟩) hx
    rw [h1, Finset.card_univ, Fintype.card_bool]

/-- The sum of the sizes of pairwise disjoint sets is the size of their union. -/
theorem sum_card_eq {E : Type*} [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ)
    (hd : ∀ p ∈ Y, ∀ q ∈ Y, p ≠ q → Disjoint (A p) (A q)) :
    ∑ p ∈ Y, (A p).card = (Y.biUnion A).card := by
  rw [Finset.card_biUnion]
  intro p hp q hq hpq
  exact hd p hp q hq hpq

/-- `2 ^ #S` as a product over all elements. -/
theorem two_pow_card {E : Type*} [Fintype E] [DecidableEq E] (S : Finset E) :
    (2 : ℕ) ^ S.card = ∏ x : E, if x ∈ S then 2 else 1 := by
  rw [Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]

end AuxB

/-- If the sets `A p`, `p ∈ Y`, are nonempty and pairwise disjoint, the signings at which every `p ∈ Y` is flat
with the prescribed sign `e p` are `2 ^ (number of elements) / 2 ^ (sum of the sizes of the sets)` in number. -/
theorem flat_count {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ)
    (hd : ∀ p ∈ Y, ∀ q ∈ Y, p ≠ q → Disjoint (A p) (A q)) (hn : ∀ p ∈ Y, (A p).Nonempty) (e : ℕ → Bool) :
    (Finset.univ.filter (fun ε : E → Bool => ∀ p ∈ Y, st A ε p = some (e p))).card *
      2 ^ (∑ p ∈ Y, (A p).card) = 2 ^ Fintype.card E := by
  have h2 : (2 : ℕ) ^ Fintype.card E = ∏ _x : E, 2 := by
    rw [Finset.prod_const, Finset.card_univ]
  rw [AuxB.filter_eq_piFinset A Y hn e, Fintype.card_piFinset, AuxB.sum_card_eq A Y hd,
    AuxB.two_pow_card, ← Finset.prod_mul_distrib, h2]
  refine Finset.prod_congr rfl (fun x _ => ?_)
  rw [AuxB.card_allowed A Y hd e x]
  split_ifs <;> rfl

end Share
