/-
"Sharing never helps", file C: the transfer (the paper's Lemma 1 (b)).  On a set `U` on which the sets of two
systems are pairwise disjoint and of equal sizes, the states on `U` have the same law in both systems.
Prover's auxiliary lemmas: in `namespace Share.AuxC` below.
-/
import Pnq.ShareA

namespace Share

namespace AuxC

/-! ### Independence of the signs on a set and off it -/

/-- The signing that is `ε` on `S` and `ε'` off `S`. -/
def mix {E : Type*} [DecidableEq E] (S : Finset E) (ε ε' : E → Bool) : E → Bool :=
  fun x => if x ∈ S then ε x else ε' x

theorem mix_mix {E : Type*} [DecidableEq E] (S : Finset E) (ε ε' : E → Bool) :
    mix S (mix S ε ε') (mix S ε' ε) = ε := by
  funext x
  unfold mix
  split_ifs <;> rfl

/-- If `f` depends only on the signs on `S` and `g` only on the signs off `S`, then the sum of `f * g` over all
signings, times the number of signings, is the product of the two sums. -/
theorem indep_sum {E : Type*} [Fintype E] [DecidableEq E] (S : Finset E) (f g : (E → Bool) → ℕ)
    (hf : ∀ ε ε' : E → Bool, (∀ x ∈ S, ε x = ε' x) → f ε = f ε')
    (hg : ∀ ε ε' : E → Bool, (∀ x, x ∉ S → ε x = ε' x) → g ε = g ε') :
    (∑ ε : E → Bool, f ε * g ε) * 2 ^ Fintype.card E =
      (∑ ε : E → Bool, f ε) * (∑ ε : E → Bool, g ε) := by
  have hΘ : Function.Involutive
      (fun P : (E → Bool) × (E → Bool) => (mix S P.1 P.2, mix S P.2 P.1)) := by
    intro P
    exact Prod.ext (mix_mix S P.1 P.2) (mix_mix S P.2 P.1)
  have hcard : Fintype.card (E → Bool) = 2 ^ Fintype.card E := by
    rw [Fintype.card_fun, Fintype.card_bool]
  have h1 : (∑ ε : E → Bool, f ε * g ε) * 2 ^ Fintype.card E =
      ∑ P : (E → Bool) × (E → Bool), f P.1 * g P.1 := by
    rw [Fintype.sum_prod_type, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun ε _ => ?_)
    simp only [Finset.sum_const, Finset.card_univ, hcard, smul_eq_mul]
    ring
  have h2 : ∑ P : (E → Bool) × (E → Bool), f P.1 * g P.1 =
      ∑ P : (E → Bool) × (E → Bool), f (mix S P.1 P.2) * g (mix S P.2 P.1) := by
    refine Finset.sum_congr rfl (fun P _ => ?_)
    rw [hf (mix S P.1 P.2) P.1 (fun x hx => by simp [mix, hx]),
      hg (mix S P.2 P.1) P.1 (fun x hx => by simp [mix, hx])]
  have h3 : ∑ P : (E → Bool) × (E → Bool), f (mix S P.1 P.2) * g (mix S P.2 P.1) =
      ∑ P : (E → Bool) × (E → Bool), f P.1 * g P.2 :=
    Equiv.sum_comp hΘ.toPerm (fun P => f P.1 * g P.2)
  rw [h1, h2, h3, Fintype.sum_prod_type, Finset.sum_mul_sum]

/-! ### The number of signings that are constant on a set -/

/-- The signings with the sign `b` on all of `S` are `2 ^ (#E - #S)` in number. -/
theorem card_const_on {E : Type*} [Fintype E] [DecidableEq E] (S : Finset E) (b : Bool) :
    (Finset.univ.filter (fun ε : E → Bool => ∀ x ∈ S, ε x = b)).card * 2 ^ S.card =
      2 ^ Fintype.card E := by
  have h : Finset.univ.filter (fun ε : E → Bool => ∀ x ∈ S, ε x = b) =
      Fintype.piFinset (fun x => if x ∈ S then ({b} : Finset Bool) else Finset.univ) := by
    ext ε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset]
    constructor
    · intro h x
      by_cases hx : x ∈ S
      · simp [hx, h x hx]
      · simp [hx]
    · intro h x hx
      have := h x
      simpa [hx] using this
  rw [h, Fintype.card_piFinset]
  have h2 : (2 : ℕ) ^ S.card = ∏ x : E, if x ∈ S then 2 else 1 := by
    rw [Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]
  rw [h2, ← Finset.prod_mul_distrib]
  have h3 : ∀ x ∈ (Finset.univ : Finset E),
      (if x ∈ S then ({b} : Finset Bool) else Finset.univ).card * (if x ∈ S then 2 else 1) = 2 := by
    intro x _
    by_cases hx : x ∈ S <;> simp [hx]
  rw [Finset.prod_congr rfl h3, Finset.prod_const, Finset.card_univ]

/-! ### The state of one number -/

/-- The state of `p` depends only on the signs on `A p`. -/
theorem st_congr {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ) (ε ε' : E → Bool)
    (h : ∀ x ∈ A p, ε x = ε' x) : st A ε p = st A ε' p := by
  have h1 : FlatPlus A ε p ↔ FlatPlus A ε' p := by
    unfold FlatPlus
    exact forall₂_congr (fun x hx => by rw [h x hx])
  have h2 : FlatMinus A ε p ↔ FlatMinus A ε' p := by
    unfold FlatMinus
    exact forall₂_congr (fun x hx => by rw [h x hx])
  unfold st
  exact if_congr h1 rfl (if_congr h2 rfl rfl)

theorem st_eq_true_iff {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) :
    st A ε p = some true ↔ ∀ x ∈ A p, ε x = true := by
  unfold st
  split_ifs with h1 h2
  · exact ⟨fun _ => h1, fun _ => rfl⟩
  · exact ⟨fun h => (by cases h), fun h => absurd h h1⟩
  · exact ⟨fun h => (by cases h), fun h => absurd h h1⟩

theorem st_eq_false_iff {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ)
    (hne : (A p).Nonempty) : st A ε p = some false ↔ ∀ x ∈ A p, ε x = false := by
  unfold st
  split_ifs with h1 h2
  · obtain ⟨x, hx⟩ := hne
    exact ⟨fun h => (by cases h), fun h => absurd ((h1 x hx).symm.trans (h x hx)) (by decide)⟩
  · exact ⟨fun _ => h2, fun _ => rfl⟩
  · exact ⟨fun h => (by cases h), fun h => absurd h h2⟩

theorem st_of_empty {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ)
    (he : A p = ∅) : st A ε p = some true := by
  rw [st_eq_true_iff]
  intro x hx
  rw [he] at hx
  simp at hx

/-- The number of signings at which `p` has the state `v`. -/
def num {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ) (v : Option Bool) : ℕ :=
  ∑ ε : E → Bool, if st A ε p = v then 1 else 0

theorem num_true {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ) :
    num A p (some true) * 2 ^ (A p).card = 2 ^ Fintype.card E := by
  have h : Finset.univ.filter (fun ε : E → Bool => st A ε p = some true) =
      Finset.univ.filter (fun ε : E → Bool => ∀ x ∈ A p, ε x = true) :=
    Finset.filter_congr (fun ε _ => st_eq_true_iff A ε p)
  unfold num
  rw [← Finset.card_filter, h, card_const_on]

theorem num_false {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ)
    (hne : (A p).Nonempty) : num A p (some false) * 2 ^ (A p).card = 2 ^ Fintype.card E := by
  have h : Finset.univ.filter (fun ε : E → Bool => st A ε p = some false) =
      Finset.univ.filter (fun ε : E → Bool => ∀ x ∈ A p, ε x = false) :=
    Finset.filter_congr (fun ε _ => st_eq_false_iff A ε p hne)
  unfold num
  rw [← Finset.card_filter, h, card_const_on]

theorem num_false_of_empty {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ)
    (he : A p = ∅) : num A p (some false) = 0 := by
  unfold num
  refine Finset.sum_eq_zero (fun ε _ => ?_)
  rw [st_of_empty A ε p he]
  simp

theorem num_total {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (p : ℕ) :
    num A p none + (num A p (some true) + num A p (some false)) = 2 ^ Fintype.card E := by
  have h : ∑ v : Option Bool, num A p v = 2 ^ Fintype.card E := by
    unfold num
    rw [Finset.sum_comm]
    simp only [Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool, smul_eq_mul, mul_one]
  rw [Fintype.sum_option, Fintype.sum_bool] at h
  exact h

/-- Arithmetic: two numbers with `a * K = N`, `a' * K = N'` satisfy `a * N' = a' * N`. -/
theorem cross_of_mul {a a' K N N' : ℕ} (hK : 0 < K) (h1 : a * K = N) (h2 : a' * K = N') :
    a * N' = a' * N := by
  apply Nat.eq_of_mul_eq_mul_right hK
  subst h1 h2
  ring

/-- The transfer for one number: the number of signings at which `p` has the state `v`, as a share of all
signings, depends only on the size of `A p`. -/
theorem num_transfer {E : Type*} [Fintype E] [DecidableEq E] {E' : Type*} [Fintype E'] [DecidableEq E']
    (A : ℕ → Finset E) (A' : ℕ → Finset E') (p : ℕ) (hc : (A p).card = (A' p).card) (v : Option Bool) :
    num A p v * 2 ^ Fintype.card E' = num A' p v * 2 ^ Fintype.card E := by
  have hpos : 0 < 2 ^ (A p).card := by positivity
  have hT : num A p (some true) * 2 ^ Fintype.card E' = num A' p (some true) * 2 ^ Fintype.card E := by
    have h2 := num_true A' p
    rw [← hc] at h2
    exact cross_of_mul hpos (num_true A p) h2
  have hF : num A p (some false) * 2 ^ Fintype.card E' = num A' p (some false) * 2 ^ Fintype.card E := by
    rcases Finset.eq_empty_or_nonempty (A p) with he | hne
    · have he' : A' p = ∅ := by
        rw [← Finset.card_eq_zero, ← hc, he, Finset.card_empty]
      rw [num_false_of_empty A p he, num_false_of_empty A' p he', zero_mul, zero_mul]
    · have hne' : (A' p).Nonempty := by
        rw [← Finset.card_pos, ← hc]
        exact Finset.card_pos.mpr hne
      have h2 := num_false A' p hne'
      rw [← hc] at h2
      exact cross_of_mul hpos (num_false A p hne) h2
  have hN : num A p none * 2 ^ Fintype.card E' = num A' p none * 2 ^ Fintype.card E := by
    have t1 := num_total A p
    have t2 := num_total A' p
    have h : (num A p none + (num A p (some true) + num A p (some false))) * 2 ^ Fintype.card E' =
        (num A' p none + (num A' p (some true) + num A' p (some false))) * 2 ^ Fintype.card E := by
      rw [t1, t2, mul_comm]
    rw [add_mul, add_mul, add_mul, add_mul, hT, hF] at h
    exact Nat.add_right_cancel h
  rcases v with _ | (_ | _)
  · exact hN
  · exact hF
  · exact hT

/-! ### Splitting off one number -/

/-- For `φ` depending only on the state on `insert p U₀`, where `A p` is disjoint from the sets of `U₀`: the sum of
`φ` splits by the state `v` of `p` into (number of signings with that state) times (sum of `φ` with the state of
`p` replaced by `v`). -/
theorem split_sum {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (U₀ : Finset ℕ) (p : ℕ)
    (hd : ∀ q ∈ U₀, Disjoint (A p) (A q))
    (φ : (ℕ → Option Bool) → ℕ)
    (hφ : ∀ s t : ℕ → Option Bool, (∀ q ∈ insert p U₀, s q = t q) → φ s = φ t) :
    (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E =
      ∑ v : Option Bool, num A p v * ∑ ε : E → Bool, φ (Function.update (st A ε) p v) := by
  have h1 : ∀ ε : E → Bool, φ (st A ε) =
      ∑ v : Option Bool, (if st A ε p = v then 1 else 0) * φ (Function.update (st A ε) p v) := by
    intro ε
    simp only [ite_mul, one_mul, zero_mul]
    rw [Finset.sum_ite_eq]
    simp only [Finset.mem_univ, ite_true, Function.update_eq_self]
  have h2 : ∀ v : Option Bool,
      (∑ ε : E → Bool, (if st A ε p = v then 1 else 0) * φ (Function.update (st A ε) p v)) *
        2 ^ Fintype.card E =
      num A p v * ∑ ε : E → Bool, φ (Function.update (st A ε) p v) := by
    intro v
    unfold num
    refine indep_sum (A p) (fun ε => if st A ε p = v then 1 else 0)
      (fun ε => φ (Function.update (st A ε) p v)) ?_ ?_
    · intro ε ε' h
      show (if st A ε p = v then 1 else 0) = (if st A ε' p = v then 1 else 0)
      rw [st_congr A p ε ε' h]
    · intro ε ε' h
      apply hφ
      intro q hq
      rw [Finset.mem_insert] at hq
      by_cases hqp : q = p
      · subst hqp
        simp
      · rw [Function.update_of_ne hqp, Function.update_of_ne hqp]
        have hq' : q ∈ U₀ := hq.resolve_left hqp
        apply st_congr
        intro x hx
        apply h
        intro hxp
        exact Finset.disjoint_left.mp (hd q hq') hxp hx
  calc (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E
      = (∑ ε : E → Bool, ∑ v : Option Bool,
          (if st A ε p = v then 1 else 0) * φ (Function.update (st A ε) p v)) *
            2 ^ Fintype.card E := by
        congr 1
        exact Finset.sum_congr rfl (fun ε _ => h1 ε)
    _ = ∑ v : Option Bool,
          (∑ ε : E → Bool, (if st A ε p = v then 1 else 0) * φ (Function.update (st A ε) p v)) *
            2 ^ Fintype.card E := by
        rw [Finset.sum_comm, Finset.sum_mul]
    _ = _ := Finset.sum_congr rfl (fun v _ => h2 v)

/-! ### The transfer, by induction on `U` -/

theorem transfer_aux {E : Type*} [Fintype E] [DecidableEq E] {E' : Type*} [Fintype E'] [DecidableEq E']
    (A : ℕ → Finset E) (A' : ℕ → Finset E') (U : Finset ℕ) :
    (∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A p) (A q)) →
    (∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A' p) (A' q)) →
    (∀ p ∈ U, (A p).card = (A' p).card) →
    ∀ φ : (ℕ → Option Bool) → ℕ, (∀ s t : ℕ → Option Bool, (∀ p ∈ U, s p = t p) → φ s = φ t) →
    (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E' =
      (∑ ε : E' → Bool, φ (st A' ε)) * 2 ^ Fintype.card E := by
  induction U using Finset.induction_on with
  | empty =>
    intro _ _ _ φ hφ
    have h : ∀ s : ℕ → Option Bool, φ s = φ (fun _ => none) :=
      fun s => hφ s _ (fun p hp => by simp at hp)
    have e1 : ∀ ε : E → Bool, φ (st A ε) = φ (fun _ => none) := fun ε => h _
    have e2 : ∀ ε : E' → Bool, φ (st A' ε) = φ (fun _ => none) := fun ε => h _
    simp only [e1, e2, Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool,
      smul_eq_mul]
    ring
  | insert p U₀ hp ih =>
    intro hA hA' hc φ hφ
    have hd : ∀ q ∈ U₀, Disjoint (A p) (A q) := fun q hq =>
      hA p (Finset.mem_insert_self p U₀) q (Finset.mem_insert_of_mem hq) (fun h => hp (h ▸ hq))
    have hd' : ∀ q ∈ U₀, Disjoint (A' p) (A' q) := fun q hq =>
      hA' p (Finset.mem_insert_self p U₀) q (Finset.mem_insert_of_mem hq) (fun h => hp (h ▸ hq))
    have hs := split_sum A U₀ p hd φ hφ
    have hs' := split_sum A' U₀ p hd' φ hφ
    have hIH : ∀ v : Option Bool,
        (∑ ε : E → Bool, φ (Function.update (st A ε) p v)) * 2 ^ Fintype.card E' =
          (∑ ε : E' → Bool, φ (Function.update (st A' ε) p v)) * 2 ^ Fintype.card E := by
      intro v
      refine ih
        (fun a ha b hb hab => hA a (Finset.mem_insert_of_mem ha) b (Finset.mem_insert_of_mem hb) hab)
        (fun a ha b hb hab => hA' a (Finset.mem_insert_of_mem ha) b (Finset.mem_insert_of_mem hb) hab)
        (fun a ha => hc a (Finset.mem_insert_of_mem ha))
        (fun s => φ (Function.update s p v)) ?_
      intro s t hst
      apply hφ
      intro q hq
      rw [Finset.mem_insert] at hq
      by_cases hqp : q = p
      · subst hqp
        simp
      · rw [Function.update_of_ne hqp, Function.update_of_ne hqp]
        exact hst q (hq.resolve_left hqp)
    have hsg : ∀ v : Option Bool, num A p v * 2 ^ Fintype.card E' = num A' p v * 2 ^ Fintype.card E :=
      num_transfer A A' p (hc p (Finset.mem_insert_self p U₀))
    have hpos : 0 < 2 ^ Fintype.card E * 2 ^ Fintype.card E' := by positivity
    apply Nat.eq_of_mul_eq_mul_right hpos
    calc (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E' *
          (2 ^ Fintype.card E * 2 ^ Fintype.card E')
        = ((∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E) *
            (2 ^ Fintype.card E' * 2 ^ Fintype.card E') := by ring
      _ = ∑ v : Option Bool, (num A p v * 2 ^ Fintype.card E') *
            ((∑ ε : E → Bool, φ (Function.update (st A ε) p v)) * 2 ^ Fintype.card E') := by
          rw [hs, Finset.sum_mul]
          exact Finset.sum_congr rfl (fun v _ => by ring)
      _ = ∑ v : Option Bool, (num A' p v * 2 ^ Fintype.card E) *
            ((∑ ε : E' → Bool, φ (Function.update (st A' ε) p v)) * 2 ^ Fintype.card E) :=
          Finset.sum_congr rfl (fun v _ => by rw [hsg v, hIH v])
      _ = ((∑ ε : E' → Bool, φ (st A' ε)) * 2 ^ Fintype.card E') *
            (2 ^ Fintype.card E * 2 ^ Fintype.card E) := by
          rw [hs', Finset.sum_mul]
          exact Finset.sum_congr rfl (fun v _ => by ring)
      _ = (∑ ε : E' → Bool, φ (st A' ε)) * 2 ^ Fintype.card E *
            (2 ^ Fintype.card E * 2 ^ Fintype.card E') := by ring

end AuxC

/-- Transfer: for a function `φ` of the state that depends only on the state on `U`, the mean of `φ` is the same in
two systems whose sets are pairwise disjoint on `U` and of equal sizes there. -/
theorem transfer {E : Type*} [Fintype E] [DecidableEq E] {E' : Type*} [Fintype E'] [DecidableEq E']
    (A : ℕ → Finset E) (A' : ℕ → Finset E') (U : Finset ℕ)
    (hA : ∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A p) (A q))
    (hA' : ∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A' p) (A' q))
    (hc : ∀ p ∈ U, (A p).card = (A' p).card)
    (φ : (ℕ → Option Bool) → ℕ) (hφ : ∀ s t : ℕ → Option Bool, (∀ p ∈ U, s p = t p) → φ s = φ t) :
    (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E' =
      (∑ ε : E' → Bool, φ (st A' ε)) * 2 ^ Fintype.card E := by
  exact AuxC.transfer_aux A A' U hA hA' hc φ hφ

end Share
