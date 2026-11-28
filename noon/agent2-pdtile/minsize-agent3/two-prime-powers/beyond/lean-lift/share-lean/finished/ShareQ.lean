/-
"Sharing never helps", file Q (assembly 1, proved): the mean of `Psi` of the sharing graph is the same in the
system and in the family (the paper's Lemma 1 (c), the step "E_S[λ_j] = E_fam[λ_j]").
It follows from the transfer (file C) applied to each maximal independent set `U` of the sharing graph and to the
function `mu … U` of the state, which depends only on the state on `U`.
Auxiliary lemmas: in `namespace Share.AuxQ` below.
-/
import Pnq.ShareA
import Pnq.ShareC
import Pnq.ShareD

namespace Share

namespace AuxQ

/-- `mu … U` depends only on the state on `U`. -/
theorem mu_congr (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V U : Finset ℕ) {s t : ℕ → Option Bool}
    (h : ∀ p ∈ U, s p = t p) : mu adj V s U = mu adj V t U := by
  have hOF : ∀ T ∈ U.powerset, (OddFlat s T ↔ OddFlat t T) := by
    intro T hT
    rw [Finset.mem_powerset] at hT
    unfold OddFlat
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨h1, fun p hp => by rw [← h p (hT hp)]; exact h2 p hp⟩
    · rintro ⟨h1, h2⟩
      exact ⟨h1, fun p hp => by rw [h p (hT hp)]; exact h2 p hp⟩
  have hsv : ∀ T ∈ U.powerset, sval s T = sval t T := by
    intro T hT
    rw [Finset.mem_powerset] at hT
    unfold sval
    exact Finset.sum_congr rfl fun p hp => by rw [h p (hT hp)]
  have key : ∀ F : Finset (Finset ℕ), F ⊆ U.powerset → svals s F = svals t F := by
    intro F hF
    unfold svals
    have hfil : F.filter (fun T => OddFlat s T) = F.filter (fun T => OddFlat t T) :=
      Finset.filter_congr fun T hT => hOF T (hF hT)
    rw [hfil]
    exact Finset.image_congr fun T hT => hsv T (hF (Finset.mem_filter.mp (Finset.mem_coe.mp hT)).1)
  have hold : oldSets adj V U ⊆ U.powerset := by
    unfold oldSets
    exact Finset.filter_subset _ _
  unfold mu
  rw [key _ (Finset.Subset.refl _), key _ hold]

end AuxQ

/-- The sum of `Psi (share A) V` over the signings of the system, and over the signings of the family, are in
the ratio of the numbers of signings. -/
theorem Psi_transfer {E : Type*} [Fintype E] [DecidableEq E] (V : Finset ℕ) (A : ℕ → Finset E)
    (hA : ∀ p ∈ V, (A p).card = p - 1) :
    (∑ ε : E → Bool, Psi (share A) V (st A ε)) * 2 ^ Fintype.card (FamE V) =
      (∑ ε : FamE V → Bool, Psi (share A) V (st (famA V) ε)) * 2 ^ Fintype.card E := by
  have e1 : ∑ ε : E → Bool, Psi (share A) V (st A ε) =
      ∑ U ∈ mis (share A) V, ∑ ε : E → Bool, mu (share A) V (st A ε) U := by
    unfold Psi
    exact Finset.sum_comm
  have e2 : ∑ ε : FamE V → Bool, Psi (share A) V (st (famA V) ε) =
      ∑ U ∈ mis (share A) V, ∑ ε : FamE V → Bool, mu (share A) V (st (famA V) ε) U := by
    unfold Psi
    exact Finset.sum_comm
  rw [e1, e2, Finset.sum_mul, Finset.sum_mul]
  refine Finset.sum_congr rfl fun U hU => ?_
  have hU' : U ⊆ V ∧ Indep (share A) U := by
    unfold mis at hU
    rw [Finset.mem_filter, Finset.mem_powerset] at hU
    exact ⟨hU.1, hU.2.1⟩
  exact transfer A (famA V) U ((indep_share A U).mp hU'.2) (fun p _ q _ hpq => famA_disjoint V hpq)
    (fun p hp => by rw [hA p (hU'.1 hp), famA_card (hU'.1 hp)]) (fun s => mu (share A) V s U)
    (fun s t h => AuxQ.mu_congr (share A) V U h)

end Share
