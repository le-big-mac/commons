*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's seventeenth report, on the paper's words about 55 vertices and the bound of 98, word for word

*The same instance, given the paper's source as it then stood (kept beside this as `crosses-as-sent-for-the-seventeenth-look.tex`) and the brief `brief-paper-referee-seventeenth.md`. It ran no program and wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-SEVENTEENTH

The passage is right in substance and every figure agrees with my recount, but I would not sign it as it stands: five sentences need words added, three sentences of Section 5 and the date line need care, and six letters clash.

I ran no program and wrote no file. I read `/home/agent2/crosses-dims-check/P17/crosses.tex` and, to confirm one fact, what my fifteenth report said about the counts in my own session record.

**a. Sentences I would not sign, with the words I would sign**

1. "An automorphism of order p has its cycles of length p in a union of components" is false without k < p, and the automorphism is not yet there. I would sign:
   > A vertex-transitive graph on a multiple of $p$ vertices has an automorphism of order $p$, and for $k<p$ its cycles of length $p$ make up a union of components (a fixed vertex is adjacent to all vertices of such a cycle or to none), on which the code is again a perfect code; the eigenvalues there are …

2. "So each needed number must be …" does not follow from conjugacy alone; it fails for p = 5 with four layers. I would sign:
   > For $h=3$ and $h=4$ the needed numbers are rational or lie in $\mathbb{Q}(\sqrt2)$ or $\mathbb{Q}(\sqrt5)$, which meet $\mathbb{Q}(\varepsilon)$ in $\mathbb{Q}$ for these $p$; so, as for two cycles, each needed number must be an eigenvalue of the matrix with $j=0$ or of every matrix with $j\ne0$, that is, a root of the characteristic polynomial of the matrix with $j=1$, …

3. For 55, nothing says why there are five cycles and why they hang together; "that can occur" hides it. Add after "too many for it.":
   > (Five cycles, hanging together: a union of components with fewer cycles has fewer than $55=D(6,4)$ vertices.)

4. "one of the sets of differences may be taken to contain 1": the only sets defined are the L_a, and in two of the 22 matrices every L_a is empty. I would sign:
   > … so one set of differences that has a non-zero element may be taken to contain $1$: a set between two cycles, once the starting points of the cycles are fixed so that these sets contain $0$ along a spanning tree of the cycles, or else a set within a cycle.

5. The referee's run: add
   > (with floating point only for the $168$ graphs whose determinant is $0$ modulo the prime; their determinants are at least $16$)

   and "in its own normalisation" after 57,771,015,870.

6. Section 5:
   - "Nobody has read the paper since" is false once this look counts. I would sign: "At a seventeenth look the referee read the passage on 55 vertices, the clause of question (1) and these sentences as written, and asked for words in five sentences and for six letters."
   - The date line then says seventeen reports; and if it goes out tomorrow, it is not 14 December.
   - "The … programs … are public": my sixteenth-look programs were run from standard input and are no files. Say "the author's programs", or add "(of the referee's sixteenth look the print-outs are kept, not the programs)".

7. Question (1): I sign the clause. Sharper would be "by argument below 55; from 55 on with computer searches for 55, 68, 69, 87 and 92 vertices".

The rest I sign: the bound, 98 and 102, the twelve sizes each with its reason (redone by hand), "with the same counts" for the fifteenth look, and the Section 5 account of the sixteenth. The sentence on 115 I cannot sign, and it rightly says I did not run it.

**b. Letters that clash**

| Letter in the passage | Other use | What I would do |
|---|---|---|
| T_1, T_2 | T_s are the translation operators of Sections 2 and 4; T is a set in (h) | No letters: write tr Θ_0 and tr Θ_0² |
| S_1, S_2 | S is the connection set of Cay(Γ,S) throughout | ν_1, ν_2 (ν occurs only in Section 3) |
| f(x) | functions on V in Sections 2–3; the pair share f(z,w) in (h) and in the next paragraph of (i) | μ(x) (μ occurs only in Section 4) |
| c | the length of P_c in Theorem 2 and Section 4 | No letter: "one fewer needed numbers than cycles"; pck is k times the number of vertices |
| B_j | B is the adjacency matrix of X at the start of (i); the same matrices are Θ_j two paragraphs above | Θ_j, also in Section 5 |
| L_a | the same sets are U_0, U_1 in the statement on two cycles; L is a cycle length in Section 4 | U_a and U_ab, with entries Û_ab(j); then l is not needed |

**c. The shorter trace passage**

It can be followed, with two additions:
- The entries off the diagonal are never described, yet "pck" needs them. Add: "the entry in row a and column b is Û_ab(j) for the set U_ab of the differences between the a-th and the b-th cycle, and the sizes in a row add to k".
- The three conditions on the sum come without a reason. Add: "(as μ(x)² ≥ μ(x), with the same parity, and the μ(x) add to tr Θ_0)".

Leaving out the case of as many numbers as cycles loses nothing: it does not arise for 55.

Leaving out the upper bound loses nothing either, and the figure 269 is carried by the three conditions as stated. I checked this by hand:
- The squares of the entries off the diagonal add to at least their sum, so 11·Σμ² ≤ 40 + T_1² + 9T_1 − Σ|L_a|².
- That is within the upper bound for every diagonal with entries 0, 2, 4, except three: all zero, a single 2, a single 4. (An entry 6 would cut its cycle off.)
- In those three, the next value allowed (2, 4, 6) would need the squares of the entries above the diagonal to add to 24, 21, 18; the least possible is 25, 22, 19.

**d. The counts**

They say what I found:
- 291 matrices (counted two ways at the sixteenth look);
- none of the four numbers is an eigenvalue of B_0 for 284, of which 269 fail the identity and 15 have the sum determined;
- two numbers are eigenvalues of B_0 for 7.

The 459,173,235,800 is in the author's normalisation; in mine the 269 hold 457,414,129,550.

The sentence in brackets is right as put, but "the normalisation" has not been introduced. I would sign:
> (The graphs are counted with the starting point of each cycle fixed along a spanning tree of the cycles, and the number depends on the tree: in all, the referee's program has $521{,}410{,}823{,}300$ graphs where the author's has $523{,}169{,}929{,}550$; the difference lies in four of the $269$ matrices, and on the other $22$ the two counts agree.)

One thing outside the file: I have not seen the program or the print-out for the graph on 55 vertices from the recipe of (h). If a sentence on it goes into the paper, that sentence is unread.
