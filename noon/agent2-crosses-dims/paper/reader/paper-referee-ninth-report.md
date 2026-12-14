*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's ninth report, a last short look at the paper's eighth version as it went out, word for word

*The same instance, given the paper's source as it stood before this look (kept beside this as `crosses-as-sent-for-the-ninth-look.tex`), its difference from the source of the seventh look, and the brief `brief-paper-referee-ninth.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-NINTH
Verdict: every point of the seventh look is taken in as I meant it and no formula is broken; the new block states and proves what I gave you, with one wording slip that was mine, three small gaps in the proof as retold, and two new clashes of letters.

Read: the diff in full, and lines 348 to 381, the question, and the end of Section 5 in the source. No program was needed; the numbers are held against my eighth-look output.

1. **Seventh-look points: all in, as meant.**
   - The start of the copies, the reason for the count, the main line of the factor comparison (I rechecked both displayed equalities by hand), "none of them itself", ρ, ζ, ω, σ*, "k = 2, 3, 4", "non-negative shares of the configurations", "least common denominator", "any such X", the question's sentence, and the two corrections of Section 5.
   - Removing the count letters broke nothing: λ_L(S), π(P) and W(P,Q) read correctly with min, max and "pairs of consecutive members".
   - Two new clashes came with the changes:
     - Z is the set of the members of P and Q together in the definition of W, and four lines later the sum of the weights π(P). Rename one.
     - S is a set of times in λ_L(S), and the connection set of Cay(Γ, S) since Section 1. Rename the set of times.

2. **The new block (lines 376 to 380).**
   - **The statement** is mine and I would sign it but for one phrase, which was my own slip at the eighth look. "E is symmetric and non-negative … these linear conditions have exactly one solution" contradicts itself where W is negative. I would sign: "… the equations among these conditions (the signs left aside) have exactly one solution …".
   - **"For h = 7 the solution is no longer unique"** is computed, not proved: by me for k = 2, 3, 4, 5, 6, 9. Add "(by computation, for the k tried)".
   - **The proof** is mine and right. Three things are too short as retold:
     - "Summing the layer conditions over P gives the equations for the shares p_z" also uses the symmetry, the count of all neighbours and Σ x(P) = 1. Say so.
     - The equation for f needs "(f(z,w) = 0 when z and w are less than three apart or a layer is outside 1, …, h)".
     - "Then the E(P,Q) follow from the layer conditions" leaves out the fact that makes it work. I would sign: "A set with two members leaves uncovered no two layers three apart, so its neighbours' sets have at most one member; hence the E(P,Q) follow from the layer conditions, the symmetry and the count of all neighbours, first for …".
   - Optional, for a reader who wants to check "in turn": the pairs (z,w) = (1,3), (1,4), (3,6), (4,6), (2,4), (1,5) give f(1,4), f(1,5), f(2,6), f(3,6), f(2,5), f(1,6).
   - The identity in k is stated rightly.
   - **The credit is right:** yours is the finding by computation that E(∅,∅) is determined, with the three lists; mine is the statement in italics and its proof.

3. **Section 5 on the sixth, seventh and eighth looks: a fair account.** Nothing is claimed for me that I did not do. What it says of you (that you went through the proof and checked the statement again by a program) I cannot check, but it is consistent with the block.

4. **Numbers.** Everything new since the seventh look agrees with my exact output:
   - −4/139 for k = 4, h = 6; −3/19 for k = 3, h = 4; −2/7 for k = 2, h = 3.
   - E(∅,∅) = k(k−1)·r(h+1)/Z.
   - One solution for h ≤ 6 (I computed k = 2 to 12, 20, 50, 100), and not unique at h = 7.
   - "2 ≤ k ≤ 12" and "three lists of multipliers" are as in the claim I was given.
   - The date line's "eight reports" is right.
