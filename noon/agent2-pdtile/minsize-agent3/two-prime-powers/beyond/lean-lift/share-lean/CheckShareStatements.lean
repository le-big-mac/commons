import Pnq.ShareAux
open Share

/-! Instances of the stated lemmas, evaluated in Lean with the lemmas' own wording: every line must print `true`, or the values written above it.
(The graph `adjT`: the edges 3–5 and 7–9 on {3, 5, 7, 9, 11}; `adjU`: the edges 3–9, 5–11, 7–13 on
{3, 5, 7, 9, 11, 13}.)  These are tests of the wording on a few cases, not proofs. -/

def adjT (p q : ℕ) : Prop := (p = 3 ∧ q = 5) ∨ (p = 5 ∧ q = 3) ∨ (p = 7 ∧ q = 9) ∨ (p = 9 ∧ q = 7)
instance : DecidableRel adjT := fun p q => by unfold adjT; infer_instance
def adjU (p q : ℕ) : Prop := (p = 3 ∧ q = 9) ∨ (p = 9 ∧ q = 3) ∨ (p = 5 ∧ q = 11) ∨ (p = 11 ∧ q = 5) ∨
  (p = 7 ∧ q = 13) ∨ (p = 13 ∧ q = 7)
instance : DecidableRel adjU := fun p q => by unfold adjU; infer_instance
def V5 : Finset ℕ := {3, 5, 7, 9, 11}
def V6 : Finset ℕ := {3, 5, 7, 9, 11, 13}
def sA : ℕ → Option Bool := fun _ => some true
def sB : ℕ → Option Bool := fun p => if p = 9 then some false else some true
def sD : ℕ → Option Bool := fun p => if p = 3 ∨ p = 11 then some false else some true

-- file D: greedy_subset_left, greedy_spec, greedy_mem_mis (independent T), greedy_eq_self_of_mis, on V5 and V6
#eval decide (∀ T ∈ V5.powerset, T ⊆ greedy adjT V5 T ∧ ∀ w ∈ V5, w ∉ T →
  (w ∈ greedy adjT V5 T ↔ ∀ u ∈ greedy adjT V5 T, (u ∈ T ∨ u < w) → ¬ adjT w u))
#eval decide (∀ T ∈ V6.powerset, T ⊆ greedy adjU V6 T ∧ ∀ w ∈ V6, w ∉ T →
  (w ∈ greedy adjU V6 T ↔ ∀ u ∈ greedy adjU V6 T, (u ∈ T ∨ u < w) → ¬ adjU w u))
#eval decide (∀ T ∈ V6.powerset, Indep adjU T → greedy adjU V6 T ∈ mis adjU V6)
#eval decide (∀ U ∈ mis adjU V6, greedy adjU V6 U = U)
-- file E: greedy_first and two_greedy_bad on V6 (every T ⊆ U; every pair T, T')
#eval decide (∀ U ∈ mis adjU V6, ∀ T ∈ U.powerset, U ≠ greedy adjU V6 T → lexLT (greedy adjU V6 T) U)
#eval decide (∀ T ∈ V6.powerset, ∀ T' ∈ V6.powerset, Indep adjU (T ∪ T') →
  greedy adjU V6 T ≠ greedy adjU V6 T' → ¬ T' ⊆ greedy adjU V6 T → ¬ T ⊆ greedy adjU V6 T' →
  Bad2 adjU V6 (T ∪ T') (symmDiff T T'))
-- the hypotheses of two_greedy_bad are met by some pair on V6 (so the line above is not empty): true
#eval decide (∃ T ∈ V6.powerset, ∃ T' ∈ V6.powerset, Indep adjU (T ∪ T') ∧
  greedy adjU V6 T ≠ greedy adjU V6 T' ∧ ¬ T' ⊆ greedy adjU V6 T ∧ ¬ T ⊆ greedy adjU V6 T')
-- files F, G, H at three states on V5
#eval decide ((svals sA (indepSets adjT V5)).card ≤ Psi adjT V5 sA ∧
  (svals sB (indepSets adjT V5)).card ≤ Psi adjT V5 sB ∧ (svals sD (indepSets adjT V5)).card ≤ Psi adjT V5 sD)
#eval decide (2 * Psi adjT V5 sA ≤ 2 * (svals sA (indepSets adjT V5)).card +
      ((badPairs adjT V5 sA).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card)
#eval decide (2 * Psi adjT V5 sB ≤ 2 * (svals sB (indepSets adjT V5)).card +
      ((badPairs adjT V5 sB).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card)
#eval decide (2 * (svals sA (indepSets adjT V5)).card +
        2 * (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sA T)).card ≤
      2 * (svals sA V5.powerset).card +
        ((badPairs adjT V5 sA).filter (fun P => ¬ (Indep adjT P.1 ∧ Indep adjT P.2))).card)
#eval decide (2 * (svals sD (indepSets adjT V5)).card +
        2 * (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sD T)).card ≤
      2 * (svals sD V5.powerset).card +
        ((badPairs adjT V5 sD).filter (fun P => ¬ (Indep adjT P.1 ∧ Indep adjT P.2))).card)
-- file S: sign_count for three pairs (T, T'): each line prints (left side, right side); they must be equal:
-- (2, 2), (4, 4), (2, 2)
def signL (T T' : Finset ℕ) : ℕ := ((T ∪ T').powerset.filter (fun P => sval (fun p => some (decide (p ∈ P))) T =
        sval (fun p => some (decide (p ∈ P))) T')).card
def signR (T T' : Finset ℕ) : ℕ := 2 ^ ((T ∪ T').card - (symmDiff T T').card) * rel (symmDiff T T')
#eval (signL {3, 5, 7} {9}, signR {3, 5, 7} {9})
#eval (signL {3, 9, 11} {5, 7, 11}, signR {3, 9, 11} {5, 7, 11})
#eval (signL {3} {3}, signR {3} {3})
-- file K: Xpairs_le for Bad of adjT on V5
#eval decide (Xpairs (Bad adjT V5) V5 ≤ XYM (Bad adjT V5) V5 / 2)
-- file L: the constants on W = {5, 7, 9, 11, 13}, and w = 3 with the same W
#eval decide (∑ p ∈ ({5, 7, 9, 11, 13} : Finset ℕ), wt p ≤ wt 3 / 3 ∧
  ∑ p ∈ ({5, 7, 9, 11, 13} : Finset ℕ), wt p ≤ 1 / 6 ∧
  ∏ p ∈ ({5, 7, 9, 11, 13} : Finset ℕ), (1 + wt p) ≤ 6 / 5 ∧
  ∏ p ∈ ({5, 7, 9, 11, 13} : Finset ℕ), (1 + 2 * wt p) ≤ 3 / 2)
-- file L: rel_small, rel_odd_card on the subsets of {3, 5, 7, 9, 11, 13, 15}: the numbers of exceptions: 0, 0
#eval (({3, 5, 7, 9, 11, 13, 15} : Finset ℕ).powerset.filter
  (fun M => M.Nonempty ∧ M.card ≤ 3 ∧ rel M ≠ 0)).card
#eval (({3, 5, 7, 9, 11, 13, 15} : Finset ℕ).powerset.filter (fun M => Odd M.card ∧ rel M ≠ 0)).card
-- file T: rel_root_one (R = {3, 5, 7}, o = 9, 11, 15), rel_largest (R = {3, 5, 7}, Om = {9}, Wm = {11, 13, 15, 17, 19})
#eval decide (∀ o ∈ ({9, 11, 15} : Finset ℕ), ∑ D ∈ ({3, 5, 7} : Finset ℕ).powerset, rel (D ∪ {o}) ≤ 2)
#eval decide (∑ o ∈ ({11, 13, 15, 17, 19} : Finset ℕ), ∑ D ∈ ({3, 5, 7} : Finset ℕ).powerset,
  rel (D ∪ {9} ∪ {o}) ≤ 3 ^ ({3, 5, 7} : Finset ℕ).card * 2 ^ ({9} : Finset ℕ).card)
-- files M, N: relw_le, coreSum_le for R = {3, 5, 7}, W = {9, 11, 13, 15}
#eval decide (relw {3, 5, 7} {9, 11, 13, 15} ≤ 145 / 192 ∧ coreSum {3, 5, 7} {9, 11, 13, 15} ≤ 29 / 32)
-- files O, P, U: XB1_cover, addr1_le, XB2_cover, addr2_le for adjT on V5 and adjU on V6
#eval decide (XYM (fun Y _ => ¬ Indep adjT Y) V5 ≤ addr1 adjT V5 ∧ addr1 adjT V5 ≤ 87 / 32 * W3 adjT V5 ∧
  XYM (Bad2 adjT V5) V5 ≤ addr2 adjT V5 ∧ addr2 adjT V5 ≤ 29 / 32 * W3 adjT V5)
#eval decide (XYM (fun Y _ => ¬ Indep adjU Y) V6 ≤ addr1 adjU V6 ∧ addr1 adjU V6 ≤ 87 / 32 * W3 adjU V6 ∧
  XYM (Bad2 adjU V6) V6 ≤ addr2 adjU V6 ∧ addr2 adjU V6 ≤ 29 / 32 * W3 adjU V6)
-- files B, I on the family on {3, 5} (64 signings): flat_count for Y = {3, 5}, e = "5 is +";
-- fam_flat for T = {3, 5}; fam_pair for T = {3}, T' = {5} and for T = T' = {5}
#eval decide (((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
    (fun ε => ∀ p ∈ ({3, 5} : Finset ℕ), st (famA {3, 5}) ε p = some (decide (p = 5)))).card *
      2 ^ (∑ p ∈ ({3, 5} : Finset ℕ), (famA {3, 5} p).card) = 2 ^ Fintype.card (FamE {3, 5}))
#eval decide ((((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
        (fun ε => ∀ p ∈ ({3, 5} : Finset ℕ), st (famA {3, 5}) ε p ≠ none)).card : ℚ) =
      2 ^ Fintype.card (FamE {3, 5}) * wtS {3, 5})
-- each line prints (left side, right side) of fam_pair; they must be equal: (0, 0), (8, 8), (0, 0)
-- (3 and 5 never have equal values; 5 is flat at 8 signings; `{3, 5}` and `{3}` never have equal values)
def pairL (T T' : Finset ℕ) : ℚ := (((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
        (fun ε => (∀ p ∈ T ∪ T', st (famA {3, 5}) ε p ≠ none) ∧
          sval (st (famA {3, 5}) ε) T = sval (st (famA {3, 5}) ε) T')).card : ℚ)
def pairR (T T' : Finset ℕ) : ℚ := 2 ^ Fintype.card (FamE {3, 5}) * wtS (T ∪ T') * (rel (symmDiff T T') : ℚ) /
        2 ^ (symmDiff T T').card
#eval (pairL {3} {5}, pairR {3} {5})
#eval (pairL {5} {5}, pairR {5} {5})
#eval (pairL {3, 5} {3}, pairR {3, 5} {3})
