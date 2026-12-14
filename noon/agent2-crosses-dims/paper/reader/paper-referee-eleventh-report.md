*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's eleventh report, a short look at the paper's ninth version as written, word for word

*The same instance, given the paper's source as it stood before this look (kept beside this as `crosses-as-sent-for-the-eleventh-look.tex`), its difference from the eighth version, and the brief `brief-paper-referee-eleventh.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-ELEVENTH
Verdict: item (i) is right in every statement and every figure agrees with my tenth-look output; I would change six sentences (one clause is missing from the eigenvalue proof, one attribution is loose, one bound is overstated, one line of Section 5 claims slightly too much), and three letters clash.

Read: the diff in full. No program was needed.

1. **Item (i), sentence by sentence.**
   - **Covering argument:** complete and right. Two small additions: say that X′ "is bipartite, every vertex of degree k" before König, and that the map takes the k neighbours of g "one-to-one onto the k neighbours of v_0g".
   - **"Gross for even degree, Leemann in general":** loose. By its title, Gross's theorem needs no double cover. I would sign: "(That a connected regular graph of even degree is a Schreier graph is Gross's theorem [Gr]; that every connected regular graph is one up to a double cover is Leemann's [Le]; the group of order 2184 in (c) is an instance.)"
   - **"gives no better bound on their order than (2|V(X)|)!":** not quite. The bound (2|V(X)|)! is right, but the same construction gives 2(|V(X)|!)² at once when X′ is connected, since half of G keeps each side. I would sign: "The construction bounds their order only by (2|V(X)|)!".
   - **Eigenvalue statement:** right, but its wording is ambiguous twice. "(as it is when …)" can be read as "as it is constant", and "for j = 1, …, h" hides that the proviso is per j. I would sign: "Let X be as above and let X□P_h have a perfect code. Then −1 − 2cos(jπ/(h+1)) is an eigenvalue of X for each j = 1, …, h for which the vector c^(j) below is not constant (it is not constant when some vertex has the empty set and some vertex the set {1}; for h ≤ 6 that is so, by the unique solution in (h))."
   - **"its part orthogonal to 1 is an eigenvector of B":** not enough as it stands. I would sign: "… and, as B·1 = k·1, its part orthogonal to 1 lies in the kernel of B + 1 + 2cos(jπ/(h+1)); it is not zero, c^(j) not being constant, so it is an eigenvector of B."
   - **"as K_2□P_3 shows":** add "(k = 1)".
   - **The two censuses:** right. Add "(for five layers)" after "two graphs on 330 vertices".
   - **The pair shares:** right. Add "and the layer shares" to what f(z,w) is got from.

2. **Numbers against numbers.** All agree with my tenth-look output:
   - 5, 36, 57 and 10 graphs;
   - 4820 graphs;
   - 88, 86, 64 candidates;
   - the divisors 23, 29, 110;
   - the two graphs on 330 vertices;
   - k ≤ 12 and h ≤ 14, where my range began at k = 2, so write "2 ≤ k ≤ 12";
   - 2184;
   - the date line's ten reports.

3. **The bibliography.**
   - Gross, Holt–Royle and the two data entries are fairly marked, and the citations match my memory.
   - Leemann is fairly marked. From memory it has since appeared in a journal; check and add if so.
   - Mollard: "by its abstract it constructs perfect codes in G□G□P_2" leaves out the hypothesis. From my memory of that abstract, G is bipartite and its vertex set is assumed to split into perfect codes. I would sign: "(Not read; by its abstract, read in an index's record, it constructs a perfect code in G□G□P_2 for bipartite G whose vertex set splits into perfect codes.)"
   - The arc-transitive census: "made for [PSV]" is right to my memory; that paper says it constructs these graphs in the process.

4. **Section 5 on the tenth look.** A fair account but for one phrase. "Searched them by programs of its own, with the same result" claims slightly too much: my search gave no verdict on nine graphs of the arc-transitive census (four for three layers, five for five layers). I excluded those by the exact test. I would sign: "… searched them by programs of its own, which found no code and decided all but nine graphs; those nine it excluded by the exact test". Nothing else is claimed for me that I did not do.

5. **Letters.**
   - **c_i and c^(j)** clash with c(g), the gap factor of (h), and with the side c of Section 4. The indicator is the paper's own χ on layer i, so χ_i and χ^(j) would fit and clash with nothing.
   - **σ_j** clashes with σ and σ* of (h) and the sign σ of Lemma 7. The name is not needed: "… is a multiple of 1".
   - **v_0** is formally the function v_j of Section 2 at j = 0. Harmless, but another name for the vertex would avoid it.
   - B, s_i (the same use as in (c)), G and f are fine.
