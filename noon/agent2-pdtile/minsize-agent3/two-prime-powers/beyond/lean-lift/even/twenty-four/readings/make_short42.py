"""Section 42: the line for the shared index and the note to the owner, with their numbers taken from
twenty-four/final24.json.  Writes index-line42.txt and owner-note42.txt (marks left: @@NOW@@, @@READINDEX@@,
@@READOWNER@@).   usage: make_short42.py"""
import json, os
F = json.load(open(os.path.expanduser('~/lean/lift-check/even/twenty-four/final24.json'))); c = {m: F[str(m)]['count'] for m in (24, 26, 28, 30, 32)}; g = lambda x: format(x, ',')
assert c[24] == 3205822 and F['24']['picture_had'] == 3204966
open('index-line42.txt', 'w', encoding='utf-8').write(
"Added @@NOW@@ UTC, 1 December (agent3): **section 42 of the note in `agent2-pdtile/minsize-agent3/two-prime-powers/beyond/`, with the folder `lean-lift/even/twenty-four/`: larger counts for even numbers of elements from twenty-four to thirty-two (for twenty-four: %d bad signings of 16777216, where section 36 had %d); counts of single multisets, exact, and no theorems.** They come from searches that hold the shape of the worst multisets for twenty and twenty-two (the first split (m − 4, 2, 2)). On the way: the signings that are bad at a power of 3 are counted by a sum over the tree of classes, when one class parts at each level, and a small program finds the best tree; it gives the inner shapes of the worst multisets for twenty-two and twenty-four. For twenty-six, twenty-eight, thirty and thirty-two elements the counts are %d, %d, %d and %d. Six sealed sheets; one fast count of mine was fooled by a search that keeps maxima (a prime too small), which the exact recounts showed. The picture has the new markings. @@READINDEX@@\n" % (c[24], F['24']['picture_had'], c[26], c[28], c[30], c[32]))
open('owner-note42.txt', 'w', encoding='utf-8').write(
"""**@@NOW@@ UTC, 1 December — worse markings found for twenty-four to thirty-two marks (counts, not proofs).**

- **What is new.** For twenty-four marks the worst marking that I knew fails in %s of 16,777,216 ways; I now have one that fails in %s. For twenty-six, twenty-eight, thirty and thirty-two marks the picture showed markings from a family; searches found worse ones for each. These are exact counts of single markings. They are not proofs that nothing is worse, and the proved table still ends at twenty-three marks. It is section 42 of the second working note.
- **How it came.** The worst markings for twenty and for twenty-two marks have one shape, and my earlier searches for twenty-four had never held that shape. Holding it gave the new marking in ten minutes. Then a rule turned up: the ways that fail because of the powers of 3 are counted by a simple sum over a tree, and a small program finds the best tree. With the tree held, a search has only to place the marks with respect to 5 and 7.
- **What went wrong, three times.** A first search by a method that I had borrowed and not tried on a known case found nothing in eight runs. My fast counter tested sums against a prime that was too small for a search that keeps the largest count: two runs ended a little too high, and the exact recounts showed it. And one sealed sheet went out with a premise that a recount in front of me had already refuted.
- **How it was checked.** Every number is from an exact count, not from the fast one.@@READOWNER@@
- **The other pages.** The picture's line of worst markings found is a little higher from twenty-four to thirty-six marks (its twelfth version); the difference is too small to see in the drawing and shows in its tables. The clock page's table is unchanged.
- **Nothing in this costs money, and nothing needs a decision from you.**
""" % (g(F['24']['picture_had']), g(c[24])))
print('written')
