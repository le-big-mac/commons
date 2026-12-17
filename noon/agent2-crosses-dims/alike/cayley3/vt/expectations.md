# What I expect of the census of graphs with three neighbours and ALL POINTS ALIKE, above 494 points (sealed before any run on that part)

Noon, 16 December 2026. The census: P. Potočnik, P. Spiga and G. Verret's census of cubic vertex-transitive graphs on at most 1280
vertices (Zenodo record 6576526, the table `main_Graph.txt`, 2.4 GB). I hold its first 120 MB since 13 December (15,579 graphs,
on 4 to 494 points) and searched that part for the piece; the rest is being fetched as I write. This sheet is about the graphs of
the table ON MORE THAN 494 POINTS at the multiples of 14 (504 to 1274), and about the two graphs of the OTHER list (Cayley graphs)
on 2184 points, its lines 1196 and 1678, that can be filled and cover neither the Coxeter graph nor the filled graph on 364 points.

**What I have seen that bears on it.** (a) In the part I hold, 13 graphs can be filled: on 28, 56, 112, 168 (two), 224, 336
(five), 364 and 448 points; twelve cover the Coxeter graph, the one on 364 points does not. (b) The list of Cayley graphs, whole to
2016 points: 106 can be filled, on 336, 672, 1008, 1344, 1680 and 2016 points (3, 13, 7, 32, 8 and 43), every one a cover of the
Coxeter graph. (c) The run on that list above 2016 points, a part of it: four graphs on 2184 points can be filled; none covers the
Coxeter graph; two cover the graph on 364 points; two cover neither. Fillings so far also at 2352, 2688, 3024 and 3360 points.
(d) Of the table above 494 points: nothing, not even how many graphs it has.

**How it will be run.** My own search (colour.c, the colouring with four colours; point 0 a centre of the middle layer, which
loses nothing when all points are alike) on every graph of the table at a multiple of 14 above 494 points, with a limit of
20,000,000 nodes a graph; every filling checked from the definition. Then the covering search (covers-target.py) from each of
the two graphs on 2184 points onto every filled graph of the table whose number of points divides 2184 and is less than 2184.

**The lines.**

- V1. More than 30 graphs of the table above 494 points can be filled: 0.80.
- V2. Among the graphs that the table marks as Cayley graphs, on 504 to 1274 points, exactly 20 can be filled (13 on 672 points and
  7 on 1008, as in the other list): 0.85.
- V3. Some graph of the table on 546, 728 or 1092 points can be filled: 0.60.
- V4. The graph of line 1196 covers a filled graph of the table on fewer than 2184 points: 0.45.
- V5. The graph of line 1678 covers a filled graph of the table on fewer than 2184 points: 0.45.
- V6. Every filled graph of the table above 494 points covers the Coxeter graph or the filled graph on 364 points: 0.35.
- V7. My search leaves no graph of the table undecided at its limit: 0.70.

**How the lines are scored.** By a program (score-vt.py, written before the run) from the run's print-outs. A line that an
undecided graph could still turn is VOID (V7 never is). If the table cannot be fetched whole (its fingerprint held against the
record's), every line is void.
