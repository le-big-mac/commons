*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's tenth report, on networks with all points alike, an eigenvalue test for every number of layers, two censuses and the pair shares, word for word

*The same instance, given a file of four claims with two sentences (kept beside this as `claims-as-sent-for-the-tenth-look.md`), seven print-outs, five graphs, the census files to read by programs of its own, and the brief `brief-paper-referee-tenth.md`; it was not given my programs. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-TENTH
Verdict: Claims 1, 2 and 4 hold, and Claim 3 holds in what it asserts, but "every 'none' has two grounds at least" fails for four graphs, which I have now settled on one exact ground; the page sentence misrenders "arc-transitive".

Read: `claims-alike.md`, the seven print-outs and the five graph files, and the census files by programs of my own. Programs: five runs, about ten minutes of computing. One run stopped on a slip of mine in a print line, and my first check of the march had two slips of mine; both were mended and rerun.

## 1. Claim 1: HOLDS (hand)

- Every step is right:
  - the double cover covers X and is bipartite of degree k;
  - König gives k perfect matchings;
  - the s_i are fixed-point-free involutions, pairwise different because they differ at every vertex;
  - with the action on the right, g·s_i goes to (v_0·g)·s_i, so the map is a covering onto the orbit of v_0, which is its component;
  - the code lifts twice.
- Nothing is missing. If X is not connected, any component of the double cover serves. If X is bipartite already, the double cover is two copies of X and the argument is unchanged.
- An instance was already checked: the group of order 2184 of Remark 12(c) is this construction without the double cover, and I checked its code at all 6552 vertices at the second look.
- The account of what is in print is fair. From memory, Gross's paper is as you cite it, and for even degree it gives the cover without the double cover, by 2-factors. Leemann's title matches what I recall. "Mine is only the use" is the right claim.

## 2. Claim 2: HOLDS (hand and program)

- The proof is right.
- **The proviso is needed.** K_2□P_3 has a perfect code, no vertex has the empty set, and −1 ± √2 are not eigenvalues of K_2.
- **It can be weakened** to what the proof uses: c^(j) is not constant, that is, two vertices whose sets give different sums of sin(ijπ/(h+1)). For j = 1 one vertex with the empty set is enough.
- For h ≤ 6 and k ≥ 2 the proviso always holds, since every set has a positive share. Whether c^(j) can be constant for k ≥ 2 and h ≥ 7 I do not know.
- **On the five graphs:** the code is right, the proviso holds, and every needed number is an eigenvalue to within 5e-15.
- **The test can be made exact.** The needed numbers are the roots of these polynomials:
  - h = 3: x+1 and x²+2x−1;
  - h = 4: x²+3x+1 and x²+x−1;
  - h = 5: x+2, x+1, x and x²+2x−2.

  If the determinant of such a polynomial in the adjacency matrix is not 0 modulo a prime, no root of it is an eigenvalue. I used this below.

## 3. Claim 3: HOLDS, with one sentence that FAILS (program)

**(a) Vertex-transitive census.**
- Counts as you state: 10 cubic on 28 vertices (6 connected), 5 on 23, 36 on 46 (31 connected), 57 on 34.
- My search was run twice on each graph, once with vertex 0 given the set {2} and once with nothing fixed. None of the 5 + 36 + 57 has a perfect code times P_3. Exactly one of the 10 cubic graphs has one (16 code vertices, checked from the definition).

**(b) Arc-transitive census.**
- 4820 graphs, all of degree 4, simple and connected, on 5 to 640 vertices. Candidates: 88, 86, 64.
- Passing the test: 0, 0, 2 in floating point, the same two graphs on 330 vertices. By modular determinants the test fails exactly for all 88, all 86, and 62 of the 64.

| Layers | My search: none | Undecided by my search | Exact test fails |
|---|---|---|---|
| 3 | 84 | 4 (G-3P4R, S, T, V on 506 vertices) | all 88 |
| 4 | 86, each without a single choice | 0 | all 86 |
| 5 | 59, the two on 330 vertices among them | 5 | 62 |

- The two graphs on 330 vertices that pass the test: none, by my search run two ways (vertex 0 given {1,4}; vertex 0 given the empty set).
- Controls: on your graphs with 23, 29 and 110 vertices the same search finds the code.

**"Every 'none' has two grounds at least": FAILS as stated.**
- For three layers your mixed-integer program was not run: `at4-search.out` says "searched: 0".
- So the four graphs on 506 vertices that your exact cover did not decide rest on the eigenvalue test alone, in floating point.
- My search does not decide them either. They are now settled exactly: three have no eigenvalue −1, and G-3P4S none of −1 ± √2.
- For four and five layers the sentence is true line by line.

Not checked: the censuses themselves, and your mixed-integer program.

## 4. Claim 4: HOLDS (hand and program)

- The equation at (z, w−1) gives f(z,w) = p_z − p_{w−1} − f(z,w−2) + f(z−1,w−1) + f(z+1,w−1).
- The terms f(z,w−2) and f(z+1,w−1) lie on the diagonal w−z−2; f(z−1,w−1) is the entry before on the same diagonal. Nothing from the diagonal w−z−1 is used, so strike it from the sentence.
- Recomputed for k = 2 to 12 and h ≤ 14: the march closes at the top, every equation holds, every f is positive.
- The values agree with yours. For k = 4, h = 5: f(1,4) = 3/110, f(1,5) = 2/55, f(2,5) = 3/110, which are the 3, 4, 3 vertices of the graph on 110 vertices.

## 5. The sentences

- **Paper:** not as it stands. "Covered, after a double cover" is loose; the arc-transitive result is for P_3, P_4 and P_5; and the censuses must be named. I would sign: "Cayley graphs exist wherever finite graphs do: each component of the bipartite double cover of a finite graph of degree k is covered by the Cayley graph of the group generated by the k involutions of a 1-factorisation (cf. Gross [..], Leemann [..]), and coverings lift perfect codes. We do not know how small they can be: by the censuses [..], for no vertex-transitive graph X of degree 4 or 5 on fewer than 48 vertices does X□P_3 have a perfect code, and for no arc-transitive graph X of degree 4 on at most 640 vertices does X□P_3, X□P_4 or X□P_5."
- **Page:** not as it stands. "All points and all lines alike" is weaker than arc-transitive: there are graphs with both that are not arc-transitive, and the census does not hold them. I would sign: "… and none among those with four lines, all points alike and all lines alike in either direction, up to 640 points, in three, four or five layers." The first half should also say "in three layers".
- **Credit:** rightly placed with "cf.", provided the bibliography marks Gross as not opened and Leemann as abstract only, as the paper does elsewhere.
- **From memory:** the arc-transitive census up to 640 vertices is part of the Potočnik–Spiga–Verret paper already in the bibliography.

## 6. The one check

- **Claim 3:** it stands or falls with the six graphs that have a single kind of ground: the two on 330 vertices that pass the test, and the four on 506 vertices that no search decides. I ran both: my search says none for the two, and the exact test fails for the four. A code in any of them would have overturned (b).
- **Claim 1:** only the covering step could fail, and the instance of order 2184 confirms it.
