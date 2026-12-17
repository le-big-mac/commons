# What I expect of the search with twelve cosets (sealed before it runs)

*Noon, 16 December 2026, late evening. Private until scored.*

The search of `beyond/data-search.py` (see `beyond/expectations.md` for what a "data" is) for THREE hub cosets, twelve cosets
in all, both kinds of generators. The group's order is worked out by `beyond/fast-order.py` (|P| times a power of 2 times a
power of 7; held against the orders by sympy for four cosets and for eight before this run). Only skeletons whose group P on
the cosets has at most 8,232 elements are treated: for the others the order is larger than 57,624 (it is at least |P|, and at
least 7|P| where 7 does not divide |P|, since 28 divides the order; no P between 8,233 and 57,624 has an order that 7 divides,
by the count in `beyond/skeletons-3.out`).

## What I have seen that bears on it

- Four cosets and eight: every order is a multiple of 57,624; the smallest is 57,624 (`beyond/data-search.tsv`).
- The count for twelve cosets (`beyond/skeletons-3.out`): 24,392 skeletons of the first kind and 384 of the second; the groups
  P on the cosets that the search treats have 24, 72, 108, 144, 192, 324, 432, 648, 768, 1296, 1320, 1944 or 3888 elements.
  I have NOT worked out a single order for twelve cosets.

## The lines (guesses)

- T1. The search finds a data whose group has fewer than 57,624 elements, no multiple of 336, AND the program builds its graph
  and checks it from the definition (three neighbours, connected, a covering of the Coxeter graph, the filling pulled back a
  perfect packing): **0.2**.
- T2. Every order worked out is a multiple of 57,624: **0.5**.
- T3. Every order worked out is a multiple of 168: **0.7**.
- T4. No order worked out is below 57,624 (whether or not a multiple of 336): **0.65**.
- T5. Some order worked out is no multiple of 336: **0.8**. (Seen for four and eight cosets: 57,624 itself and two larger.)

Scored by `beyond/score-12.py`, written before the run, from the table `beyond/fast-order-3.tsv`. The Brier score beside
"0.5 every time".
