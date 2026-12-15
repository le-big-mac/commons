*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's nineteenth report, on the paper's words about 98 vertices and the bound of 102, word for word

*The same instance, given the paper's source as it then stood (kept beside this as `crosses-as-sent-for-the-nineteenth-look.tex`) and the brief `brief-paper-referee-nineteenth.md`. It ran no program and wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-NINETEENTH

The mathematics of the paragraph on 98 vertices is right and every step you list is there, but I would not sign it as it stands: the paragraph never says what it supposes or what it proves, and its case distinction names only one of the two orbits.

I ran no program and wrote no file; I read only `/home/agent2/crosses-dims-check/P19/crosses.tex`.

**a. Sentences I would not sign, with the words I would sign**

1. The paragraph on 98 never mentions a perfect code. "D(9,3) = 98 divides its number of vertices", "−1 − √2 lies in none of them" and "again −1 is missing" have no stated hypothesis and no conclusion. I would sign, at the start:
   > Let $X$ be vertex-transitive of degree $9$ on $98$ vertices, and suppose that $X\cp P_3$ has a perfect code, so that $-1$, $-1+\sqrt2$ and $-1-\sqrt2$ are eigenvalues of $X$ (the test above); let $R$ be …

   and after "again −1 is missing": "So there is no such code."

2. "Suppose first that some element other than 1 of R fixes every vertex of Δ_2 … Otherwise R acts faithfully on Δ_1 and on Δ_2." The "otherwise" gives faithfulness on Δ_2 only. I would sign:
   > Suppose first that some element other than $1$ of $R$ fixes every vertex of one of the two orbits, say of $\Delta_2$, …

3. "and so some ϱ ∈ R moves them in Δ_1 and in Δ_2" is true, but the "so" is not earned. I would sign:
   > … and so some $\varrho\in R$ fixes none of them, in $\Delta_1$ or in $\Delta_2$ (the elements that fix them in $\Delta_i$ form a subgroup of index $7$, and a group is not the union of two proper subgroups).

4. "so |U_0| = |U_1| = 6": add "as |U_0| ≤ 8".

5. "and for the trivial character and the generators above it is none" does not parse. I would sign:
   > … and it is not one for the trivial character ($9$ and $3$) nor for the generators above ($-1\pm\sqrt2$ only).

6. "reads: 49 times a whole number equals 126": add "by the shape just found". It uses one element of U_0 ∪ {0} and of U_1 ∪ {0} in every coset, and U_01 in three cosets.

7. "given last" is not so, and two paragraphs of the item begin with "Lastly". Write "given below", and begin the paragraph "Now 98 = 2·7² vertices".

8. "The smallest sizes not decided are 102 … and 110 …": the layer shares allow 109 in between. Add:
   > ($109$, with degree $9$ and four layers, has no graph: $109\cdot9$ is odd).

9. Section 5:
   - "Nobody has read the paper since" is false once this look counts. I would sign: "At a nineteenth look the referee read the paragraph on 98 vertices, the clause of question (1) and these sentences as written, and asked for words in eight sentences and for one letter."
   - The date line then says nineteen reports.
   - The bracket on print-outs names only the sixteenth look; the eighteenth is the same. I would sign: "(the referee's programs were never files; of its sixteenth and eighteenth looks the print-outs of the runs are kept)".

10. Question (1): I sign the clause. Sharper: "(Remark R14(i): by argument, except for 55, 68, 69, 87 and 92 vertices, which fall to computer searches)". As it stands it reads as if 58 to 94 were neither.

The rest I sign: the bound, the thirteen sizes each with its reason, and the sentence on who ran what, which is mine word for word. One small thing: unlike the other passages, this one names no file for the author's program.

**b. Letters**
- **R** clashes: in item (h) of the same remark R(n) is a tail sum, and in Section 2 R is an operator on functions of z. Φ is unused in the paper.
- **H, Δ_1, Δ_2, Λ, Λ_0, Λ_1** are free.
- **ς, ϱ, ϑ** do not clash in the strict sense, but σ, ρ and θ are all used in item (h) of the same remark, and the variant forms are easy to misread in print. I would let them stand.
- **U_0, U_1, U_01, the hat, Θ** agree with the statement on two cycles. Say once "Λ written additively", since U_0 = −U_0 sits beside generators ς and ϱ.

**c. Can the paragraph be followed, and is each step there?**

Yes, with the words of a.1 to a.6. I redid each compressed step from the text alone.

| Step | There? | Note |
|---|---|---|
| The two orbits | yes | Could add "the orbits of R have 1, 7 or 49 vertices" |
| An element fixing one orbit pointwise | yes | Blocks, 0 or 7, seven complete bipartite graphs, Weyl: all there; only Δ_2 is named (a.2) |
| The regular abelian group | yes | One "and so" too quick (a.3) |
| Shape from the pair with √2, order 7 | yes | Squares adding to 9 = 3 + 6, so every number is 0 or 1 |
| Shape from the pair with √2, order 49 | yes | "Fourier inversion gives" is terse but right |
| −1 missing, another group of order 7 | yes | 7·(whole) − 49 against 7·(whole) − 9 |
| −1 missing, Λ cyclic and the group of order 49 | yes | 49·(whole) = 126; uses the shape without saying so (a.6) |
| −1 missing, ϑ of order 49 | yes | 6 ± |Û_01| ≥ 3 |

What is said that the shorter form does not carry: "Otherwise R acts faithfully on Δ_1 and on Δ_2" (a.2); "D(9,3) = 98 divides its number of vertices" and the two "missing" conclusions, which need the code (a.1); and "49 times a whole number equals 126" (a.6).

**d. Section 5 on the eighteenth look**

Right in every clause: by hand, line by line; the second part by my own program in exact arithmetic with the same counts; the lost degree, with the 49 disjoint edges; the two sentences. Only the points of a.9 need changing.
