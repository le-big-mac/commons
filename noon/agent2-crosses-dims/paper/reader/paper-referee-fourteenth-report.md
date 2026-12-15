*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's fourteenth report, a short look at the paper's tenth version as written, word for word

*The same instance, given the paper's source as it stood before this look (kept beside this as `crosses-as-sent-for-the-fourteenth-look.tex`), the ninth version, their difference, and the brief `brief-paper-referee-fourteenth.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-FOURTEENTH
The tenth version sets my thirteenth-look statements down rightly and the proof is the one I checked; I would change five sentences, none of substance.

Read: the diff in full. No program was run.

1. **Letters and the proof.**
   - U_0, U_1, U_01, the hat, ε and Θ_j clash with nothing earlier.
   - Two clashes are new inside the paragraph:
     - j is the index of Θ_j and also the index in −1 − 2cos(jπ/(h+1)), in the same sentence.
     - x is a member of Z/p in the bracket identity and the variable of the polynomials.
   - The proof is the one I checked. Your close of h = 3 is right and shorter than mine: |U_0| = |U_1| = p − 1, so U_01 is empty as k ≤ p − 1, and Θ_j is diagonal with entries −1, whose polynomial is (x+1)².
   - The divisor figures are right: D(k,4) = 11, 19, 29 and D(k,6) = 29, 71, 139, 239, 377.

2. **The M23 paragraph.**
   - The clause on 23 is right and enough: q + 1 = 23 gives q = 22; q² + q + 1 passes from 21 to 31; q³ + q² + q + 1 passes from 15 to 40; five terms give at least 31.
   - "An example on 23 vertices is connected" is right: each component has a multiple of D(4,3) = 23 vertices.
   - Two places say slightly more than I signed; both are in item 5.

3. **Fewer than 55 vertices.** Right as written: 46 and 34 fall to the statement on two cycles (k = 4 ≤ 22, k = 5 ≤ 16, h = 3). 55, 68 and 69 are the first open cases. 58 and 62 fall as you say.

4. **Section 5.** A fair account; nothing is claimed that I did not do. One nuance: the direct search was on all graphs for three small cases and on random samples for four larger ones, so add "(in part by samples)".

5. **Sentences I would not sign, with my words.**
   - "From an example on 23 vertices … it cannot give a small one. Take it with two 2-factors …" proves this for the variant only, not for the double-cover construction of the item. I would sign: "In its variant with two 2-factors of the graph in place of the matchings of its double cover, as in [Gr], it cannot give a small one from an example on 23 vertices (degree 4, three layers): that variant gives the Cayley graph of a group of permutations of the 23 vertices …".
   - "for no two elements of M_23 does the multigraph …": my computation, and yours as described, tried elements without fixed points. I would sign: "for no two elements of M_23 without fixed points …".
   - "so that the numbers −1 − 2cos(jπ/(h+1)) are eigenvalues of X" → "so that, by the test above, the numbers −1 − 2cos(iπ/(h+1)), i = 1, …, h, are eigenvalues of X".
   - The bracket identity: write it with y in place of x.
   - "whose polynomial is therefore x² + 2x − 1": add "as √2 is not in Q(ε)".
