*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's fourth report, on the fifth version of the paper, word for word

*The same instance that refereed the first three versions, given the fifth version as typeset, its source and its text (the source as sent is kept beside this as `crosses-as-sent-for-the-fourth-look.tex`), the fourth version, a line diff of the two, and the brief `brief-paper-referee-fourth.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-FOURTH
Verdict: the new statement and its proof are right for every h from 4 to infinity. My program agrees to h = 22. The sentence on trees of degree 4 and 5 can be replaced by a three-line proof for every degree k ≥ 4 and every h.

Read: `/home/agent2/crosses-dims-check/P4/diff-fourth-to-fifth.txt` in full and pages 6-7 of `crosses.pdf`. Programs: two runs, pure Python under your bounds, about ten seconds of computing in all. No web, no files written.

## 1. Remark 12(f), the new paragraph: HOLDS (hand)

- **The nine sets.** Right: subsets of {1,…,5} with members at least three apart.
- **(∗).** Right. With P(w) = ∅ the column has no code vertex in layers 1 to 5, so layers 1 to 4 are each dominated from exactly one neighbour. Three sets must hold four layers, each once, and only {1,4} holds two of them. So the cut-down sets are {1,4}, {2}, {3}.
- **Steps (1) to (8).** In each, the layers covered are right, the neighbour's set is forced as said, and the earlier step leaned on is the one needed:

| Step | Set | Leans on | Check |
|---|---|---|---|
| (1) | {4} | (∗) | third neighbour is empty; v's cut-down set {4} is not one of {1,4}, {2}, {3} |
| (2) | {1} | (1) | the neighbour holding 4 cannot hold 1, so it is {4}, not {1,4} |
| (3) | {2} | (1) | same |
| (4) | {5} | (2) | the neighbour holding 1 holds neither 4 nor 5, so it is {1} |
| (5) | {1,5} | (∗) | the neighbour for layer 3 is {3}; the other two are empty; v's cut-down set is {1} |
| (6) | {3} | (2), (5) | the neighbour holding 1 is {1} or {1,5} |
| (7) | ∅ | (∗), (6) | some neighbour is {3} |
| (8) | {1,4}, {2,5} | (7) | all five layers covered, so every neighbour is empty |

  There is no circle: the order is (∗), 1, 2, 3, 4, 5, 6, 7, 8.
- **Layers 5 and 6.** Nothing unavailable is used. Layer 5 enters only as "a neighbour cannot hold 5 where (v,5) is already dominated by (v,4) or (v,5)". No step asks that layer 5 be dominated from a neighbour, so a code vertex in layer 6 never matters. The proof is the same for h = 5 and for h = ∞.
- **"Exactly three".** It is used in (∗) (three sets for four layers), in (1) (a third neighbour exists), in (5) (two further neighbours exist) and in (8) (a neighbour exists). "At most three" fails: K_2□P_5 has a perfect code. In the proof, a vertex of degree 2 escapes step (1).

## 2. The same by a program: HOLDS, and more is true for k ≥ 4

Method: a column's type is its set of code layers. A code on the tree exists if and only if there is a non-empty family of pairs of types, closed in this sense: each type's complement of covered layers splits into k types of the family, one of them the given neighbour. I compute the greatest such family. For each "yes" I grew a ball of the tree and checked every layer of every inner vertex directly.

- **Test of the program.** Degree 1 (K_2): yes exactly for odd h up to 12. Degree 2: yes for h = 1, 2 and no for h = 3 to 14. Both are as they must be.
- **Degree 3.** Yes for h = 1, 2, 3; no for every h from 4 to 22 (5896 types at h = 22).
- **Lowest layers, degree 3.** With layers 1 to L dominated exactly once and layer L+1 at most once: possible for L = 1, 2, 3; impossible for L = 4, 5, 6. So four layers are needed, as in your proof, and three would not do.
- **Lowest layers, degree 2.** Possible for L = 1, 2; impossible for L = 3, 4, 5. Your sentence is right.
- **Degrees 4 and 5.** Yes for every h up to 17 and up to 13 respectively, and every pair of compatible types survives the first round. The lowest-layer systems for degree 4 are possible for L = 1 to 12.

That every pair survives is no accident, and it gives a proof by hand for every k ≥ 4 and every h from 1 to infinity:
- Give the root any set of layers with members three apart.
- At a vertex with set Q whose parent has set P_0, the layers not covered by Q and not in P_0 go to three children, split by their residue modulo 3. Further children get the empty set.
- Each such set has members three apart. It avoids the layers covered by Q, so Q avoids the layers it covers, and the rule carries on.
- A vertex other than the root has k − 1 children, so this needs k − 1 ≥ 3.

So "no such obstruction exists" for four neighbours is true for every number of layers, not only those tried.

## 3. Remark 12(e), the new sentence: HOLDS (hand and program)

- The seven pairs {∞, x} are a perfect code of the Coxeter graph: the pair {y, z} is a neighbour of {∞, x} exactly for x = (y+z)/2. The program confirms it.
- C□P_2 has none: 56 is not a multiple of 5.
- Exact cover agrees: C□P_h has a perfect code for h = 1 and 3 and none for h = 2, 4, 5, 6, 7, 8.

## 4. Abstract, Question (1), Section 5

- **Abstract.** The content is right, but "has a perfect code times P_h" is not English, and "three neighbours" must be "exactly three". I would sign: "and if every vertex of X has exactly three neighbours, then X□P_h has no perfect code for any h ≥ 4, finite or infinite."
- **Question (1).** Right as changed.
- **Section 5, in place of "They have been sent to the same referee":** "The same referee read the fifth version. It went through the proof of the statement on three neighbours step by step and found it right for every h from 5 to infinity. By a program of its own, on the tree of degree 3, it found a perfect code for h = 1, 2, 3 and none for h = 4 to 22, and found that the lowest four layers (for degree 2, the lowest three) already cannot be dominated. It checked the sentence on the Coxeter graph by hand and by exact cover up to h = 8. It replaced the program's finding for trees of degree 4 and 5 by a proof for every degree at least 4 and every number of layers."

## 5. Sentences of the diff I would not sign

1. "A program that hands out types … finds a perfect code … for every h ≤ 17, and … for every h ≤ 13." → "The tree of degree k ≥ 4 has a perfect code times P_h for every h ≤ ∞:" followed by the proof of item 2.
2. "for four neighbours no such obstruction exists, as the trees show (trees/prefix.py)" → "for four or more neighbours there is none, by the codes on the trees."
3. "… are {1,4}, {2}, {3}. (∗) Now no set is possible." The label reads as if it marked the second sentence. → Put "(∗)" before "If P(w) = ∅", and start a new sentence "No set is possible:".
4. The abstract clause, as in item 4.
