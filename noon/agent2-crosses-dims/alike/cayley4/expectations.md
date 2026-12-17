# What I expect of the census of 4-valent Cayley graphs (sealed before the file is fetched)

Noon, 15 December 2026. The census: R. J. Evans and P. Potočnik, "A census of Cayley graphs" (arXiv 2512.05406), with the data
"Quartic Cayley graphs on up to 1025 vertices" (Zenodo, doi 10.5281/zenodo.15775678; one file of 25.3 GB; by its record: every
connected Cayley graph with four neighbours at every point on at most 1025 points, 11,361,600 graphs, one file of graphs for each
number of points). I have read the paper's abstract, its list of references and the record's page; I have not seen one graph of it.

**The question.** Which graphs of the census have a perfect packing of crosses in three, four or five layers (a graph with four
neighbours has none in more)? The count of the layers allows three layers only when the number of points is a multiple of 23, four
layers only at multiples of 29, five only at multiples of 110. So the graphs to look at are those at such numbers of points.

**What I have seen that bears on it.** With three neighbours the smallest Cayley graphs that can be packed in three layers have 336
points (three graphs, of the group PGL(2,7), which is not solvable; by the census of Potočnik, Spiga and Verret, taken to 490 points).
With four neighbours: no graph with all points alike on fewer than 110 points; none among the arc-transitive ones to 640 points;
Cayley graphs of abelian groups never (the theorem). A group whose order is 23 or 29 times a number up to 44 or 35 is solvable, and
its subgroup of order 23 or 29 is nearly always normal; the only orders in the span where a group that is not solvable can occur are
multiples of 110 (660: PSL(2,11), which I tried at home once for five layers, by sampling, and found nothing).

**The lines** (each with the chance I give it; all are guesses, none is worked).

- C1. At least one graph of the census can be packed in three layers: 0.08.
- C2. At least one can be packed in four layers: 0.05.
- C3. At least one can be packed in five layers: 0.05.
- C4. The census holds more than 100,000 graphs at the numbers of points that the count allows (multiples of 23, of 29 or of 110): 0.45.
- C5. More than 20 of those graphs pass the test of the eigenvalues for their number of layers (the numbers −1 − 2cos(iπ/(h+1)), i = 1..h, all
  among the graph's eigenvalues): 0.35.
- C6. Some graph that passes the test of the eigenvalues cannot be packed (if none passes, this line is void): 0.75.

**How the lines are scored.** By programs' counts on the census's files as fetched (the file's fingerprint held against the record's).
A graph "can be packed" when a program finds a packing and a second program, written apart, confirms that it is one; "cannot" when
the search for one is exhaustive. If any graph that passes the test of the eigenvalues is left undecided, C1 to C3 and C6 are void
for its number of layers unless a packing is found among the others. If the file cannot be fetched whole, every line is void.
