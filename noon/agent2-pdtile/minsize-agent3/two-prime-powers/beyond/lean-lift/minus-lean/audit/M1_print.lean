import Pnq.EvenMinusWhole
/-! Audit of the evening of 30 November (statements U⁻ and Corollary U⁻): the two statements printed with implicit
arguments and instances shown, their universe levels, and the definitions they use. -/
open Pnq
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_exists_exists_levelBad_add_card_le
set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_exists_badAt_add_card_le
set_option pp.universes true in
#check @Pnq.card_exists_exists_levelBad_add_card_le
set_option pp.universes true in
#check @Pnq.card_exists_badAt_add_card_le
set_option pp.explicit true in
#print Pnq.flipOdd
#print Pnq.flipOdd
#print Pnq.csum
#print Pnq.levelBad
#print Pnq.sg
#print Pnq.P
#print Pnq.BadAt
#print axioms Pnq.card_exists_exists_levelBad_add_card_le
#print axioms Pnq.card_exists_badAt_add_card_le
#print axioms Pnq.card_exists_exists_levelBad_le
#print axioms Pnq.card_exists_badAt_le
#print axioms Pnq.flipOdd
