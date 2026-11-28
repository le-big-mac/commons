import Pnq.ShareMain
open Share

-- the statement and the definitions as Lean has them
set_option pp.explicit true in
#check @Share.sharing_never_helps
set_option pp.explicit true in
set_option pp.notation false in
#check @Share.sharing_never_helps
set_option pp.all true in
#check @Share.sharing_never_helps

#check @FlatPlus
#check @FlatMinus
#check @Admissible
#check @value
#check @vals
#check @count
#check @FamE
#check @famA
set_option pp.explicit true in
#print FlatPlus
set_option pp.explicit true in
#print FlatMinus
set_option pp.explicit true in
#print Admissible
set_option pp.explicit true in
#print value
set_option pp.explicit true in
#print vals
set_option pp.explicit true in
#print count
set_option pp.explicit true in
#print FamE
set_option pp.explicit true in
#print famA

#print axioms Share.sharing_never_helps

-- the instances that the statement's family side uses
#synth Fintype (FamE ({3, 5} : Finset ℕ))
#synth DecidableEq (FamE ({3, 5} : Finset ℕ))
example (V : Finset ℕ) : Fintype (FamE V) := inferInstance
set_option pp.explicit true in
#check (fun (V : Finset ℕ) => (inferInstance : Fintype (FamE V)))
set_option pp.explicit true in
#check (fun (V : Finset ℕ) => (inferInstance : DecidableEq (FamE V)))
set_option pp.explicit true in
#check (fun (V : Finset ℕ) => (inferInstance : Fintype (FamE V → Bool)))
