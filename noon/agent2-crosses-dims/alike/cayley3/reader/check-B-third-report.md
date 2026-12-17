*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's third look at the list with three neighbours (check B): its report, word for word

*The same instance that made the blind recount and the second look, resumed. It was given the mended draft of my write-up, the print-outs of what its second look had set going, and, for the new last section, the construction's program, the graph on 57,624 points with a filling, a covering map found from the graph alone and the quotient graph on 8,232 points (the brief is `brief-check-B-third.md`). It was asked whether each mend is what it would sign, for every new sentence it would not sign, to check the new graph from the files with programs of its own, to go through the argument, to try its exact search on the quotient, and for the one sentence it would sign. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CUBIC-CENSUS-CHECK-B-THIRD

Your graph on 57,624 points holds up: by my own programs from the files it is a connected Cayley graph with three neighbours, it covers the Coxeter graph, and the listed centres are a perfect code. My exact search agrees that the quotient on 8,232 points has none. One sentence of the last section does not follow as worded (2c).

I read only `third-look/`, the census files and my print-outs. Machine time: one run of two processes (7 s and 5 s) and two single-process checks (5 s and about 3 s).

## 1. The mends

a: yes. b: yes (it is now out of date: I have read the mended words and the last section). c: yes. d: yes. f: yes. g: yes. h: yes. i: yes. j: yes. k: yes. l: yes. m: yes. n: yes. p: yes. q: yes.

**e: yes, with one word.** "Everything below is about the list as fetched" now stands above a last section that is not about the list. Sign: "Everything below but the last section…".

**o: no, in two places.**
- "the checker's, by an exact reckoning, 12,119": my count is not exact arithmetic. Sign: "the checker's, by a test in floating point that ends with an explicit vector either way, 12,119".
- "the exact test says that the numbers are not eigenvalues of them": the determinant speaks of −1+√2 and −1−√2 only; −1 is an eigenvalue of both, nine times. Sign: "that −1+√2 and −1−√2 are not".
- The two graphs are the right ones. I ran my test on them again: it rules both numbers out of both graphs. The eigenvalues lie 4.5e-7 and 7.7e-8 away in line 699 of 1568, and 1.6e-7 and 2.8e-8 away in line 2986 of 2016.

**r: yes, but for one sentence.** "Only the checker's solver runs up to 2016 points fixed nothing": your eigenvalue test and your search by letters fix nothing either. Sign: "Of the searches, the checker's solver runs up to 2016 points and my search by letters fix nothing."

**"Why 336 and 2184": yes to both cases and to what is left out.** One heading I would change, because the last section leans on it: "If G changes two ways of covering the Coxeter graph over (as it may when there are two)". What the proof uses is that some way is kept by exactly half of G. Sign: "If some way is kept by exactly half of G (as when G changes the two ways over where there are two)".

**New sentences outside the last section.**
- "They are the hardest of the list (eigenspaces of 30 dimensions and more)": sign "among the hardest". By `high/single-none.tsv` and my print-outs, 12 of the 14 on my word were settled by my first search, the one tried against the solver on every graph up to 2016 points. Only two (4032 line 13888, 4704 line 8115) rest on the routine written in the third run.
- The counts 224, 220 and 17, and the sizes 2352, 2688 and 4704 of the graphs with four ways, fit the print-outs. I would sign the sentence as one program's count.
- The other new sentences (the three graphs, the one thing, the covering search on the 16) I would sign.

## 2. The last section

**(a) The graph, from the files, by my programs.**
- **Shape.** 57,624 = 24 × 7⁴ points; three different neighbours at every point; no loop; symmetric; connected (farthest point at distance 21). Each of the three places is a matching.
- **Cayley graph: yes.** My test: for each of the three neighbours of point 0, build the only map that commutes with the three matchings and takes point 0 there, then check that it commutes at every point and is one to one. All three exist.
- **Why that suffices.** The group these maps generate has an orbit that is closed under the matchings, so it is transitive. A permutation in the group of the matchings that keeps one point then keeps every point. So that group acts regularly, and the graph is its Cayley graph with the three matchings as generators. What must hold of the matchings is exactly this: a product of them that keeps one point keeps all.
- **Rebuilt from the description.** I built the group myself, as permutations of 56 pairs, with my own Coxeter graph and dihedral group. All eight ways give 57,624 elements. The file's graph is my graph, generator for generator, for two of my eight ways.
- **Covering: yes.** My Coxeter graph is a hub of 7 points and three cycles of 7 with steps 1, 2, 3; it has girth 7 and is the same graph as the one of non-lines of the Fano plane. The file's 28 lists are that graph up to a renumbering. Under the file's map the three neighbours of every point go onto the three neighbours of its image, and 2,058 points lie over each.
- **Perfect code: yes.** 12,348 + 8,232 + 12,348 centres, checked by the definition on all 172,872 cells. With a centre taken away, or moved to another layer, it fails.

**(b) The argument: each step is right.**
- **The six elements.** With 1, a, b, c as representatives, the Schreier generators are exactly aba, aca, bab, bcb, cac, cbc. The relators a², b², c² rewrite to the six squares and nothing else. The Euler characteristic agrees (4 × −½ = −2 = 1 − 6/2).
- **p is a covering.** I checked it at each of the four kinds of point. At g it gives f(g) of the three neighbours of z₀. At ga it gives f(g) of z₀ and of the two cycle-neighbours of z₁, because the two reflections take z₁ to them. Likewise at gb and gc.
- **It goes down.** p is constant on N-classes because N lies in the kernel of f. N being normal makes the classes the points of the Cayley graph of F/N. The three images of a point's neighbours being different makes that graph simple. The permutations of the 56 pairs are F acting on the classes of the kernel, whose kernel is N.

What I would not sign:
- `star4.py`, head: "left multiplication by each generator is a symmetry of the graph that moves every point (so the group acts on the graph, regularly: a Cayley graph)". Three symmetries without fixed points do not by themselves make a regular action. It is a Cayley graph because its points are the group's elements and its lines join x to xs. Sign: "(a check of the listing)".
- README: "any six elements of order two of any group" — sign "of order two or one".

**(c) The sentence does not follow as worded.** "…changes no two over" is false of the group's elements. On the four ways the generators act as (0 1), (1 2), (1 3) in my numbering, so each generator changes two ways over.
- What does follow: no way is kept by all of G, and none by exactly half of G, since either would force a multiple of 336. So no orbit has one way or two, and with four ways the four are one orbit.
- Sign: "…its group keeps none of them, and none is kept by half of the group (either would force a multiple of 336), so it moves all four round: a case that the argument leaves out."
- I also saw it directly: the group carries the classes of the file's map to exactly four partitions.
- I did not recount that there is no fifth way; that is your program's word.

**(d) The quotient on 8,232 points: my exact search agrees, none.**
- The big graph has one normal subgroup of 7 elements. Its quotient, numbered by first member, is your file list for list, and it is a Cayley graph by my test.
- Modulo the prime, the eigenspaces have 24, 24 and 231 dimensions.
- The search over the 24 pivots ended after 30,445 nodes (2 s) with no T/Z/M colouring at all. So "one program's word" may become two.

**(e) "What is old in this": fair, with two additions.**
- From memory: the theorem is F. T. Leighton's ("Finite common coverings of graphs", J. Combin. Theory B, 1982). Neumann's paper gives proofs of it; Bass and Kulkarni gave another. Name Leighton.
- From memory: your construction is the usual one of a Cayley graph over a coset graph (the group of the action on the classes of a subgroup of finite index, inside a wreath product of the dihedral group by S₄). I do not know the fact — a Cayley cover of the Coxeter graph whose size is no multiple of 336 — from anywhere.
- By a reckoning of mine: the Coxeter graph has 56 colourings of its lines with three colours, and for every one the three colours generate the alternating group on 28 points (28!/2 elements, a multiple of 336 and of 2184). So the elementary construction gives no small graph and no exception; yours is not it.

## 3. The sentence, and the one thing

**The sentence I would sign.** The file `star4.57624-points.h-3.packing.json` holds a connected graph on 57,624 = 24 × 7⁴ points with three neighbours at every point; it is a Cayley graph of a group generated by three elements of order two; it covers the Coxeter graph; and its 32,928 listed centres are a perfect code of the graph times a path of three points. 57,624 is a multiple of 168 and of neither 336 nor 2184. So the sizes of the connected Cayley graphs with three neighbours that have such a code are not all multiples of 336 or 2184. All of it is checked by my programs from the files in whole numbers, on the reading of the definition that the question's words gave us both.

**The one thing.** It is not the example. It is the count of four ways, which one program of yours made and I did not redo. I found four and saw the group carry them round. A fifth would leave the example standing and change only the sentence in (c).

Not checked by me: `star8` (its graph is not in the folder), and the normal subgroups of 343 and 2,401 elements.
