/-
"Sharing never helps", file G: what `Psi` counts too much is paid by bad coinciding pairs of independent sets
(the paper's Lemma 3, the part inside the independent sets).
Prover's auxiliary lemmas: in `namespace Share.AuxG` below.
-/
import Pnq.ShareD
import Pnq.ShareE

namespace Share

namespace AuxG

end AuxG

/-- Two odd flat sets with the same value that are new in two different maximal independent sets (the value is
not a value of an old subset there) form a bad pair, and both are independent. -/
theorem inside_pair_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p)
    (V : Finset ℕ) (s : ℕ → Option Bool) {U U' T T' : Finset ℕ} (hU : U ∈ mis adj V) (hU' : U' ∈ mis adj V)
    (hne : U ≠ U') (hTU : T ⊆ U) (hT : OddFlat s T) (hTU' : T' ⊆ U') (hT' : OddFlat s T')
    (hv : sval s T = sval s T') (h1 : sval s T ∉ svals s (oldSets adj V U))
    (h2 : sval s T' ∉ svals s (oldSets adj V U')) :
    (T, T') ∈ (badPairs adj V s).filter (fun P => Indep adj P.1 ∧ Indep adj P.2) := by
  sorry

/-- At every state: twice `Psi` is at most twice the number of values of the independent sets plus the number
of ordered bad coinciding pairs both of whose members are independent. -/
theorem two_Psi_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) (V : Finset ℕ)
    (s : ℕ → Option Bool) :
    2 * Psi adj V s ≤ 2 * (svals s (indepSets adj V)).card +
      ((badPairs adj V s).filter (fun P => Indep adj P.1 ∧ Indep adj P.2)).card := by
  sorry

end Share
