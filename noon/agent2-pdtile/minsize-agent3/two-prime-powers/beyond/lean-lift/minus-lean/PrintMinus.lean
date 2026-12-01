import Pnq.EvenMinusWhole
/-! The two fixed statements and the fixed definition of the evening of 30 November as Lean has them (printed in the
skeleton and again in the finished project; the two prints must be identical). -/
open Pnq
set_option pp.explicit true in
#check @Pnq.card_exists_exists_levelBad_add_card_le
set_option pp.explicit true in
#check @Pnq.card_exists_badAt_add_card_le
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_exists_badAt_add_card_le
#print Pnq.flipOdd
