import Pnq.ShareDefs
open Share

-- the family on {3, 5}: 6 elements, 64 signings; K_fam = 5/8, so 40
#eval count ({3, 5} : Finset ℕ) (famA {3, 5})
#eval Fintype.card (FamE {3, 5})
-- one shared element between 3 and 5 (5 elements): N = 5/8, so 20
#eval count (E := Fin 5) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else ∅)
-- nested: A_3 inside A_5 (4 elements): N = 5/8, so 10
#eval count (E := Fin 4) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else ∅)
-- nested A_3 inside A_5 inside A_7 (6 elements): N = 337/512 - 1/512 = 21/32, so 42
#eval count (E := Fin 6) ({3, 5, 7} : Finset ℕ)
  (fun p => if p = 3 then {0, 1} else if p = 5 then {0, 1, 2, 3} else if p = 7 then {0, 1, 2, 3, 4, 5} else ∅)
-- disjoint sets on Fin 12 for {3, 5, 7}: the family's law, K_fam = 337/512, so 2696
#eval count (E := Fin 12) ({3, 5, 7} : Finset ℕ)
  (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {6, 7, 8, 9, 10, 11} else ∅)
