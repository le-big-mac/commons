*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's eighth report, on a quantity that the conditions fix in piles of at most six layers, word for word

*The same instance, given a file of two claims with two sentences (kept beside this as `claims-as-sent-for-the-eighth-look.md`), three files of multipliers and the brief `brief-paper-referee-eighth.md`; it was not given my program. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. It found more than was claimed: in piles of at most six layers the conditions fix every unknown, for every number of neighbours, and it gave the reason.*

CROSSES-PAPER-REFEREE-EIGHTH
Verdict: Claims A and B hold, and more is true: for h ≤ 6 the conditions fix every unknown, not only E(∅,∅), for every k ≥ 2, and I can give the reason by hand.

Read: `claims-pin.md` and the three multiplier files in `/home/agent2/crosses-dims-check/P8/`. Programs: three runs, about five seconds of computing; exact fractions except one floating-point linear program, which I then backed by exact certificates.

## 1. The setting: HOLDS (hand)

- Symmetry, "E(P,Q) = 0 unless Q lies in U(P)", the layer condition, the count of all neighbours and the sum of shares are all true of every finite X with a perfect code.
- Nothing is counted twice or missed. Two neighbours can share a set only if it is empty, and ordered pairs count them separately. Empty neighbours enter the count of all neighbours and no layer condition.
- E(∅,∅) is twice the number of edges between vertices with empty set, over |V(X)|, so it is at least 0.

## 2. Claim A: HOLDS (program, exact)

I built the conditions from the setting alone and applied your multipliers.

| (k, h) | Kinds | Pairs | Conditions | What is left | Right side |
|---|---|---|---|---|---|
| (4, 6) | 13 | 29 | 46 | E{∅,∅}, coefficient 1 | −4/139 |
| (3, 4) | 6 | 9 | 17 | E{∅,∅}, coefficient 1 | −3/19 |
| (2, 3) | 4 | 5 | 10 | E{∅,∅}, coefficient 1 | −2/7 |

The counts are yours. In the first file 42 multipliers are not zero, as you say.

## 3. Claim B: HOLDS, and more (program and hand)

- **By exact linear algebra** (k = 2 to 12, 20, 50, 100; h = 1 to 6): the conditions are consistent and fix every unknown. The whole solution is π(P)/Z for the shares and k·W(P,Q)/Z for the joinings, with π, W, Z as in 12(h). In particular E(∅,∅) = k(k−1)·r(h+1)/Z.
- **h = 7** (k = 2, 3, 4, 5, 6, 9): two free dimensions; E(∅,∅) is not fixed; 11 of the 19 shares are. For h = 8 there are ten free dimensions.
- **Why, for every k at once** (hand):
  - The layer shares p_z follow from the conditions: summing the layer conditions over all P and using symmetry gives p_{z−1} + (k+1)p_z + p_{z+1} = 1, which has one solution.
  - For layers z, w two apart at least, count the joinings between sets holding z and sets holding w from both ends. With f(z,w) the share of vertices whose set holds both, this gives f(z,w−1) + f(z,w+1) − f(z−1,w) − f(z+1,w) = p_z − p_w.
  - For h ≤ 6 these equations give each f in turn: f(1,4) = p_1 − p_3, f(1,5) = p_1 − p_4, f(2,6) = p_6 − p_3, f(3,6) = p_6 − p_4, then f(2,5) and f(1,6). Since kinds have at most two members, f(a,b) is the share of the kind {a,b}. So all shares are fixed.
  - The joinings then follow outward. A two-member kind leaves uncovered only layers that single-member kinds can hold, so its joinings are its share. Then the one-member kinds follow from their layer conditions, then the empty kind.
  - The value: π/Z and kW/Z satisfy the conditions for every k ≥ 5 by 12(h). Each condition is an identity between rational functions of k, so it holds for k = 2, 3, 4 too.
- **Why it stops at 7:** there the kind {1,4,7} has three members, and {1,5} leaves 3 and 7 uncovered, which one neighbour {3,7} or two neighbours can hold.

## 4. "A second proof of the case h = 6": HOLDS

- **What it proves:** no finite graph with exactly four neighbours at every vertex has a perfect code times P_6. Likewise k = 3 at h = 4 and k = 2 at h = 3.
- **What it also proves, which the claims do not say:** since every unknown is fixed for h ≤ 6, any negative W is a proof. Negative entries occur for k = 2 at h = 3, 4, 5, 6, for k = 3 at h = 4, 5, 6, and for k = 4 at h = 6. So "that proves nothing there" for k = 2, h = 5, 6 is true of E(∅,∅) only; for instance E({5},∅) is negative there.
- **What it does not prove:** anything for h ≥ 7 by this route, since E(∅,∅) is not fixed; and nothing about the lowest layers of a higher pile, since the conditions use the top layer exactly.
- **An addition:** the conditions with all their signs still have no solution beyond six layers. In floating point this holds for k = 4 at h = 6 to 10, k = 3 at h = 4 to 10, and k = 2 at h = 3 to 10. I checked exact certificates of my own for k = 4 at h = 7, 8, 9, for k = 3 at h = 7, 8, and for k = 2 at h = 7, 8. So the pair form reaches further than one combination for E(∅,∅). I did not try the lowest layers of a higher pile.

## 5. The two sentences

- **Paper:** I would not sign it as it stands, for three reasons.
  - π(P) stands for the share and, in the same sentence, for the weight of 12(h).
  - The condition "E(P,Q) = 0 unless Q lies in the layers P leaves uncovered" is used but not stated.
  - "2 ≤ k ≤ 12 (an exact computation)" and "determine E(∅,∅)" both say less than is true.

  I would sign: "For h ≤ 6 it is more. Let x(P) be the share of the vertices of a finite X with set P, and E(P,Q) the number of ordered pairs of adjacent vertices with sets P and Q, divided by |V(X)|. Then E is symmetric and non-negative, E(P,Q) = 0 unless Q lies in the layers that P leaves uncovered, Σ_{Q∋z} E(P,Q) = x(P) for every such layer z, Σ_Q E(P,Q) = k·x(P), and Σ_P x(P) = 1. For h ≤ 6 and every k ≥ 2 these linear conditions have exactly one solution, x(P) = π(P)/Z and E(P,Q) = k·W(P,Q)/Z, where Z is the sum of the weights π(P). So there a negative W proves that no finite graph exists: E(∅,∅) = k(k−1)·r(h+1)/Z is −4/139 for k = 4, h = 6, −3/19 for k = 3, h = 4, and −2/7 for k = 2, h = 3. For h = 7 the solution is no longer unique and E(∅,∅) is not determined."
- **Page:** I would sign it with two small changes: "no centre above them in any layer", and "a figure above 0" → "a positive figure".
- **"The sign of r is a proof":** fair. For the three cases your files are exact certificates, which I checked. In general the value is now derived, by the uniqueness argument of item 3 and the identity in k.
