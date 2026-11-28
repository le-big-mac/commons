/-
"Sharing never helps": the statement.
For every system of singles on a finite set `V` of odd numbers from 3 on, the expected number of different
values is at most that of the family on `V`:
  count V A / 2 ^ (number of elements)  ≤  count V (famA V) / 2 ^ (number of elements of the family).
-/
import Pnq.ShareDefs
import Pnq.ShareAux
import Pnq.ShareA
import Pnq.ShareF
import Pnq.ShareQ
import Pnq.ShareR

namespace Share

theorem sharing_never_helps {E : Type*} [Fintype E] [DecidableEq E] (V : Finset ℕ) (A : ℕ → Finset E)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) (hA : ∀ p ∈ V, (A p).card = p - 1) :
    count V A * 2 ^ Fintype.card (FamE V) ≤ count V (famA V) * 2 ^ Fintype.card E := by
  have h1 : count V A ≤ ∑ ε : E → Bool, Psi (share A) V (st A ε) := by
    unfold count
    refine Finset.sum_le_sum fun ε _ => ?_
    rw [vals_eq]
    exact svals_indep_card_le_Psi (share A) (share_symm A) V (st A ε)
  calc count V A * 2 ^ Fintype.card (FamE V)
      ≤ (∑ ε : E → Bool, Psi (share A) V (st A ε)) * 2 ^ Fintype.card (FamE V) :=
        Nat.mul_le_mul_right _ h1
    _ = (∑ ε : FamE V → Bool, Psi (share A) V (st (famA V) ε)) * 2 ^ Fintype.card E :=
        Psi_transfer V A hA
    _ ≤ count V (famA V) * 2 ^ Fintype.card E :=
        Nat.mul_le_mul_right _ (fam_Psi_le (share A) (share_symm A) V hV)

end Share
