/-
The order `1/√m` for the share of bad signings, second file: the pieces at one live level.
`p` prime, `i ≥ 1`, `p ∤ d`, the level `i` of `p` live.  The pieces are the occupied classes modulo
`p^(i-1)` but one, and the `p` classes modulo `p^i` of that one; their number is
`N = (number of occupied classes modulo p^(i-1)) + p - 1`.  A signing that is bad at `p^i · d` costs a
factor `1/2` for each piece but two, and Erdős's factor for a largest piece: with `s` its size
(so `m ≤ s · N`), at most `C(s, ⌊s/2⌋) · 2^(m - s) / 2^(N - 2)` signings are bad at `p^i · d`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `BadAt`, `badSet`, `live` are from
`Pnq/SignDefs.lean`; the flatness of the class sums is `classSum_eq_of_badAt` of `Pnq/SignSlice.lean`;
Erdős's bound for one value is in `Pnq/Offord.lean`.)
-/
import Mathlib
import Pnq.SignSlice
import Pnq.Offord

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-! Lemmas for the proof of `card_badSet_pieces`, in the namespace `Pnq.RootPiecesAux`. -/

namespace RootPiecesAux

/-! ### The count along a split of `ι` into pieces -/

/-- a sum over a subtype as a sum with a condition -/
theorem sum_subtype_eq {q : ι → Prop} [DecidablePred q] (f : ι → ℂ) :
    ∑ x : {k // q k}, f x = ∑ k, if q k then f k else 0 := by
  rw [← Finset.sum_filter]
  exact (Finset.sum_subtype _ (fun x => by simp) f).symm

/-- membership in a filter of `univ`, whatever the `Fintype` and decidability structures that the
set was written with (both are found by unification with the goal, not by a search) -/
theorem mem_filter_univ_of {β : Type*} {F : Fintype β} (q : β → Prop) {D : DecidablePred q}
    {x : β} (h : q x) : x ∈ @Finset.filter β q D (@Finset.univ β F) :=
  Finset.mem_filter.mpr ⟨Finset.mem_univ x, h⟩

/-- twice the middle binomial coefficient of `r ≥ 1` is at most `2^r` -/
theorem choose_half_mul_two_le {r : ℕ} (hr : 1 ≤ r) : r.choose (r / 2) * 2 ≤ 2 ^ r := by
  obtain ⟨q, hq⟩ : ∃ q, r = 2 * q + 1 ∨ r = 2 * q + 2 := ⟨(r - 1) / 2, by omega⟩
  have h2 := Nat.choose_middle_le_pow q
  have h3 : (4 : ℕ) ^ q = 2 ^ (2 * q) := by rw [pow_mul]; norm_num
  rw [h3] at h2
  rcases hq with rfl | rfl
  · have h1 : (2 * q + 1) / 2 = q := by omega
    rw [h1, pow_succ]
    exact Nat.mul_le_mul_right 2 h2
  · have h1 : (2 * q + 2) / 2 = q + 1 := by omega
    have h4 : (2 * q + 2).choose (q + 1) = (2 * q + 1).choose q + (2 * q + 1).choose (q + 1) :=
      Nat.choose_succ_succ' (2 * q + 1) q
    rw [h1, h4, Nat.choose_symm_half, pow_succ, pow_succ]
    linarith

/-- the count, all pieces constrained.  `g` sends each element to its piece; `T` is a set of pieces.
If the signings of `S` agree outside the pieces of `T`, and for each piece `y ∈ T` the signed sum
of the nonzero numbers `a k` over the piece is the same number `w y` for all signings of `S`, then
`S` has at most `∏_{y ∈ T} C(n_y, ⌊n_y/2⌋)` elements, `n_y` the size of the piece `y`. -/
theorem card_le_prod {κ : Type*} [DecidableEq κ] (g : ι → κ) (T : Finset κ) (a : ι → ℂ)
    (ha : ∀ k, a k ≠ 0) (w : κ → ℂ) (S : Finset (ι → Bool))
    (hagree : ∀ ε ∈ S, ∀ ε' ∈ S, ∀ k, g k ∉ T → ε k = ε' k)
    (hS : ∀ ε ∈ S, ∀ y ∈ T, ∑ k, (if g k = y then (sg (ε k) : ℂ) * a k else 0) = w y) :
    S.card ≤ ∏ y ∈ T,
      (Fintype.card {k // g k = y}).choose (Fintype.card {k // g k = y} / 2) := by
  -- `A y`: the signings of the piece `y` with the value `w y`; Erdős's bound for each
  have hA : ∀ y : κ, ∃ A : Finset ({k // g k = y} → Bool),
      (∀ ε' : {k // g k = y} → Bool, ∑ x, (sg (ε' x) : ℂ) * a x = w y → ε' ∈ A) ∧
        A.card ≤ (Fintype.card {k // g k = y}).choose (Fintype.card {k // g k = y} / 2) := by
    intro y
    refine ⟨_, ?_,
      card_signedSum_eq_le_complex (fun x : {k // g k = y} => a x) (fun x => ha x) (w y)⟩
    intro ε' h
    exact mem_filter_univ_of _ h
  choose A hA1 hA2 using hA
  calc S.card ≤ (T.pi A).card := by
        refine Finset.card_le_card_of_injOn
          (fun (ε : ι → Bool) (y : κ) (_ : y ∈ T) (x : {k // g k = y}) => ε x) ?_ ?_
        · intro ε hε
          rw [Finset.mem_coe, Finset.mem_pi]
          intro y hy
          apply hA1
          rw [← hS ε (Finset.mem_coe.mp hε) y hy]
          exact sum_subtype_eq (fun k => (sg (ε k) : ℂ) * a k)
        · intro ε hε ε' hε' h
          funext k
          by_cases hk : g k ∈ T
          · exact congrFun (congrFun (congrFun h (g k)) hk) ⟨k, rfl⟩
          · exact hagree ε (Finset.mem_coe.mp hε) ε' (Finset.mem_coe.mp hε') k hk
    _ = ∏ y ∈ T, (A y).card := Finset.card_pi _ _
    _ ≤ _ := Finset.prod_le_prod (fun y _ => hA2 y)

/-- the count, one piece free.  `f₀` is the free piece, `T` holds all the other pieces.  If for
each signing `ε ∈ S` and each piece `y ∈ T` the signed sum of the nonzero numbers `a k` over the
piece is a number `v y ε` that depends only on the signs of `ε` on the free piece, then `S` has at
most `2^(n_{f₀}) · ∏_{y ∈ T} C(n_y, ⌊n_y/2⌋)` elements. -/
theorem card_le_prod_mul_pow {κ : Type*} [DecidableEq κ] (g : ι → κ) (f₀ : κ) (T : Finset κ)
    (hT : ∀ k, g k ∉ T → g k = f₀) (a : ι → ℂ) (ha : ∀ k, a k ≠ 0)
    (v : κ → (ι → Bool) → ℂ)
    (hv : ∀ y ∈ T, ∀ ε ε' : ι → Bool, (∀ k, g k = f₀ → ε k = ε' k) → v y ε = v y ε')
    (S : Finset (ι → Bool))
    (hS : ∀ ε ∈ S, ∀ y ∈ T, ∑ k, (if g k = y then (sg (ε k) : ℂ) * a k else 0) = v y ε) :
    S.card ≤
      (∏ y ∈ T, (Fintype.card {k // g k = y}).choose (Fintype.card {k // g k = y} / 2)) *
        2 ^ Fintype.card {k // g k = f₀} := by
  classical
  -- sort the signings of `S` by their restriction to the free piece
  refine le_trans (Finset.card_le_mul_card_image
    (f := fun (ε : ι → Bool) (x : {k // g k = f₀}) => ε x) S _ ?_) (Nat.mul_le_mul_left _ ?_)
  · intro ε₀ hε₀
    obtain ⟨εs, hεs, rfl⟩ := Finset.mem_image.mp hε₀
    refine card_le_prod g T a ha (fun y => v y εs) _ ?_ ?_
    · intro ε hε ε' hε' k hk
      have h1 := (Finset.mem_filter.mp hε).2
      have h2 := (Finset.mem_filter.mp hε').2
      exact congrFun (h1.trans h2.symm) ⟨k, hT k hk⟩
    · intro ε hε y hy
      rw [hS ε (Finset.mem_filter.mp hε).1 y hy]
      exact hv y hy ε εs fun k hk => congrFun (Finset.mem_filter.mp hε).2 ⟨k, hk⟩
  · refine (Finset.card_le_univ _).trans_eq ?_
    rw [Fintype.card_fun, Fintype.card_bool]

/-- the count, with the numbers.  `g` sends each element to its piece; `f₀` (free) and `ℓ` are two
different pieces, both occupied.  If for each signing `ε ∈ S` and each occupied piece `y ≠ f₀` the
signed sum of the nonzero numbers `a k` over the piece is a number `v y ε` that depends only on the
signs of `ε` on `f₀`, then, with `N` the number of occupied pieces and `s` the size of `ℓ`,
`|S| · 2^(N - 2) ≤ C(s, ⌊s/2⌋) · 2^(m - s)`. -/
theorem card_mul_pow_le {κ : Type*} [DecidableEq κ] (g : ι → κ) (f₀ ℓ : κ) (hne : ℓ ≠ f₀)
    (hf₀ : f₀ ∈ Finset.univ.image g) (hℓ : ℓ ∈ Finset.univ.image g)
    (a : ι → ℂ) (ha : ∀ k, a k ≠ 0) (v : κ → (ι → Bool) → ℂ)
    (hv : ∀ y, ∀ ε ε' : ι → Bool, (∀ k, g k = f₀ → ε k = ε' k) → v y ε = v y ε')
    (S : Finset (ι → Bool))
    (hS : ∀ ε ∈ S, ∀ y ∈ Finset.univ.image g, y ≠ f₀ →
      ∑ k, (if g k = y then (sg (ε k) : ℂ) * a k else 0) = v y ε) :
    S.card * 2 ^ ((Finset.univ.image g).card - 2) ≤
      ((Finset.univ.filter fun k => g k = ℓ).card).choose
          ((Finset.univ.filter fun k => g k = ℓ).card / 2) *
        2 ^ (Fintype.card ι - (Finset.univ.filter fun k => g k = ℓ).card) := by
  -- `n y`: the size of the piece `y`
  obtain ⟨n, hn⟩ : ∃ n : κ → ℕ, ∀ y, (Finset.univ.filter fun k => g k = y).card = n y :=
    ⟨fun y => (Finset.univ.filter fun k => g k = y).card, fun _ => rfl⟩
  have hcard : ∀ y, Fintype.card {k // g k = y} = n y :=
    fun y => (Fintype.card_subtype _).trans (hn y)
  simp only [hn]
  -- `T`: the occupied pieces other than `f₀`; `T'`: those other than `f₀` and `ℓ`
  obtain ⟨T, hT⟩ : ∃ T, T = (Finset.univ.image g).erase f₀ := ⟨_, rfl⟩
  have hℓT : ℓ ∈ T := by rw [hT]; exact Finset.mem_erase.mpr ⟨hne, hℓ⟩
  have h1 : S.card ≤ (∏ y ∈ T, (n y).choose (n y / 2)) * 2 ^ n f₀ := by
    have h := card_le_prod_mul_pow g f₀ T
      (fun k hk => by
        by_contra hk'
        apply hk
        rw [hT]
        exact Finset.mem_erase.mpr ⟨hk', Finset.mem_image_of_mem g (Finset.mem_univ k)⟩)
      a ha v (fun y _ => hv y) S
      (fun ε hε y hy => by
        rw [hT] at hy
        exact hS ε hε y (Finset.mem_of_mem_erase hy) (Finset.ne_of_mem_erase hy))
    simp only [hcard] at h
    exact h
  -- every piece of `T'` is occupied, so its factor is at most half of `2^(n y)`
  have h2 : ∀ y ∈ T.erase ℓ, (n y).choose (n y / 2) * 2 ≤ 2 ^ n y := by
    intro y hy
    apply choose_half_mul_two_le
    have hy' : y ∈ Finset.univ.image g := by
      have := Finset.mem_of_mem_erase hy
      rw [hT] at this
      exact Finset.mem_of_mem_erase this
    obtain ⟨k, -, rfl⟩ := Finset.mem_image.mp hy'
    rw [← hn]
    exact Finset.card_pos.mpr ⟨k, Finset.mem_filter.mpr ⟨Finset.mem_univ k, rfl⟩⟩
  have h3 : (∏ y ∈ T.erase ℓ, (n y).choose (n y / 2)) * 2 ^ (T.erase ℓ).card ≤
      2 ^ ∑ y ∈ T.erase ℓ, n y := by
    rw [← Finset.prod_const, ← Finset.prod_mul_distrib, ← Finset.prod_pow_eq_pow_sum]
    exact Finset.prod_le_prod h2
  have h4 : (T.erase ℓ).card = (Finset.univ.image g).card - 2 := by
    rw [Finset.card_erase_of_mem hℓT, hT, Finset.card_erase_of_mem hf₀]
    omega
  -- the sizes of the pieces add up to `m`
  have h5 : n f₀ + (n ℓ + ∑ y ∈ T.erase ℓ, n y) = Fintype.card ι := by
    have h := Finset.card_eq_sum_card_image g Finset.univ
    simp only [hn] at h
    rw [Finset.add_sum_erase T n hℓT, hT, Finset.add_sum_erase _ n hf₀, ← Finset.card_univ]
    exact h.symm
  have h6 : ∏ y ∈ T, (n y).choose (n y / 2) =
      (n ℓ).choose (n ℓ / 2) * ∏ y ∈ T.erase ℓ, (n y).choose (n y / 2) :=
    (Finset.mul_prod_erase T (fun y => (n y).choose (n y / 2)) hℓT).symm
  have h7 : Fintype.card ι - n ℓ = n f₀ + ∑ y ∈ T.erase ℓ, n y := by omega
  rw [h7, ← h4, pow_add]
  calc S.card * 2 ^ (T.erase ℓ).card
      ≤ ((∏ y ∈ T, (n y).choose (n y / 2)) * 2 ^ n f₀) * 2 ^ (T.erase ℓ).card :=
        Nat.mul_le_mul_right _ h1
    _ = (n ℓ).choose (n ℓ / 2) *
          (2 ^ n f₀ * ((∏ y ∈ T.erase ℓ, (n y).choose (n y / 2)) * 2 ^ (T.erase ℓ).card)) := by
        rw [h6]; ring
    _ ≤ (n ℓ).choose (n ℓ / 2) * (2 ^ n f₀ * 2 ^ ∑ y ∈ T.erase ℓ, n y) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h3)

/-! ### Residues modulo `p^j` and `p^(j+1)` -/

/-- a residue modulo `p^(j+1)` is its residue modulo `p^j` plus its digit times `p^j` -/
theorem mod_eq_add (p j x : ℕ) :
    x % p ^ (j + 1) = x % p ^ j + x % p ^ (j + 1) / p ^ j * p ^ j := by
  have h1 : x % p ^ (j + 1) % p ^ j = x % p ^ j := by
    rw [pow_succ]
    exact Nat.mod_mul_right_mod x (p ^ j) p
  have h := Nat.mod_add_div' (x % p ^ (j + 1)) (p ^ j)
  rw [h1] at h
  exact h.symm

/-- the digit is less than `p` -/
theorem digit_lt {p : ℕ} (hp : 0 < p) (j x : ℕ) : x % p ^ (j + 1) / p ^ j < p := by
  apply Nat.div_lt_of_lt_mul
  rw [← pow_succ]
  exact Nat.mod_lt _ (pow_pos hp _)

/-- a residue `c + t p^j` modulo `p^(j+1)`, `c < p^j`: the residue modulo `p^j` is `c` and the
digit is `t` -/
theorem of_mod_eq {p : ℕ} (hp : 0 < p) (j : ℕ) {c t x : ℕ} (hc : c < p ^ j)
    (h : x % p ^ (j + 1) = c + t * p ^ j) : x % p ^ j = c ∧ x % p ^ (j + 1) / p ^ j = t := by
  have h1 : x % p ^ (j + 1) % p ^ j = x % p ^ j := by
    rw [pow_succ]
    exact Nat.mod_mul_right_mod x (p ^ j) p
  constructor
  · rw [← h1, h, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hc]
  · rw [h, Nat.add_mul_div_right c t (pow_pos hp j), Nat.div_eq_of_lt hc, zero_add]

/-! ### The pieces -/

/-- the piece of an element with the exponent `x`, for the full cell `c₀` modulo `p^j`: its class
modulo `p^(j+1)`, named by its digit (`Sum.inr`), if `x` lies in the cell `c₀`; else its cell
(`Sum.inl`) -/
def piece (p j c₀ x : ℕ) : ℕ ⊕ ℕ :=
  if x % p ^ j = c₀ then Sum.inr (x % p ^ (j + 1) / p ^ j) else Sum.inl (x % p ^ j)

/-- the coefficient of an element with the exponent `x`: `η ^ x` in the cell `c₀`, and
`ω ^ digit * η ^ x` in the other cells -/
noncomputable def coef (p j c₀ : ℕ) (η ω : ℂ) (x : ℕ) : ℂ :=
  if x % p ^ j = c₀ then η ^ x else ω ^ (x % p ^ (j + 1) / p ^ j) * η ^ x

/-- the elements of the piece `Sum.inr t` are those of the class `c₀ + t p^j` modulo `p^(j+1)` -/
theorem piece_eq_inr_iff {p : ℕ} (hp : 0 < p) (j : ℕ) {c₀ : ℕ} (hc₀ : c₀ < p ^ j) (x t : ℕ) :
    piece p j c₀ x = Sum.inr t ↔ x % p ^ (j + 1) = c₀ + t * p ^ j := by
  unfold piece
  constructor
  · intro h
    by_cases hc : x % p ^ j = c₀
    · rw [ite_eq_left hc] at h
      have ht : x % p ^ (j + 1) / p ^ j = t := Sum.inr.inj h
      have h1 := mod_eq_add p j x
      rw [hc, ht] at h1
      exact h1
    · rw [ite_eq_right hc] at h
      exact absurd h Sum.inl_ne_inr
  · intro h
    obtain ⟨h1, h2⟩ := of_mod_eq hp j hc₀ h
    rw [ite_eq_left h1, h2]

/-- the elements of the piece `Sum.inl c`, `c ≠ c₀`, are those of the cell `c` modulo `p^j` -/
theorem piece_eq_inl_iff (p j : ℕ) {c₀ c : ℕ} (hc : c ≠ c₀) (x : ℕ) :
    piece p j c₀ x = Sum.inl c ↔ x % p ^ j = c := by
  unfold piece
  constructor
  · intro h
    by_cases hk : x % p ^ j = c₀
    · rw [ite_eq_left hk] at h
      exact absurd h Sum.inr_ne_inl
    · rw [ite_eq_right hk] at h
      exact Sum.inl.inj h
  · intro h
    rw [ite_eq_right (by rw [h]; exact hc), h]

/-- the occupied pieces: the occupied cells other than `c₀`, and the `p` classes of `c₀` -/
theorem image_piece (e : ι → ℕ) {p : ℕ} (hp : 0 < p) (j : ℕ) {c₀ : ℕ} (hc₀ : c₀ < p ^ j)
    (hfull : ∀ t, t < p → ∃ k, e k % p ^ (j + 1) = c₀ + t * p ^ j) :
    (Finset.univ.image fun k => piece p j c₀ (e k)) =
      ((Finset.univ.image fun k => e k % p ^ j).erase c₀).disjSum (Finset.range p) := by
  ext y
  rcases y with c | t
  · rw [Finset.inl_mem_disjSum, Finset.mem_erase, Finset.mem_image, Finset.mem_image]
    constructor
    · rintro ⟨k, -, hk⟩
      have hne : c ≠ c₀ := by
        intro hcc
        unfold piece at hk
        by_cases h : e k % p ^ j = c₀
        · rw [ite_eq_left h] at hk
          exact absurd hk Sum.inr_ne_inl
        · rw [ite_eq_right h] at hk
          exact h ((Sum.inl.inj hk).trans hcc)
      exact ⟨hne, k, Finset.mem_univ k, (piece_eq_inl_iff p j hne (e k)).mp hk⟩
    · rintro ⟨hne, k, -, hk⟩
      exact ⟨k, Finset.mem_univ k, (piece_eq_inl_iff p j hne (e k)).mpr hk⟩
  · rw [Finset.inr_mem_disjSum, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨k, -, hk⟩
      have h := (piece_eq_inr_iff hp j hc₀ (e k) t).mp hk
      rw [← (of_mod_eq hp j hc₀ h).2]
      exact digit_lt hp j (e k)
    · intro ht
      obtain ⟨k, hk⟩ := hfull t ht
      exact ⟨k, Finset.mem_univ k, (piece_eq_inr_iff hp j hc₀ (e k) t).mpr hk⟩

/-! ### What a bad signing satisfies on each piece -/

/-- a class `t` of the cell `c₀`: for a signing that is bad at `p^(j+1) d`, the signed sum of the
coefficients over the class is the class sum of the class `t₀` -/
theorem sum_class (e : ι → ℕ) (ε : ι → Bool) {p : ℕ} (hp : p.Prime) (j : ℕ) {d : ℕ}
    (hd : ¬ p ∣ d) {η : ℂ} (hη : IsPrimitiveRoot η d) (ω : ℂ)
    (hbad : BadAt e ε (p ^ (j + 1) * d)) {c₀ : ℕ} (hc₀ : c₀ < p ^ j) {t t₀ : ℕ} (ht : t < p)
    (ht₀ : t₀ < p) :
    ∑ k, (if piece p j c₀ (e k) = Sum.inr t then (sg (ε k) : ℂ) * coef p j c₀ η ω (e k) else 0) =
      classSum e ε η (p ^ (j + 1)) (c₀ + t₀ * p ^ j) := by
  have h := classSum_eq_of_badAt e ε hp (i := j + 1) (by omega) hd hη hbad c₀ t t₀ ht ht₀
  rw [Nat.add_sub_cancel, Nat.mod_eq_of_lt hc₀] at h
  rw [← h]
  unfold classSum
  refine Finset.sum_congr rfl fun k _ => ?_
  by_cases hk : e k % p ^ (j + 1) = c₀ + t * p ^ j
  · rw [ite_eq_left hk, ite_eq_left ((piece_eq_inr_iff hp.pos j hc₀ (e k) t).mpr hk)]
    unfold coef
    rw [ite_eq_left (of_mod_eq hp.pos j hc₀ hk).1]
  · rw [ite_eq_right hk,
      ite_eq_right (fun h' => hk ((piece_eq_inr_iff hp.pos j hc₀ (e k) t).mp h'))]

/-- a cell `c ≠ c₀`: for a signing that is bad at `p^(j+1) d`, the signed sum of the coefficients
over the cell is `0` (the `p` class sums of the cell are equal, and `∑_{t<p} ω^t = 0`) -/
theorem sum_cell (e : ι → ℕ) (ε : ι → Bool) {p : ℕ} (hp : p.Prime) (j : ℕ) {d : ℕ}
    (hd : ¬ p ∣ d) {η : ℂ} (hη : IsPrimitiveRoot η d) {ω : ℂ} (hω : IsPrimitiveRoot ω p)
    (hbad : BadAt e ε (p ^ (j + 1) * d)) {c₀ c : ℕ} (hc : c < p ^ j) (hne : c ≠ c₀) :
    ∑ k, (if piece p j c₀ (e k) = Sum.inl c then (sg (ε k) : ℂ) * coef p j c₀ η ω (e k) else 0) =
      0 := by
  have hflat : ∀ t ∈ Finset.range p,
      ω ^ t * classSum e ε η (p ^ (j + 1)) (c + t * p ^ j) =
        ω ^ t * classSum e ε η (p ^ (j + 1)) (c + 0 * p ^ j) := by
    intro t ht
    have h := classSum_eq_of_badAt e ε hp (i := j + 1) (by omega) hd hη hbad c t 0
      (Finset.mem_range.mp ht) hp.pos
    rw [Nat.add_sub_cancel, Nat.mod_eq_of_lt hc] at h
    rw [h]
  have hterm : ∀ k,
      (if piece p j c₀ (e k) = Sum.inl c then (sg (ε k) : ℂ) * coef p j c₀ η ω (e k) else 0) =
        ∑ t ∈ Finset.range p, ω ^ t *
          (if e k % p ^ (j + 1) = c + t * p ^ j then (sg (ε k) : ℂ) * η ^ e k else 0) := by
    intro k
    by_cases hk : e k % p ^ j = c
    · rw [ite_eq_left ((piece_eq_inl_iff p j hne (e k)).mpr hk),
        Finset.sum_eq_single (e k % p ^ (j + 1) / p ^ j)]
      · have h1 := mod_eq_add p j (e k)
        rw [hk] at h1
        rw [ite_eq_left h1]
        unfold coef
        rw [ite_eq_right (by rw [hk]; exact hne)]
        ring
      · intro t _ ht
        rw [ite_eq_right, mul_zero]
        intro h'
        exact ht (of_mod_eq hp.pos j hc h').2.symm
      · intro h
        exact absurd (Finset.mem_range.mpr (digit_lt hp.pos j (e k))) h
    · rw [ite_eq_right (fun h' => hk ((piece_eq_inl_iff p j hne (e k)).mp h'))]
      symm
      refine Finset.sum_eq_zero fun t _ => ?_
      rw [ite_eq_right, mul_zero]
      intro h'
      exact hk (of_mod_eq hp.pos j hc h').1
  calc ∑ k, (if piece p j c₀ (e k) = Sum.inl c then (sg (ε k) : ℂ) * coef p j c₀ η ω (e k) else 0)
      = ∑ k, ∑ t ∈ Finset.range p, ω ^ t *
          (if e k % p ^ (j + 1) = c + t * p ^ j then (sg (ε k) : ℂ) * η ^ e k else 0) :=
        Finset.sum_congr rfl fun k _ => hterm k
    _ = ∑ t ∈ Finset.range p, ω ^ t * classSum e ε η (p ^ (j + 1)) (c + t * p ^ j) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun t _ => ?_
        unfold classSum
        rw [Finset.mul_sum]
    _ = ∑ t ∈ Finset.range p, ω ^ t * classSum e ε η (p ^ (j + 1)) (c + 0 * p ^ j) :=
        Finset.sum_congr rfl hflat
    _ = 0 := by rw [← Finset.sum_mul, hω.geom_sum_eq_zero hp.one_lt, zero_mul]

/-! ### The statement, with `i = j + 1` and the full cell `c₀` given -/

/-- `card_badSet_pieces` for the level `j + 1`, given a full cell `c₀` -/
theorem main (e : ι → ℕ) {p : ℕ} (hp : p.Prime) (j : ℕ) {d : ℕ} (hd : ¬ p ∣ d) {c₀ : ℕ}
    (hc₀ : c₀ < p ^ j) (hfull : ∀ t, t < p → ∃ k, e k % p ^ (j + 1) = c₀ + t * p ^ j) :
    ∃ s, s ≤ Fintype.card ι ∧
      Fintype.card ι ≤ s * ((Finset.univ.image fun k => e k % p ^ j).card + p - 1) ∧
      (badSet e (p ^ (j + 1) * d)).card *
          2 ^ ((Finset.univ.image fun k => e k % p ^ j).card + p - 3) ≤
        s.choose (s / 2) * 2 ^ (Fintype.card ι - s) := by
  have hd0 : d ≠ 0 := fun h => hd (h ▸ dvd_zero p)
  obtain ⟨η, hη⟩ : ∃ η : ℂ, IsPrimitiveRoot η d := ⟨_, Complex.isPrimitiveRoot_exp d hd0⟩
  obtain ⟨ω, hω⟩ : ∃ ω : ℂ, IsPrimitiveRoot ω p :=
    ⟨_, Complex.isPrimitiveRoot_exp p hp.pos.ne'⟩
  have himg := image_piece e hp.pos j hc₀ hfull
  -- the cell `c₀` is occupied; the number of the pieces
  have hc₀mem : c₀ ∈ Finset.univ.image fun k => e k % p ^ j := by
    obtain ⟨k, hk⟩ := hfull 0 hp.pos
    exact Finset.mem_image.mpr ⟨k, Finset.mem_univ k, (of_mod_eq hp.pos j hc₀ hk).1⟩
  have hK : 1 ≤ (Finset.univ.image fun k => e k % p ^ j).card :=
    Finset.card_pos.mpr ⟨c₀, hc₀mem⟩
  have hN : (Finset.univ.image fun k => piece p j c₀ (e k)).card =
      (Finset.univ.image fun k => e k % p ^ j).card - 1 + p := by
    rw [himg, Finset.card_disjSum, Finset.card_erase_of_mem hc₀mem, Finset.card_range]
  -- a largest piece `ℓ`, and a class `t₀` of `c₀` that is not `ℓ`: the free piece
  obtain ⟨ℓ, hℓ, hmax⟩ := Finset.exists_max_image (Finset.univ.image fun k => piece p j c₀ (e k))
    (fun y => (Finset.univ.filter fun k => piece p j c₀ (e k) = y).card)
    ⟨Sum.inr 0, by rw [himg, Finset.inr_mem_disjSum, Finset.mem_range]; exact hp.pos⟩
  obtain ⟨t₀, ht₀, hne⟩ : ∃ t₀, t₀ < p ∧ ℓ ≠ Sum.inr t₀ := by
    by_cases h : ℓ = Sum.inr 0
    · refine ⟨1, hp.one_lt, ?_⟩
      rw [h]
      intro h'
      exact absurd (Sum.inr.inj h') (by norm_num)
    · exact ⟨0, hp.pos, h⟩
  have hf₀ : (Sum.inr t₀ : ℕ ⊕ ℕ) ∈ (Finset.univ.image fun k => piece p j c₀ (e k)) := by
    rw [himg, Finset.inr_mem_disjSum, Finset.mem_range]
    exact ht₀
  refine ⟨(Finset.univ.filter fun k => piece p j c₀ (e k) = ℓ).card, ?_, ?_, ?_⟩
  · exact (Finset.card_filter_le _ _).trans_eq Finset.card_univ
  · have h := Finset.card_le_mul_card_image (f := fun k => piece p j c₀ (e k)) Finset.univ _ hmax
    rw [Finset.card_univ, hN] at h
    have hNe : (Finset.univ.image fun k => e k % p ^ j).card - 1 + p =
        (Finset.univ.image fun k => e k % p ^ j).card + p - 1 := by omega
    rw [← hNe]
    exact h
  · have hNe : (Finset.univ.image fun k => e k % p ^ j).card + p - 3 =
        (Finset.univ.image fun k => piece p j c₀ (e k)).card - 2 := by
      rw [hN]
      omega
    rw [hNe]
    refine card_mul_pow_le (fun k => piece p j c₀ (e k)) (Sum.inr t₀) ℓ hne hf₀ hℓ
      (fun k => coef p j c₀ η ω (e k)) ?_
      (fun y ε => Sum.elim (fun _ => (0 : ℂ))
        (fun _ => classSum e ε η (p ^ (j + 1)) (c₀ + t₀ * p ^ j)) y) ?_
      (badSet e (p ^ (j + 1) * d)) ?_
    · -- the coefficients are not zero
      intro k
      have h1 : η ^ e k ≠ 0 := pow_ne_zero _ (hη.ne_zero hd0)
      unfold coef
      split_ifs
      · exact h1
      · exact mul_ne_zero (pow_ne_zero _ (hω.ne_zero hp.pos.ne')) h1
    · -- the prescribed values depend only on the signs of the free piece
      intro y ε ε' hag
      rcases y with c | t
      · rfl
      · simp only [Sum.elim_inr]
        unfold classSum
        refine Finset.sum_congr rfl fun k _ => ?_
        by_cases hk : e k % p ^ (j + 1) = c₀ + t₀ * p ^ j
        · rw [ite_eq_left hk, ite_eq_left hk,
            hag k ((piece_eq_inr_iff hp.pos j hc₀ (e k) t₀).mpr hk)]
        · rw [ite_eq_right hk, ite_eq_right hk]
    · -- what a bad signing satisfies
      intro ε hε y hy hyf
      rw [mem_badSet] at hε
      rw [himg] at hy
      rcases y with c | t
      · rw [Finset.inl_mem_disjSum, Finset.mem_erase, Finset.mem_image] at hy
        obtain ⟨hcne, k, -, rfl⟩ := hy
        exact sum_cell e ε hp j hd hη hω hε (Nat.mod_lt _ (pow_pos hp.pos j)) hcne
      · rw [Finset.inr_mem_disjSum, Finset.mem_range] at hy
        exact sum_class e ε hp j hd hη ω hε hc₀ hy ht₀

end RootPiecesAux

/-- **Pieces.**  `p` prime, `i ≥ 1`, `p ∤ d`, the level `i` of `p` live for `e`.  Write `m` for the
number of elements and `N` for the number of occupied classes modulo `p^(i-1)` plus `p - 1`.  Then
there is `s ≤ m` with `m ≤ s · N` such that the signings that are bad at `p^i · d` number at most
`C(s, ⌊s/2⌋) · 2^(m - s) / 2^(N - 2)`. -/
theorem card_badSet_pieces (e : ι → ℕ) {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 1 ≤ i) {d : ℕ}
    (hd : ¬ p ∣ d) (hlive : live e p i = true) :
    ∃ s, s ≤ Fintype.card ι ∧
      Fintype.card ι ≤ s * ((Finset.univ.image fun k => e k % p ^ (i - 1)).card + p - 1) ∧
      (badSet e (p ^ i * d)).card *
          2 ^ ((Finset.univ.image fun k => e k % p ^ (i - 1)).card + p - 3) ≤
        s.choose (s / 2) * 2 ^ (Fintype.card ι - s) := by
  obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
  rw [live_iff] at hlive
  simp only [Nat.add_sub_cancel] at hlive ⊢
  obtain ⟨c₀, hc₀, hfull⟩ := hlive
  exact RootPiecesAux.main e hp j hd hc₀ hfull

end Pnq
