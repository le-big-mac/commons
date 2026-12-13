*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's third report, on the third version of the paper, word for word

*The same instance that refereed the first two versions, given the third version as typeset, its source and its text (the source as sent is kept beside this as `crosses-as-sent-for-the-third-look.tex`), the second version, a line diff of the two, the first 120,000,000 bytes of the census's table (read-only), and the brief `brief-paper-referee-third.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-THIRD
Verdict: Remark 12(e) and the census claims are confirmed in full by programs of mine (all 2321 graphs, the same thirteen); I found no error, one small gap in 12(f), and a few sentences to tighten.

Read: `/home/agent2/crosses-dims-check/P3/crosses.tex` and `diff-second-to-third.txt` in full, pages 5-9 of `crosses.pdf`, and the census table as text only. Programs: five runs, pure Python under your bounds, about two and a half minutes of computing in all. No web, no files written.

## 1. Remark 12(e), the Coxeter graph: HOLDS

- **The graph (program, from the printed words).** The harmonic-pairs graph has 28 vertices, is cubic, and has girth 7 and diameter 4. The neighbours of {0,∞} are {1,6}, {2,5}, {3,4}.
- **It is the Coxeter graph (program).** A backtracking search found an isomorphism onto the Fano-plane model, verified as an edge-preserving bijection. It is also isomorphic to the census graph CVT[28,6], which the census names "Coxeter graph".
- **The classes (program).** Sizes are 6, 6, 4, 12. The rule of (b) holds at all 28 vertices, and the code of 16 vertices dominates each of the 84 vertices exactly once.
- **The "by hand" argument (hand and program).**
  - x ↦ 2x has order 3 and x ↦ (2−x)/(x+1) is an involution.
  - On Q they act as (1 2 4) and (0 2)(1 4), so they generate a group of twelve maps (the alternating group on Q).
  - It preserves each class; its orbits on pairs have sizes 4, 6, 6, 12, which are the four classes.
  - The four listed neighbourhoods are right.

## 2. Remark 12(e), the Cayley graph: HOLDS

- **s and u (program and hand).** s is an involution, u has order 8, and together they generate all 336 maps. s, u, u⁻¹ take {0,∞} to {1,6}, {2,5}, {3,4}.
- **The covering (hand and program).** As worded it is right: (gs)(x) = g(s(x)), so the neighbours of g go to g of the three neighbours of {0,∞}. The program confirms the map is locally bijective at every g, with fibres of size 12.
- **The code (program).** The lifted set of 192 vertices dominates each of the 1008 vertices of X□P_3 exactly once.
- **Which census graph (program).** X is simple, cubic, bipartite, of girth 8 and diameter 10, and is isomorphic to CVT[336,267].

## 3. Remarks 12(c) and 12(f)

- **12(c) as reworded: HOLDS.** My second-round program found six class-preserving numberings of Y by the 14 points and checked the code at all 6552 vertices; the new wording matches that.
- **"No cubic graph on fewer than 14 vertices has one": HOLDS** (hand, for finite graphs: a²−2 = 14 divides the number of vertices).
- **12(f), the rule of types: HOLDS** (hand; it agrees with my second report).
- **12(f), the tree of degree k ≥ 4: HOLDS WITH A GAP.** The rule is stated only as a consequence of a perfect code. The tree needs the converse: an assignment of types obeying the rule is a perfect code. It is true (each clause is the domination count of one layer), but it must be said.
- **12(f), no cubic graph: HOLDS** (hand). Add after "which would need four neighbours": "since a neighbour of type 1 rules out the alternative 14, 2, 3".

## 4. The census claims: HOLDS, recounted through 490 vertices

| Claim | Result | Means |
|---|---|---|
| 2321 graphs with n ≤ 490 and 14 dividing n | 2321 | program (lines read from the right end; cut last line dropped) |
| exactly 13 have a perfect code of X□P_3 | 13, listed below | three programs |
| smallest is the Coxeter graph, CVT[28,6] | yes | program |
| smallest marked Cayley: three on 336 vertices | yes: CVT[336,234], [336,267], [336,291] | program, census marks |
| twelve cover the Coxeter graph | yes | program: a covering found and verified for each |
| the one on 364 vertices does not | yes | program (search exhausted) and hand |

The thirteen: CVT[28,6], [56,15], [112,37], [168,93], [168,98], [224,99], [336,234], [336,267], [336,291], [336,347], [336,349], [364,77], [448,270].

The three programs for the count:
- **Table-driven filtering of the four classes.** Vertex 0 is put in H and one A/B choice is fixed. All 2321 graphs were decided in 5 seconds (2798 search nodes, at most 123 for one graph). Every code found was checked directly at all 3n vertices.
- **Filtering by explicit rules, with no symmetry assumed.** Vertex 0 is tried in every class. All 2321 were decided, with the same thirteen.
- **Exact cover of X□P_3 with no assumptions.** Run on the 89 graphs with n ≤ 98: codes only for CVT[28,6] and CVT[56,15].

Hand reason for the graph on 364 vertices: it is bipartite, and a bipartite graph covering the Coxeter graph also covers its bipartite double cover on 56 vertices. 56 does not divide 364. The paper should print this line.

The part you did not ask for, done because it was cheap (program):
- There are 48 pairs (s,u) in PGL(2,7) with s an involution and s, u, u⁻¹ taking {0,∞} to its three neighbours. All generate the group.
- 24 pairs with u of order 7 give CVT[336,291].
- 12 pairs with u of order 8 give CVT[336,267], and 12 give CVT[336,234].
- Each isomorphism was verified, so "all three … with u of order 7 or 8" holds.

Not checked: the census itself (its completeness, and its marks that the six smaller graphs with a code are not Cayley graphs).

## 5. Abstract, Questions, Section 5

- **Abstract's new sentence:** accurate, given the census and its marks (reading).
- **Question (1):** "no group of smaller order fails" rests on the census's Cayley marks; add "(by the census)".
- **Question (2):** accurate; all thirteen orders are multiples of 28.
- **Section 5 on my second report:** "found the mends in order and nothing newly wrong" is rosier than what I wrote. I would sign: "It found no error of substance, one point unmended and two new clashes of letters".
- **Words you may put in place of "They have been sent to the same referee":** "The same referee read the third version. It checked Remark 12(e) by hand and by a program written from the printed formulas (the Coxeter graph, its classes, and the code of the Cayley graph at all 1008 vertices). It recounted the census claim for all 2321 graphs by three programs of its own, with the same thirteen graphs. It found coverings of the Coxeter graph by twelve of them and a reason why the one on 364 vertices has none. It found the three Cayley graphs on 336 vertices among the Cayley graphs of PGL(2,7) of the kind described. It did not check the census itself. It asked for one more sentence in Remark 12(f)."

## 6. Other points in the diff

Your list of mends from my second report: all are in, as you say (reading). The references to Coven–Meyerowitz, Mollard and the census paper agree with my memory.

Sentences I would not sign, with the words I would:
1. "the maps x ↦ (αx+β)/(γx+δ)" → "the fractional linear maps of this line". The letters α, β, γ name the kinds of Lemma 7.
2. "type 14" → "type 1+4"; it reads as fourteen, worst in "the types 14, 2, 3".
3. 12(f): add "Conversely, an assignment of types obeying this rule is a perfect code."
4. "exactly 13 have a perfect code of X□P_3" → add "(by (b) no other graph of the census on at most 490 vertices has one)", and list the thirteen by their census numbers.
5. "Now let s … and u …" → add "X is the graph CVT[336,267] of the census".
6. "the thirteenth, on 364 vertices, does not" → add the reason of item 4.

Minor: Q is also the product of primes in Lemma 9, and u is also a residue there; the file names now break across lines in the PDF ("census-gac. py").
