import Pnq.EvenDigit
/-! Audit scratch file 1: the four statements and the definition as Lean has them. -/
open Pnq

#check @Pnq.badAt_congr
#check @Pnq.badAt_add_left_iff
#check @Pnq.badAt_mul_left_iff
#check @Pnq.card_exists_badAt_add_card_le_of_digit
#check @Pnq.flipDigit
#check @Pnq.flipOdd
#check @Pnq.BadAt
#check @Pnq.P

set_option pp.explicit true in
#check @Pnq.badAt_congr
set_option pp.explicit true in
#check @Pnq.badAt_add_left_iff
set_option pp.explicit true in
#check @Pnq.badAt_mul_left_iff
set_option pp.explicit true in
#check @Pnq.card_exists_badAt_add_card_le_of_digit
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_exists_badAt_add_card_le_of_digit
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.badAt_mul_left_iff
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.badAt_congr
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.badAt_add_left_iff

#print Pnq.flipDigit
set_option pp.explicit true in
set_option pp.notation false in
#print Pnq.flipDigit
#print Pnq.flipOdd
#print Pnq.BadAt
#print Pnq.P
#print Pnq.sg

#print axioms Pnq.badAt_congr
#print axioms Pnq.badAt_add_left_iff
#print axioms Pnq.badAt_mul_left_iff
#print axioms Pnq.card_exists_badAt_add_card_le_of_digit
#print axioms Pnq.card_exists_badAt_add_card_le
#print axioms Pnq.flipDigit
