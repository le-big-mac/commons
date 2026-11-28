import Pnq.ShareDefs
open Share

-- which instances sit inside vals and count
set_option pp.explicit true in
set_option pp.notation false in
#print Share.vals
set_option pp.explicit true in
set_option pp.notation false in
#print Share.count
set_option pp.explicit true in
set_option pp.notation false in
#print Share.famA
#print Share.instDecidableFlatPlus
#print Share.instDecidableAdmissible

-- the family's sets: sizes at members of V, at a number outside V, disjointness
#eval ("card famA {3,5,9} at 3, 5, 9, 7, 0, 4",
  (famA ({3, 5, 9} : Finset ℕ) 3).card, (famA ({3, 5, 9} : Finset ℕ) 5).card, (famA ({3, 5, 9} : Finset ℕ) 9).card,
  (famA ({3, 5, 9} : Finset ℕ) 7).card, (famA ({3, 5, 9} : Finset ℕ) 0).card, (famA ({3, 5, 9} : Finset ℕ) 4).card)
#eval ("famA {3,5,9}: 3-5, 3-9, 5-9 disjoint",
  decide (Disjoint (famA ({3, 5, 9} : Finset ℕ) 3) (famA ({3, 5, 9} : Finset ℕ) 5)),
  decide (Disjoint (famA ({3, 5, 9} : Finset ℕ) 3) (famA ({3, 5, 9} : Finset ℕ) 9)),
  decide (Disjoint (famA ({3, 5, 9} : Finset ℕ) 5) (famA ({3, 5, 9} : Finset ℕ) 9)))
#eval ("union of famA {3,5,9} is everything",
  decide (famA ({3, 5, 9} : Finset ℕ) 3 ∪ famA ({3, 5, 9} : Finset ℕ) 5 ∪ famA ({3, 5, 9} : Finset ℕ) 9 = Finset.univ))
#eval ("card FamE of {3,5,7,9}, {3,5,11,13}, {0}, {1}, {2}, {0,1,2,3}",
  Fintype.card (FamE ({3, 5, 7, 9} : Finset ℕ)), Fintype.card (FamE ({3, 5, 11, 13} : Finset ℕ)),
  Fintype.card (FamE ({0} : Finset ℕ)), Fintype.card (FamE ({1} : Finset ℕ)), Fintype.card (FamE ({2} : Finset ℕ)),
  Fintype.card (FamE ({0, 1, 2, 3} : Finset ℕ)))

-- an empty set: both FlatPlus and FlatMinus hold; value takes +
#eval ("A 3 empty: FlatPlus, FlatMinus, Admissible {3}, value {3}",
  decide (FlatPlus (E := Fin 2) (fun _ => ∅) (fun _ => false) 3),
  decide (FlatMinus (E := Fin 2) (fun _ => ∅) (fun _ => false) 3),
  decide (Admissible (E := Fin 2) (fun _ => ∅) (fun _ => false) {3}),
  value (E := Fin 2) (fun _ => ∅) (fun _ => false) {3})
-- a nonempty set, all signs false (minus): value is -3; all true: +3; mixed: not admissible (value would be -3)
#eval ("A 3 = {0,1}: all minus, all plus, mixed: (Admissible {3}, value {3})",
  decide (Admissible (E := Fin 2) (fun _ => {0, 1}) (fun _ => false) {3}),
  value (E := Fin 2) (fun _ => {0, 1}) (fun _ => false) {3},
  decide (Admissible (E := Fin 2) (fun _ => {0, 1}) (fun _ => true) {3}),
  value (E := Fin 2) (fun _ => {0, 1}) (fun _ => true) {3},
  decide (Admissible (E := Fin 2) (fun _ => {0, 1}) (fun x => decide (x = 0)) {3}),
  value (E := Fin 2) (fun _ => {0, 1}) (fun x => decide (x = 0)) {3})
-- vals at one signing of the system S17: elements 0, 1 minus, the rest plus: {3,5,7} gives -3+5+7 = 9 = value of {9}
#eval ("S17 at the signing 0,1 minus, rest plus: vals",
  vals (E := Fin 12) ({3, 5, 7, 9} : Finset ℕ)
    (fun p => if p = 3 then {0, 1} else if p = 5 then {2, 3, 4, 5} else if p = 7 then {6, 7, 8, 9, 10, 11}
      else if p = 9 then {4, 5, 6, 7, 8, 9, 10, 11} else ∅)
    (fun x => decide (2 ≤ x.val)))
-- A changed outside V only: same count (V = {3, 5}; A 7 and A 9 differ)
#eval ("A changed outside V",
  count (E := Fin 6) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else ∅),
  count (E := Fin 6) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else Finset.univ),
  count (E := Fin 6) ({3, 5} : Finset ℕ) (fun p => if p = 3 then {0, 1} else if p = 5 then {1, 2, 3, 4} else {5}))
