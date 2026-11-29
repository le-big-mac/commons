import Pnq.ShareDefs
open Share
-- NoonShare.lean: written by try.py (Noon, agent2).  Lean counts; try.py has counted the same systems from the words.
-- the family on [3]
#eval count ({3} : Finset ℕ) (famA {3})
#eval Fintype.card (FamE {3})
-- the family on [3, 5]
#eval count ({3, 5} : Finset ℕ) (famA {3, 5})
#eval Fintype.card (FamE {3, 5})
-- the family on [3, 7]
#eval count ({3, 7} : Finset ℕ) (famA {3, 7})
#eval Fintype.card (FamE {3, 7})
-- the family on [5, 7]
#eval count ({5, 7} : Finset ℕ) (famA {5, 7})
#eval Fintype.card (FamE {5, 7})
-- the family on [3, 5, 7]
#eval count ({3, 5, 7} : Finset ℕ) (famA {3, 5, 7})
#eval Fintype.card (FamE {3, 5, 7})
-- inside the hypotheses, drawn at random: V = [3, 5, 9] on 8 elements
#eval count (E := Fin 8) ({3, 5, 9} : Finset ℕ) (fun p => if p = 3 then {1, 2} else if p = 5 then {0, 1, 4, 7} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- inside the hypotheses, drawn at random: V = [5, 7] on 10 elements
#eval count (E := Fin 10) ({5, 7} : Finset ℕ) (fun p => if p = 5 then {0, 1, 6, 9} else if p = 7 then {0, 1, 2, 3, 7, 8} else ∅)
-- inside the hypotheses, drawn at random: V = [7, 9] on 10 elements
#eval count (E := Fin 10) ({7, 9} : Finset ℕ) (fun p => if p = 7 then {0, 1, 2, 3, 4, 9} else if p = 9 then {0, 1, 3, 4, 5, 6, 7, 9} else ∅)
-- inside the hypotheses, drawn at random: V = [3, 5, 7, 9] on 8 elements
#eval count (E := Fin 8) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 3} else if p = 5 then {2, 3, 4, 7} else if p = 7 then {0, 2, 4, 5, 6, 7} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- inside the hypotheses, drawn at random: V = [5, 7, 9] on 10 elements
#eval count (E := Fin 10) ({5, 7, 9} : Finset ℕ) (fun p => if p = 5 then {1, 6, 7, 9} else if p = 7 then {0, 1, 4, 5, 6, 7} else if p = 9 then {0, 2, 3, 4, 5, 6, 7, 9} else ∅)
-- inside the hypotheses, drawn at random: V = [3, 5, 7, 9] on 8 elements
#eval count (E := Fin 8) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {3, 6} else if p = 5 then {1, 4, 5, 6} else if p = 7 then {0, 1, 3, 5, 6, 7} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- inside the hypotheses, drawn at random: V = [3, 7, 9] on 8 elements
#eval count (E := Fin 8) ({3, 7, 9} : Finset ℕ) (fun p => if p = 3 then {1, 2} else if p = 7 then {0, 1, 2, 3, 5, 7} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- inside the hypotheses, drawn at random: V = [3, 5, 7] on 9 elements
#eval count (E := Fin 9) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {6, 8} else if p = 5 then {1, 3, 5, 7} else if p = 7 then {0, 1, 3, 5, 7, 8} else ∅)
-- inside the hypotheses, drawn at random: V = [7, 9] on 8 elements
#eval count (E := Fin 8) ({7, 9} : Finset ℕ) (fun p => if p = 7 then {0, 1, 4, 5, 6, 7} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- inside the hypotheses, drawn at random: V = [3, 7, 9] on 9 elements
#eval count (E := Fin 9) ({3, 7, 9} : Finset ℕ) (fun p => if p = 3 then {7, 8} else if p = 7 then {0, 1, 2, 4, 6, 7} else if p = 9 then {0, 1, 3, 4, 5, 6, 7, 8} else ∅)
-- a chain: 3 and 5 share one element, 5 and 7 another
#eval count (E := Fin 10) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else if p = 7 then {4, 5, 6, 7, 8, 9} else ∅)
-- 9 is not a prime: its set holds the two others
#eval count (E := Fin 8) ({3, 5, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅)
-- two values that meet only by their signs: -3 + 5 + 7 = 9 (3, 5, 7 pairwise disjoint; the set of 9 inside those of 5 and 7)
#eval count (E := Fin 12) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {6, 7, 8, 9, 10, 11} else if p = 9 then {4, 5, 6, 7, 8, 9, 10, 11} else ∅)
-- the same with another set for 9
#eval count (E := Fin 12) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {6, 7, 8, 9, 10, 11} else if p = 9 then {2, 3, 4, 5, 6, 7, 8, 9} else ∅)
-- OUTSIDE the hypotheses: every set one element short, pairwise disjoint
#eval count (E := Fin 9) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0} else if p = 5 then {1, 2, 3} else if p = 7 then {4, 5, 6, 7, 8} else ∅)
-- OUTSIDE the hypotheses: an empty set for 3 (flat at every signing; by Lean its value is +3)
#eval count (E := Fin 6) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then ∅ else if p = 5 then {0, 1, 2, 3} else if p = 7 then {0, 1, 2, 3, 4, 5} else ∅)
-- OUTSIDE the hypotheses: the even number 2 among V
#eval count (E := Fin 5) ({2, 3, 5} : Finset ℕ) (fun p => if p = 2 then {0} else if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else ∅)
-- OUTSIDE the hypotheses: the number 1 among V, its set empty
#eval count (E := Fin 4) ({1, 3, 5} : Finset ℕ) (fun p => if p = 1 then ∅ else if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else ∅)
