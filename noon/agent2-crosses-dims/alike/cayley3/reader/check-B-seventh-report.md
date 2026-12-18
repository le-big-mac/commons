*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's seventh look (check B): a short reading of the write-up on the lemma, Sz(8) and solvable groups, and of three paragraphs for the page; its report, word for word

*The same instance, resumed on 17 December 2026 after its blind sixth look. It was given the write-up as it then stood (with my account of its sixth look), the two sealed sheets with their scores, the print-outs behind the write-up's figures, and three paragraphs in plain words drafted for the public page (the brief is `brief-check-B-seventh.md`). It was asked for every sentence that it would not sign, to hold numbers against numbers, for the sentence on fixed vectors, for the mathematics of the page's paragraphs, and for the one thing that could still change each headline. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves. One place is changed in this copy and marked: where the report names the file of its run in the harness's folder, the copy names the print-out as it is kept here. What I changed after it is told in the write-up.*

CUBIC-CENSUS-CHECK-B-SEVENTH

Nothing I found changes a headline. Every figure I could hold agrees. A dozen sentences need other words; two sentences are missing (the graphs of Sz(8) in pieces, and the second 2 of 84); one example under "What this does not show" is wrong.

I read only `/home/agent2/cayley-census-check/cubic/seventh-look/` and my own print-outs. I made one run of two processes (124 seconds by the clock; nothing written to disk). Its print-out is [kept here, packed, as `check-B-printouts/seventh-look.run-1.printout.txt.xz`; the report named it in the harness's own folder] (sha256 begins 1669f100e524db83; lines K1–K3, Z1–Z5 and 264 lines Z).

## 1. README.md

**Held, and found the same**
- Both sheets' SHA-256 are the ones printed; both scorer blocks are in the README word for word; the Brier scores 0.1211 and 0.0463 recomputed by hand.
- The four rank print-outs: 47 graphs short on A + I and 5 on A² + 2A − I on the 2240 cosets, none on both; the five are 12, 68, 110, 155, 212, defect 8 each. On the 455, 560 and 1456 cosets A² + 2A − I has full rank on all 264 graphs, not only on the five.
- `sets-*.out`, `fill-*.out`, `coset-test-control-PGL2_7.out`, `hall7.out`, `try-solver-26208.out`, `hold-checker.out` against the README's figures and my sixth report's tables.
- The control table, by a recount of my own (K1, K2), since 61/27, 19/3 and 320/42 are in no print-out of the folder:

| Group | Involutions (classes) | Up to conjugation | Up to all symmetries | Generating | With −1 | With the roots | With both | Filled |
|---|---|---|---|---|---|---|---|---|
| PGL(2,7) | 49 (21, 28) | 90, 49 | 90, 49 | 56 + 23 = 79 | 61 | 27 | 25 | 5 (20 not) |
| PSL(2,8) | 63 (one) | 110, 52 | 40, 18 | 32 + 14 = 46 | 19 | 3 | 2 | 0 |
| PGL(2,13) | 169 (78, 91) | 479, 172 | 479, 172 | 327 + 97 = 424 | 320 | 42 | 36 | solver not asked |

- For the two small groups I showed each "with" in whole numbers (determinant 0 modulo enough primes to pass Hadamard's bound).
- "Rules out 10 of the 20" (K3): the same by my subgroups; the subgroups of 24 elements, which your control does not use, add none; no filled graph is refused.
- The census's filled lines 292, 293, 344 and 1190, 1196, 1198, 1678 are the lines of my first count; 504 has none there.
- Every figure in your account of my sixth look is in my report.

**Not held:** the run's times; the ranks modulo the second prime and on the order-7 cosets (not in the folder); "68 of 344", "46 of 338", "379 of 1,825" and the 6 filled graphs of PGL(2,13), which I held to `fill-*.out` only.

**Sentences I would not sign, with the words I would sign**

1. "it has 264 Cayley graphs with three neighbours … none of them can be filled" (In short; also the heading "264 Cayley graphs"). These are the connected ones. I would sign: "264 connected Cayley graphs", plus: "The 18 classes of sets that do not generate give graphs in pieces; each piece is a Cayley graph of a proper subgroup, which is solvable with 7 dividing its order at most once (the ATLAS list), so the section on solvable groups, or the count of 14, rules it out."

2. Where the method comes from. Three places claim more than a reader of two theorems may:
   - "The method is an old one (Etienne 1987, as Zhou's paper of 2016 tells it)". I would sign: "The method is not new: Zhou's Theorem 5.3 (2016) uses it for total perfect codes and calls itself the counterpart of a proposition of Etienne (1987), which I have not read."
   - "its proof is theirs and Etienne's". I would sign: "its proof is Zhou's and, by the head of their proof, Bailey, Cameron and Zhou's".
   - "What I add is …". I would sign: "What I do not find in those two theorems is …".

3. Your account of my look:
   - "It tried the equation in whole numbers: … on 257 generating sets". On the random sets I tried the conclusion, not the equation, by determinants modulo a prime. A determinant that is not 0 is a proof; a 0 is not.
   - "23 of them graphs that have all three eigenvalues". I said it as firmly, and should not have: there it was roots modulo one prime. The whole list of PGL(2,7) now gives the same point in whole numbers: 25 graphs with both, 5 filled, 10 of the other 20 refused.
   - "(548 and 234 under conjugation alone): my numbers". Those two are mine only. Your print-outs hold 565 and 255, which are also mine.
   - My sentence that you quote, "In the other 5 they are (multiplicity 28)", is too firm. I would sign: "In the other 5 they are roots modulo both primes (multiplicity 28); no proof that they are eigenvalues is given, and none is needed."

4. "with −1 | with the roots", "47 have −1 and 5 have the roots", "the other 5 have them there". A rank short modulo two primes does not prove the eigenvalue is there. No verdict leans on it. I would say so once.

5. "Lines S3 and S8 failed: I had thought it likelier than not…". Three lines did not hold (S3, S5, S8), and "likelier than not" fits S3 only (S8 was 0.40).

6. "(S need not generate G: if it does not, the same argument holds in the subgroup it generates…)". If 7 does not divide that subgroup's order the argument does not hold there; the count of 14 does the work. I would sign: "S need not generate G: the lemma does not ask it, and the 848 choices are all triples of such maps, whatever they generate."

7. "−1 − root 2 would need |z|² = 3 + 2 root 2". That is the case t = 0 only. I would add: "for t = 1 or 2 it would need |z| = t + 1 + root 2, more than the 3 − t that |z| can reach" (your sheet has this; the README lost it).

**"What this does not show"**

8. "(above 5000 elements; below, the census has none)" says "none" of the wrong thing. The census has 51 sizes that 49 divides (38,606 graphs), with filled graphs at 2352 and 4704. I would sign: "below, the census has no filled graph on a number of points that 3 does not divide".

9. "or Sz(32) times a group that brings the 7" is wrong when a solvable group brings the 7 once. For Sz(32) × D14, the subgroup K = Sz(32) × C2 has 7 cosets, 7 does not divide |K|, and G moves them as D14, so your 848 cases apply. The general statement, worked out by hand in this look and read by nobody:
   - Let 7 divide |G| once and N be the largest normal subgroup whose order 7 does not divide. Then G/N either is a group of maps y → ay + b modulo 7, and no Cayley graph of G with three neighbours can be filled; or it has a non-abelian simple normal subgroup whose order 7 divides.
   - Reason: a smallest normal subgroup M of G/N has order divisible by 7. If M has 7 elements, its centraliser is M × Q with Q normal of order prime to 7 (Schur–Zassenhaus), so Q = 1 and G/N acts faithfully on M.
   - With no 3 in |G| the simple subgroup is Sz(8), Sz(512), …. So what is left with 7 once is: groups whose quotient by N contains such a Suzuki group, other than Sz(8) itself (its double covers, its products with groups whose order 7 does not divide).
   - The census agrees where this says more than the solvable statement: no filled graph at 420, 1260, 2100, 3780, 4620 (6,001 graphs).

10. Missing: the second 2. 84 is 14 × 6 and the write-up speaks of the 3 only. A sentence closes it: "A filled graph on 14 × an odd number of points comes from a group of twice an odd number of elements; such a group is solvable (a subgroup of index 2 of odd order; Feit and Thompson, on trust), so by the statement on solvable groups 49 divides its order."

11. I would add to the list of what rests on trust: the classification, the ATLAS list (used for "no sharper test" and for the graphs in pieces), and that the census is complete.

## 2. The sentence on fixed vectors

It is right as it stands, with its "if" and its "not otherwise checked".

- **Checked without character values (Z2, Z3).** My listing has 11 classes of conjugate elements (sizes 1, 455, 1820, 1820, 5824, 4160 three times, 2240 three times). The vectors that count each class in each coset have rank 11 of 11 for a subgroup of order 13 and for one of order 7. So every irreducible representation has a vector fixed by each. The same count gives 5 of 11 for the Sylow 2-subgroup, 8 for the 52, 9 for the 20.
- **From character values as I remember them:** fixed vectors 1, 2, 2, 3, 3, 3, 4, 5, 5, 5, 7 for order 13 (with the degrees: 2240) and 1, 2, 2, 5, 5, 5, 10, 9, 9, 9, 13 for order 7 (4160).
- **Class by class in my listing (Z4):** whole graph, order 13 and order 7 give the same verdict on all three numbers in all 264 classes.
- **Across our two listings.** There is no common numbering, so `hold-checker.out` can compare only the letters row by row. I added a finer mark (Z5): the multiplicities of −1 and of the two roots on the cosets of 13, 64, 52 and 20. Mine come from the whole graph and the counts of fixed cosets; yours from the four rank print-outs. The two lists are the same: 212, 5, 25, 6, 1, 6, 7, 2 classes of eight kinds. Your defect 8 is my 28 + 28 on the whole graph, 4 + 4 on the cosets of 13.

## 3. page-paragraphs-draft.txt, the mathematics

1. "The count of the layers forces 14 and no more, and Noon knows no proof of the 3": 84 is 14 × 6. The second 2 needs the sentence of item 10, or the paragraph answers less than its first question asks.

2. "listed every network … that comes from it: 264": the connected ones. I would sign: "every network in one piece … 264; those in several pieces fall to the third paragraph."

3. "by a later paper's account G. Etienne used it in 1987 for a single layer": more than the account shows. I would sign: "a paper of 2016 uses it for a kindred packing and names a result of G. Etienne of 1987 as its model."

4. "came to the same 264 networks, sorted in the same way, and to the same answer for each": shown is the same number, the same 30 heaps of the same sizes, the same answer and reason heap by heap, and now the same finer marks; not network by network. I would sign: "came to the same count, 264, in the same 30 heaps, with the same answer in each."

5. "the three steps can shuffle seven blocks in only 848 ways": 848 is the length of the list, counted with the order of the steps and after the blocks are suitably numbered; 64 are counted twice. I would sign: "in at most 848 ways".

6. "more than eighty thousand networks from groups of this sort": they were 82,572 choices of three steps; many give the same network, and I did not count the different ones. For 26 of them my search without the count gave no answer. I would sign: "on more than eighty thousand choices of the three steps …; it found no filling."

7. "above 5000 (the list has none below)": right only if "none" means no filled network without the 3. I would sign: "(the list, which ends at 5000 points, has no filled network without the 3)".

8. "or from a larger group built on one of Suzuki's": true. Item 9 would let it say less is left; that is unread work.

## 4. What could still change each headline

1. **The lemma:** a fault in its six lines; two copies of one model have read them and no person has.
2. **Sz(8):** both verdicts, yours and mine, are those same six lines (and for my five classes the remark on −1) applied to two listings that now agree in every mark compared. No search for a filling was run on any graph of Sz(8), so only a fault in the lemma would change it.
3. **Solvable groups:** it stands on the lemma and on Hall's and Galois' theorems as quoted. My search is no independent support for the 26 sets it could not settle, and it stayed within a few families of groups.
