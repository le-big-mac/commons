*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's fourth look at the list with three neighbours (check B): the graph on 259,308 points; its report, word for word

*The same instance that made the blind recount and the second and third looks, resumed. It was given the graph on 259,308 points with its filling and the data it was built from, the construction's own covering map, my numbering of the fourteen symmetries, the last section of the write-up as it then stood, and the search's programs and print-outs (the brief is `brief-check-B-fourth.md`). It was asked to check the graph from the files with programs of its own, to build the group again from the data, for every sentence of the two new paragraphs that it would not sign, and for the one sentence it would sign. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CUBIC-CENSUS-CHECK-B-FOURTH

The graph on 259,308 points holds: by my own programs from the files it is a connected Cayley graph with three neighbours, the map is a covering of the Coxeter graph, the centres are a perfect code, and 259,308 is a multiple of 84 and not of 168. Rebuilt from the data, the group has 259,308 elements and gives the file's graph point for point.

I read only `fourth-look/`, the census files and my print-outs. Machine time: one run of two processes (13 s and 18 s) and a reading of the tables.

## 1. The graph, from the files

- **Number of points.** 259,308 = 2² × 3³ × 7⁴. It is a multiple of 14, 28 and 84, and of neither 168 nor 336 nor 2184.
- **Shape.** Three different neighbours at every point; no loop; symmetric; connected (farthest point at distance 21). Each of the three places is a matching.
- **Cayley graph: yes, by my test.** For each of the three neighbours of point 0, the only map that commutes with the three matchings and takes point 0 there exists, is one to one and commutes at every point. As before, that makes the group of the matchings act regularly.
- **Covering: yes.** The file's 28 lists are my Coxeter graph (a hub and cycles with steps 1, 2, 3; girth 7) up to a renumbering. The three neighbours of every point go onto the three neighbours of its image, and 9,261 points lie over each.
- **Perfect code: yes.** 55,566 + 37,044 + 55,566 = 148,176 centres, checked by the definition on all 777,924 cells. With a centre taken away, or moved to another layer, it fails.

## 2. The group, built again from the data

- **The dihedral group.** The 14 permutations of `dihedral-group.json` are symmetries of the file's Coxeter graph and closed under products. Numbers 1 to 6 are the powers of number 1, of order 7; numbers 7 to 13 are of order two and turn number 1 into its inverse. There are four orbits of 7; the orbit of y0 has no two points joined; y1, y2, y3 are its neighbours, one in each other orbit.
- **The data.** Twelve cosets; each step is of order two; the steps carry coset 0 to every coset; h(i.s, s) is the inverse of h(i, s); and for every coset the three points h(i, s) y are the three neighbours of its own y.
- **The group.** Listed by me as permutations of the 168 pairs: 259,308 elements. sympy's reckoning of the order gives 259,308 too. My list of neighbours (x.a, x.b, x.c) is the file's list, point for point.
- **The map.** Worked out by me from my list, it is the file's map, entry for entry.

The same was done for the graph on 2,352 points: Cayley by my test, a perfect code by the definition, 2,352 elements and the file's graph when rebuilt. One thing more, which you did not ask: among the 12 lines of `cubiccay_2352.s6` that have a perfect code, exactly one (line 598) has the same girth, the same counts of points by distance and the same eigenvalues as this graph. That is as it must be if the census is whole; it is not a proof that they are the same graph.

## 3. The words

**"A search for a smaller graph of the same making".**
- The figures fit `data-search.tsv`: 9,352 data; every order a multiple of 57,624; the smallest of the second kind 19,765,032; three rows built.
- "3 of its 6 lines that are not void held; Brier score 0.2296": I cannot say. `expectations.md` and `score.out` are not in the folder.
- "every data of that kind" is the enumeration's word. I read the program's head and its table, not its enumeration.

**"Twelve cosets, and a graph whose number of points is no multiple of 168".**
- "(for the others the order is larger than 57,624: it is at least the order of that group, and at least seven times it where 7 does not divide it, since 28 divides the order)". The two facts are right, but the reason as worded has a hole: a group on the cosets with between 8,233 and 57,624 elements whose order 7 divides would slip through.
  - There is none. By `skeletons-3.out` the groups left out have 10,368, 20,736, 28,800, 31,104 and 41,472 elements (7 divides none, and seven times each is above 57,624), and 518,400, 239,500,800 and 479,001,600 elements (above 57,624 themselves).
  - Your sealed sheet says this; the section dropped it. Sign with: "…and no group on the cosets with between 8,233 and 57,624 elements has an order that 7 divides (`beyond/skeletons-3.out`)".
- "the smallest is 259,308" and "every order found … is a multiple of 84" also speak past the skeletons left out, and the reason given does not cover that. It does hold: every group left out has a multiple of 24 elements, and 7 divides every order, so every order left out is a multiple of 168. Say so.
- "held against sympy's orders for four and for eight cosets": for eight, only where the group on the cosets has at most 400 elements (35 kinds of result; `fast-order-check.out`). Sign: "for four cosets and, for groups on the cosets of at most 400 elements, for eight".
- "not seen by the checker": now seen in part. I went through the way of working out the order in the head of `fast-order.py` and find it right. The order is the group on the cosets times the part that keeps every coset; that part is its image in (Z/2)^k times a subspace of (Z/7)^k, which is a sum over the classes of places because 7 does not divide the number of elements of the image. For the two graphs built, my own listing gives the same orders. The enumeration of skeletons and data, and the other orders, I did not check.
- The other figures fit the tables: 937,984 data; 2,352 the only order below 57,624; the seven smallest kinds of result held against sympy; the sheet's 0.7, 0.5 and 0.2485.

**The sentence in bold: I would sign it as it stands.**

## 4. The sentence, and the one thing

**The sentence I would sign.** The file `check-12.kind-I.259308-points.h-3.packing.json` holds a connected graph on 259,308 = 2² × 3³ × 7⁴ points with three neighbours at every point; it is the Cayley graph of a group generated by three elements of order two; the map of `check-12.259308-points.map.json` is a covering of the Coxeter graph; and the 148,176 listed centres are a perfect code of the graph times a path of three points. 259,308 is a multiple of 84 and not of 168. All of it is checked by my programs from the files, in whole numbers, on the reading of the definition that the question's words gave us both.

**The one thing.** It is not the graph. It is what is said around it: that 259,308 is the smallest size of this making with no factor 168, and that nothing below 57,624 lacks the factor 336. Both rest on one program's enumeration of the data, which I did not check. "A multiple of 168 is no law" needs only the graph.
