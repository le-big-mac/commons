import Pnq.ShareDefs
open Share

-- S01: V empty, three elements
#eval ("S01", count (E := Fin 3) (∅ : Finset ℕ) (fun p => ∅), Fintype.card (Fin 3))
-- S02: V = {3}, no other element
#eval ("S02", count (E := Fin 2) ({3} : Finset ℕ) (fun p => if p = 3 then {0, 1} else ∅), Fintype.card (Fin 2))
-- S03: V = {3}, two elements outside the set
#eval ("S03", count (E := Fin 4) ({3} : Finset ℕ) (fun p => if p = 3 then {1, 2} else ∅), Fintype.card (Fin 4))
-- S04: V = {5}, one element outside
#eval ("S04", count (E := Fin 5) ({5} : Finset ℕ) (fun p => if p = 5 then {0, 1, 2, 4} else ∅), Fintype.card (Fin 5))
-- S05: V = {9}
#eval ("S05", count (E := Fin 8) ({9} : Finset ℕ) (fun p => if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅), Fintype.card (Fin 8))
-- S06: 3 and 5 share one element
#eval ("S06", count (E := Fin 5) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else ∅), Fintype.card (Fin 5))
-- S07: A_3 inside A_5
#eval ("S07", count (E := Fin 4) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else ∅), Fintype.card (Fin 4))
-- S08: disjoint, one element outside every set
#eval ("S08", count (E := Fin 7) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else ∅), Fintype.card (Fin 7))
-- S09: disjoint; A also given (with wrong sizes) at 7 and 9, which are not in V
#eval ("S09", count (E := Fin 6) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {0, 1, 2, 3, 4, 5} else if p = 9 then {0} else ∅), Fintype.card (Fin 6))
-- S10: nested chain 3 in 5 in 7
#eval ("S10", count (E := Fin 6) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else if p = 7 then {0, 1, 2, 3, 4, 5} else ∅), Fintype.card (Fin 6))
-- S11: one element in all three sets
#eval ("S11", count (E := Fin 10) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 2, 3, 4} else if p = 7 then {0, 5, 6, 7, 8, 9} else ∅), Fintype.card (Fin 10))
-- S12: 3 and 5 share one, 7 apart
#eval ("S12", count (E := Fin 11) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else if p = 7 then {5, 6, 7, 8, 9, 10} else ∅), Fintype.card (Fin 11))
-- S13: 5 and 7 share two, 3 apart, three elements outside
#eval ("S13", count (E := Fin 13) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {4, 5, 6, 7, 8, 9} else ∅), Fintype.card (Fin 13))
-- S14: A_3 inside A_9
#eval ("S14", count (E := Fin 8) ({3, 9} : Finset ℕ) (fun p => if p = 3 then {2, 5} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅), Fintype.card (Fin 8))
-- S15: 3 and 9 disjoint
#eval ("S15", count (E := Fin 10) ({3, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 9 then {2, 3, 4, 5, 6, 7, 8, 9} else ∅), Fintype.card (Fin 10))
-- S16: 3-5 share one, 5-9 share one, 3 and 9 disjoint
#eval ("S16", count (E := Fin 12) ({3, 5, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else if p = 9 then {4, 5, 6, 7, 8, 9, 10, 11} else ∅), Fintype.card (Fin 12))
-- S17: 3, 5, 7 disjoint; A_9 = two of A_5 and all of A_7 (-3+5+7 = 9 can coincide)
#eval ("S17", count (E := Fin 12) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {6, 7, 8, 9, 10, 11} else if p = 9 then {4, 5, 6, 7, 8, 9, 10, 11} else ∅), Fintype.card (Fin 12))
-- S18: nested chain 3 in 5 in 7 in 9
#eval ("S18", count (E := Fin 8) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else if p = 7 then {0, 1, 2, 3, 4, 5} else if p = 9 then {0, 1, 2, 3, 4, 5, 6, 7} else ∅), Fintype.card (Fin 8))
-- S19: V without 3; 5 and 7 share one
#eval ("S19", count (E := Fin 9) ({5, 7} : Finset ℕ) (fun p => if p = 5 then {0, 1, 2, 3} else if p = 7 then {3, 4, 5, 6, 7, 8} else ∅), Fintype.card (Fin 9))
-- S20: 3, 5, 9 disjoint
#eval ("S20", count (E := Fin 14) ({3, 5, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 9 then {6, 7, 8, 9, 10, 11, 12, 13} else ∅), Fintype.card (Fin 14))
-- S21: 3-5, 5-7, 7-9, 3-9, 5-9 meet; only 3-7 disjoint
#eval ("S21", count (E := Fin 13) ({3, 5, 7, 9} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else if p = 7 then {4, 5, 6, 7, 8, 9} else if p = 9 then {0, 3, 6, 7, 9, 10, 11, 12} else ∅), Fintype.card (Fin 13))
-- X01: equal sets A_3 = A_5 (A_5 has 2 elements, not 4)
#eval ("X01", count (E := Fin 2) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1} else ∅), Fintype.card (Fin 2))
-- X02: three equal sets
#eval ("X02", count (E := Fin 2) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1} else if p = 7 then {0, 1} else ∅), Fintype.card (Fin 2))
-- X03: A_3 empty
#eval ("X03", count (E := Fin 2) ({3} : Finset ℕ) (fun p => if p = 3 then ∅ else ∅), Fintype.card (Fin 2))
-- X04: A_3 and A_5 empty, A_7 of three elements
#eval ("X04", count (E := Fin 3) ({3, 5, 7} : Finset ℕ) (fun p => if p = 3 then ∅ else if p = 5 then ∅ else if p = 7 then {0, 1, 2} else ∅), Fintype.card (Fin 3))
-- family on []
#eval ("Fempty", count (∅ : Finset ℕ) (famA (∅ : Finset ℕ)), Fintype.card (FamE (∅ : Finset ℕ)))
-- family on [3]
#eval ("F3", count ({3} : Finset ℕ) (famA ({3} : Finset ℕ)), Fintype.card (FamE ({3} : Finset ℕ)))
-- family on [5]
#eval ("F5", count ({5} : Finset ℕ) (famA ({5} : Finset ℕ)), Fintype.card (FamE ({5} : Finset ℕ)))
-- family on [9]
#eval ("F9", count ({9} : Finset ℕ) (famA ({9} : Finset ℕ)), Fintype.card (FamE ({9} : Finset ℕ)))
-- family on [3, 5]
#eval ("F3_5", count ({3, 5} : Finset ℕ) (famA ({3, 5} : Finset ℕ)), Fintype.card (FamE ({3, 5} : Finset ℕ)))
-- family on [5, 7]
#eval ("F5_7", count ({5, 7} : Finset ℕ) (famA ({5, 7} : Finset ℕ)), Fintype.card (FamE ({5, 7} : Finset ℕ)))
-- family on [3, 9]
#eval ("F3_9", count ({3, 9} : Finset ℕ) (famA ({3, 9} : Finset ℕ)), Fintype.card (FamE ({3, 9} : Finset ℕ)))
-- family on [3, 5, 7]
#eval ("F3_5_7", count ({3, 5, 7} : Finset ℕ) (famA ({3, 5, 7} : Finset ℕ)), Fintype.card (FamE ({3, 5, 7} : Finset ℕ)))
-- family on [3, 5, 9]
#eval ("F3_5_9", count ({3, 5, 9} : Finset ℕ) (famA ({3, 5, 9} : Finset ℕ)), Fintype.card (FamE ({3, 5, 9} : Finset ℕ)))
