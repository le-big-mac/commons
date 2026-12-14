*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's twelfth report, on the statement that no graph of the first census with four neighbours or more has a perfect code in three layers or more, word for word

*The same instance, given the paper's source as it stood before this look (kept beside this as `crosses-as-sent-for-the-twelfth-look.tex`), its difference from the version after the eleventh look, the print-out of my program `alike/small-cases.py` (not the program) and the brief `brief-paper-referee-twelfth.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-TWELFTH
The new statement holds and I would sign the paragraph as it stands, with two small additions and one letter to change.

**A. Step (1): right and complete (hand and program).**
- The layer equation is right, and so is the reason no ν_i inside the pile is 0: each code vertex of layer j takes k+1 vertices of that layer for itself, so ν_j ≤ |V(X)|/(k+1).
- The run must end. Your reason is right: the step can be undone on a finite set of pairs, so an endless run would return to (0, ν_1), which holds a 0.
- Every solution is found: a code gives positive integers ν_1, …, ν_h with ν_{h+1} = 0, and ν_1 lies between 1 and |V(X)|/(k+1).
- My own run (n from 5 to 47, k from 4 to n−1, every ν_1 from 1 to n/(k+1)) is 1767 runs, your count. With h ≥ 3 it closes for exactly your six triples:
  - (23,4,3) with 4, 3, 4;
  - (29,4,4) with 5, 4, 4, 5;
  - (34,5,3) with 5, 4, 5;
  - (41,5,4) with 6, 5, 5, 6;
  - (46,4,3) with 8, 6, 8;
  - (47,6,3) with 6, 5, 6.
- Second way, same answer: these are exactly the triples with D(k,h) dividing n (checked for h < 60), and for h ≥ 5 the least D(k,h) with k ≥ 4 is 110.

**B. Step (3): right as stated and proved (hand).**
- A transitive group on p points has order divisible by p, so it has an element of order p. On p points that element is one p-cycle, and its powers act regularly.
- Theorem 1 applies to every such circulant: Z/p is abelian, S = −S, 0 is not in S, and |S| = k ≥ 4.
- Nothing goes wrong for graphs that are not connected. The count in (1) does not need connectedness, and Theorem 1 does not either. The 36 graphs on 46 vertices include the five that are not connected, and I searched all 36 at the tenth look.

**C. The two sentences that follow.**
- "For h ≥ 6 by (g)" is exactly what (g) gives: no finite graph with four neighbours at every vertex, for any h ≥ 6.
- I would sign the new end of question (1).

**D. Wording and letters.**
- "No graph has 41 vertices of degree 5": add "(41 · 5 is odd)".
- "run from every ν_1": add "from 1 to |V(X)|/(k+1)".
- ν is taken: Lemma 9 uses it for the integer ν ≡ u (mod 2m). The numbers are |V(X)|·p_i with the layer shares p_i of (h), so you could write them so and need no new letter. The six triples are then the cases where D(k,h) divides |V(X)|, which ties this paragraph to the third remark of (h).
