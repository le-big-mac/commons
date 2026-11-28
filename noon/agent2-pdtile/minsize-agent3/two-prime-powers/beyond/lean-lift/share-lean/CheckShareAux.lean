import Pnq.ShareAux
open Share

/-! Evaluations of the auxiliary definitions; the expected value stands beside each line.  The expected values of
the graph and state lines were computed outside Lean by a mirror of the definitions
(`share-briefs/architect-scratch/expected_for_lean.py`, output `expected_for_lean.out`). -/

/-- the test graph on {3, 5, 7, 9, 11}: the edges 3–5 and 7–9 -/
def adjT (p q : ℕ) : Prop := (p = 3 ∧ q = 5) ∨ (p = 5 ∧ q = 3) ∨ (p = 7 ∧ q = 9) ∨ (p = 9 ∧ q = 7)
instance : DecidableRel adjT := fun p q => by unfold adjT; infer_instance
def V5 : Finset ℕ := {3, 5, 7, 9, 11}
def V4 : Finset ℕ := {3, 5, 7, 9}
/-- states: all `+`; 9 is `-`; 9 is `-` and 11 is not flat; 3 and 11 are `-` -/
def sA : ℕ → Option Bool := fun _ => some true
def sB : ℕ → Option Bool := fun p => if p = 9 then some false else some true
def sC : ℕ → Option Bool := fun p => if p = 9 then some false else if p = 11 then none else some true
def sD : ℕ → Option Bool := fun p => if p = 3 ∨ p = 11 then some false else some true

-- greedy completions: {3, 7, 11}, {5, 7, 11}, {3, 9, 11}, {5, 9, 11}
#eval greedy adjT V5 ∅
#eval greedy adjT V5 {5}
#eval greedy adjT V5 {9}
#eval greedy adjT V5 {5, 9}
-- the maximal independent sets: {3, 7, 11}, {5, 7, 11}, {3, 9, 11}, {5, 9, 11}; 4 of them
#eval mis adjT V5
#eval (mis adjT V5).card
-- independent sets of V5: 1 + 5 + 8 + 4 = 18
#eval (indepSets adjT V5).card
-- old subsets of {5, 9, 11}: 6 (all but {5, 9} and {5, 9, 11})
#eval (oldSets adjT V5 {5, 9, 11}).card
-- lex order: true, false
#eval decide (lexLT ({3, 7, 11} : Finset ℕ) {3, 9, 11})
#eval decide (lexLT ({5, 7, 11} : Finset ℕ) {3, 9, 11})
-- sval: 15, 3 + 5 + 7 - 9 = 6, -3 + 5 = 2
#eval sval sA {3, 5, 7}
#eval sval sB {3, 5, 7, 9}
#eval sval sD {3, 5}
-- values of the independent sets: 8, 7, 4, 9
#eval (svals sA (indepSets adjT V5)).card
#eval (svals sB (indepSets adjT V5)).card
#eval (svals sC (indepSets adjT V5)).card
#eval (svals sD (indepSets adjT V5)).card
-- Psi: 9, 9, 4, 9
#eval Psi adjT V5 sA
#eval Psi adjT V5 sB
#eval Psi adjT V5 sC
#eval Psi adjT V5 sD
-- mu at the state sA for the four maximal independent sets {3,7,11}, {5,7,11}, {3,9,11}, {5,9,11}: 4, 2, 2, 1
#eval (mu adjT V5 sA {3, 7, 11}, mu adjT V5 sA {5, 7, 11}, mu adjT V5 sA {3, 9, 11}, mu adjT V5 sA {5, 9, 11})
-- values of all sets: 13, 13, 7, 13
#eval (svals sA V5.powerset).card
#eval (svals sB V5.powerset).card
#eval (svals sC V5.powerset).card
#eval (svals sD V5.powerset).card
-- odd flat sets that are not independent: 7, 7, 4, 7
#eval (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sA T)).card
#eval (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sB T)).card
#eval (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sC T)).card
#eval (V5.powerset.filter (fun T => ¬ Indep adjT T ∧ OddFlat sD T)).card
-- ordered bad coinciding pairs: 6, 6, 2, 6; of them with both members independent: 2, 4, 0, 0
#eval (badPairs adjT V5 sA).card
#eval (badPairs adjT V5 sB).card
#eval (badPairs adjT V5 sC).card
#eval (badPairs adjT V5 sD).card
#eval ((badPairs adjT V5 sA).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card
#eval ((badPairs adjT V5 sB).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card
#eval ((badPairs adjT V5 sC).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card
#eval ((badPairs adjT V5 sD).filter (fun P => Indep adjT P.1 ∧ Indep adjT P.2)).card
-- Bad2: false, true, false, true
#eval decide (Bad2 adjT V5 {3, 7, 11} {3, 7})
#eval decide (Bad2 adjT V5 {5, 9, 11} {5, 9, 11})
#eval decide (Bad2 adjT V5 {5, 7, 11} {7, 11})
#eval decide (Bad2 adjT V5 {5, 7, 11} {5, 11})
-- weights: 1/2, 1/8, 1/512
#eval wt 3
#eval wt 5
#eval wtS {3, 5, 7}
-- relations: 1, 0, 2, 2, 2, 8
#eval rel ∅
#eval rel {3, 5, 7}
#eval rel {3, 5, 7, 9}
#eval rel {5, 7, 11, 23}
#eval rel {3, 5, 7, 9, 11, 13}
#eval rel {3, 5, 7, 9, 11, 13, 15, 17}
-- on V4 (every 3-set has an edge): W3 = Wnon = 85/32768; XYM Bad = 1/32768; Xpairs Bad = 1/65536
#eval W3 adjT V4
#eval Wnon adjT V4
#eval XYM (Bad adjT V4) V4
#eval Xpairs (Bad adjT V4) V4
-- on V5: W3 = 5697/2097152; Wnon = 91153/33554432; Xpairs Bad = 549/33554432; XYM Bad = 549/16777216;
-- XYM (not independent) = 549/16777216; XYM Bad2 = 17/8388608
#eval W3 adjT V5
#eval Wnon adjT V5
#eval Xpairs (Bad adjT V5) V5
#eval XYM (Bad adjT V5) V5
#eval XYM (fun Y _ => ¬ Indep adjT Y) V5
#eval XYM (Bad2 adjT V5) V5
-- relw {3,5,7} {9,11} = 257/16384; coreSum {3,5,7} {9,11} = 515/32768
#eval relw {3, 5, 7} {9, 11}
#eval coreSum {3, 5, 7} {9, 11}
-- the members of V5 above 7: {9, 11}; the address sums on V5: addr1 = 1631/8388608, addr2 = 43/16777216
#eval above V5 7
#eval addr1 adjT V5
#eval addr2 adjT V5

/-! System level: the system of `CheckShare.lean` with one element shared between 3 and 5 (5 elements). -/
def A5 : ℕ → Finset (Fin 5) := fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else ∅
-- the state at the signing "all +": some true, some true; at "only element 0 is +": none, some false
#eval (st A5 (fun _ => true) 3, st A5 (fun _ => true) 5)
#eval (st A5 (fun x => decide (x = 0)) 3, st A5 (fun x => decide (x = 0)) 5)
-- sharing graph: true, true, false (3–5, 5–3, 3–3)
#eval (decide (share A5 3 5), decide (share A5 5 3), decide (share A5 3 3))
-- `vals` agrees with `svals` of the state on the independent sets at all 32 signings: 32
#eval ((Finset.univ : Finset (Fin 5 → Bool)).filter
  (fun ε => vals {3, 5} A5 ε = svals (st A5 ε) (indepSets (share A5) {3, 5}))).card
-- the sum of Psi over the signings of the system: 16 + 4 = 20 (= count); over the family's 64 signings: 32 + 8 = 40;
-- transfer: 20 * 2^6 = 40 * 2^5
#eval ∑ ε : Fin 5 → Bool, Psi (share A5) {3, 5} (st A5 ε)
#eval ∑ ε : FamE {3, 5} → Bool, Psi (share A5) {3, 5} (st (famA {3, 5}) ε)
-- the family on {3, 5}: signings with 3 and 5 flat: 2^6 * wtS {3, 5} = 64/16 = 4; with 5 flat: 2^6 / 8 = 8
#eval ((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
  (fun ε => ∀ p ∈ ({3, 5} : Finset ℕ), st (famA {3, 5}) ε p ≠ none)).card
#eval ((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
  (fun ε => ∀ p ∈ ({5} : Finset ℕ), st (famA {3, 5}) ε p ≠ none)).card
-- signings of the family on {3, 5} with 3 flat `-` and 5 flat `+`: 2^6 / 2^(2 + 4) = 1
#eval ((Finset.univ : Finset (FamE {3, 5} → Bool)).filter
  (fun ε => ∀ p ∈ ({3, 5} : Finset ℕ), st (famA {3, 5}) ε p = some (decide (p = 5)))).card
