import Pnq.EvenDigit
/-! The four fixed statements and the fixed definition of the night of 30 November as Lean has them (printed in the
skeleton and again in the finished project; the two prints must be identical). -/
open Pnq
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
#print Pnq.flipDigit
