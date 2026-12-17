*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's fifth look at the list with three neighbours (check B): the graph on 26,208 points, and a making of its own; its report, word for word

*The same instance that made the blind recount and the four looks before, resumed. It was given the graph on 26,208 points with its filling, its map and the three colours it was made from, the section that the write-up would get ("Added on 17 December") as it then stood, the program's head and the print-outs behind the section's figures (the brief is `brief-check-B-fifth.md`). It was asked to check the graph from the file with programs of its own, to list the group again from the three colours and to say what group it is, for every sentence of the section that it would not sign, and for the one sentence it would sign. It found more than was asked: a making of its own that gives a filled Cayley graph at every multiple of 336 points, with the graph on 5,040 points built and checked. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves. One place is changed in this copy and marked: where the report names the file of its run in the harness's folder, the copy names the print-out as it is kept here.*

CUBIC-CENSUS-CHECK-B-FIFTH

The graph on 26,208 points holds: by my own programs from the file it is a connected Cayley graph with three neighbours, the map is a covering of the Coxeter graph, and the centres are a perfect code. Two sentences about it do not hold. Its group is not the product you name. And it is not the smallest filled Cayley graph above 5000 points: I built one on 5,040.

I read only `fifth-look/`, the census files and my print-outs. Machine time: two runs of two processes (3 s and 14 s; 1 s and 91 s).

## 1. The graph, from the file

- **Number of points.** 26,208 = 2⁵ × 3² × 7 × 13 = 78 × 336 = 12 × 2184; a multiple of 168 and of 84.
- **Shape.** Three different neighbours at every point; no loop; symmetric; connected (farthest point at distance 18). Each of the three places is a matching.
- **Cayley graph: yes, by my test.** For each of the three neighbours of point 0, the map that commutes with the three matchings and takes point 0 there exists, is one to one and commutes at every point.
- **Covering: yes.** The file's 28 lists are my Coxeter graph up to a renumbering. The three neighbours of every point go onto the three neighbours of its image; 936 points lie over each.
- **Perfect code: yes.** 5,616 + 3,744 + 5,616 = 14,976 centres, checked by the definition on all 78,624 cells. With a centre taken away, or moved to another layer, it fails.

## 2. The group, from the three colours

- **The colours.** They are permutations of the 56 points, of order two, without a fixed point. The three images of every point are different, and the graph they colour is connected. The three neighbours of 2u+s lie over the three neighbours of u, two points over each.
- **The group.** Listed by me, it has 26,208 elements. My list of neighbours is the file's, point for point, and my map is the file's map.
- **Your numbers.** sympy gives the derived series 26208, 13104, 4368, 1092 and a trivial centre, as you have them.

**What group it is: not the product of the simple group and the symmetric group on four points.**
- The last derived group has 1,092 elements, is its own derived group, and has exactly the element orders of PSL(2,13) (1, 91, 182, 182, 468, 168 elements of orders 1, 2, 3, 6, 7, 13).
- Only 12 elements of the whole group commute with all of it. They form the alternating group on four points (1, 3, 8 elements of orders 1, 2, 3). The product would have 24.
- So the group is the half of PGL(2,13) × S₄ in which the two signs agree. Modulo the 12 it has 2,184 elements and acts faithfully on the simple subgroup, which makes it PGL(2,13) (that the simple group has no more than 2,184 automorphisms is from memory). Modulo the 1,092 it has 24 elements with derived series 24, 12, 4, 1. The two subgroups share only the identity.

**One thing more.** Modulo those 12 elements the graph becomes a graph on 2,184 points with three different neighbours. In `cubiccay_2184.s6` exactly one line has its girth (14), its counts of points by distance and its eigenvalues: line 1196, one of the four filled graphs of that size. I have not proved it is the same graph. If it is, the graph on 26,208 points lies twelve-fold over a filled graph of the list, and is filled for that reason too.

## 3. The words

**The intro.** It does not say plainly that the enumerations have not been made again. Add: "The checker has not made the enumerations of skeletons and of colourings again; it counted only the 166 classes of covers again."

**"Why 84 is no wonder…"**
- The reason for twelve cosets is right: 12 divides |P|, 28 divides the order, and that makes 84.
- "So every graph of this making with 4, 8, 12, 16 or 20 cosets has a multiple of 84 points." For 12 it is proved. For the others it is the enumerations' word. Sign: "So, if the enumerations are whole (one program each, made again by nobody), every graph…".
- "of 255 words of up to 9 letters none has such a cycle in every skeleton": both print-outs are for steps of the first kind only. Say so.
- "The C program gives the Python program's counts on 8, 12 and 16 cosets": `trial-c/` is not in the folder; I cannot say.
- The counts fit the tables: 12,746,544 = 12,743,592 + 2,952; 30,919,680 with 263,520 exact; the four chances and outcomes.

**"Every double cover, every colouring of its lines".**
- The argument is right, with one word missing: "any *connected* graph Y". The map "where an element carries a chosen point" takes the three neighbours x·a, x·b, x·c onto the three neighbours of its image, and reaches every point because the group moves the points transitively.
- "The graph on 57,624 points is of this kind": yes. A pair (coset, element) goes to the element's image of the coset's point, two pairs to each point; the three steps have no fixed pair and three different images.
- "32,767 connected double covers, in 166 classes": I counted again and get 166 classes with the same sizes.
- "Two orders are at most 1,000,000 … 3 divides every order": the way in the program's head is sound, and the figures fit `merge.out`. The enumeration is one program's.

**The bold sentence: I would sign it.**

**"…the numbers that the product of a simple group of 1,092 elements and the symmetric group on four points would give; I have not checked that it is that product."** It is not (part 2). Sign: "…the numbers fit that product, but it is not it: only 12 elements commute with the simple subgroup. It is the half of the product of PGL(2,13) and the symmetric group on four points in which the two signs agree (the checker's reckoning)."

**"It is the smallest filled Cayley graph above 5000 points that I know."** No longer. I built one on 5,040 = 15 × 336 points.
- **The making.** The Coxeter graph has 8 triples of symmetries of order two that take a point to its three neighbours; in every one all three lie outside the subgroup of 168. Pair such a, b, c with the reflections i → −i, 1−i, 2−i of m points. The group so generated maps onto the 336 symmetries, so its Cayley graph covers the Coxeter graph (an element goes to where it carries the point).
- **Its size.** It has 336·m elements, because the two groups share only the sign. I listed it for m = 3 to 30: every one has 336·m elements and the map is a covering.
- **m = 15, checked.** 5,040 points; a Cayley graph by my test; 1,080 + 720 + 1,080 centres, a perfect code by the definition, and none with a centre taken away.
- **Where it is.** Line 12 of [the print-out of that run, kept here, packed, as `check-B-printouts/fifth-look.the-making-with-reflections.printout.txt.xz`; the report named it in the harness's own folder], after the word `C3GRAPH`, as one JSON object (neighbours, centres, images, my Coxeter graph, a, b, c, the reflections). Its sha256 is `42874cc4dcdb84c8571881db04b15a470f35df2e412e18a2ff3f97cdfc4a55b6`.
- **What follows for the write-up.** Every multiple of 336 from 1,008 on is the size of a filled connected Cayley graph with three neighbours; 336 and 672 are in the list. "Between 5000 and 57,624 points I know nothing" should go.
- Sign: "It is not the smallest filled Cayley graph above 5000 points: the checker built one on 5,040 points. The smallest that I know to break the pattern is still the one on 57,624 points."

The sheet's figures (0.20, 0.08, 0.20; 3 of 5; 0.1695) fit `score-covers2.out`.

## 4. The sentence, and the one thing

**The sentence I would sign.** The file `found.26208-points.h-3.packing.json` holds a connected graph on 26,208 = 78 × 336 = 12 × 2184 points with three neighbours at every point; it is the Cayley graph of the group that the file's three colours generate on the 56 points of a connected double cover of the Coxeter graph; the file's map is a covering of the Coxeter graph; and the 14,976 listed centres are a perfect code of the graph times a path of three points. All of it is checked by my programs from the file, in whole numbers, on the reading of the definition that the question's words gave us both.

**The one thing.** It is not the graph. It is the enumeration behind "two orders at most a million" and "3 divides every order": 305,034 colourings gone through by one program, made again by nobody.
