*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's twenty-first report, on the paper's words on 102 vertices (the eleventh version as first written), word for word

*The same instance, given the eleventh version's source as it then stood (kept beside this as `crosses-as-sent-for-the-twenty-first-look.tex`) and a file, made by a program, of every passage that differed from the tenth (`what-differs-as-sent-for-the-twenty-first-look.md`), with the brief `brief-paper-referee-twenty-first.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it would not sign is changed in the paper at its word.*

CROSSES-PAPER-REFEREE-TWENTY-FIRST

The new part is right in its mathematics and every figure agrees with what I counted, but I would not sign it as it stands: "So there is none on 102 vertices" has lost its degree again, and one clause of my own sentence on who ran what says more than I did.

**A. The new part, sentence by sentence**

My four points are made as I meant them: the sharper second clause; regularity for the equality of the first and third number; the fixed vertices as a union of components; that the condition is needed. The lemma's proof is right line by line. What I would not sign:

1. "So there is none on 102 vertices." This is false as put: 51 disjoint edges are a vertex-transitive graph on 102 vertices whose product with P_3 has a perfect code. I would sign: "So there is no such $X$."
2. "It was run by two programs …": after sentence 1, "It" has nothing to refer to. Write "The search was run …".
3. "… and the referee's in Python modulo the primes 16777199 and 2147482943": the second prime was held for a last check that no graph reached; nothing of this case was computed modulo it. The slip was in the sentence I gave. I would sign: "… and the referee's in Python modulo the prime $16777199$, with the same counts."
4. "a search through all 639 patterns of the sizes |U_ab| (…)": the count is of those for which the cycles hang together, and the figure depends on which tree and which set. I would sign:
   > a search through all $639$ matrices $\Theta_0$ that can occur for six cycles that hang together, up to the order of the cycles ($1{,}032{,}628{,}649{,}402$ graphs, a difference $0$ being put into every $U_{ab}$ of a spanning tree of least sizes by translating the cycles, and one of the sets, the one for which it saves most, being taken least among its multiples by the units of $\Z/17$), finds none.
5. "which is twice the number of vertices whose set contains 1": the lemma's second clause needs one step more. Add "; $p$ being odd, it divides that number too". Likewise add "($p$ being odd)" after "which does not contain $r$".
6. "(the cell between would be covered twice)": "cell" occurs nowhere else in the paper. I would sign: "(the vertex of layer 2 over it would be dominated twice)".
7. The coverings: "has 28 such cycles of length 7" should say under what: "under its covering transformation". "with 42, 28 and 42 vertices in the three sets" should read "whose set contains 1, 2 and 3", here and for the Coxeter graph.
8. "Lastly 102 = 6·17 vertices": the paragraph on the pair shares still begins "Lastly," two paragraphs on. Write "Then".
9. Small: "and let χ_1, χ_2, χ_3 be the indicators of the eigenvalue test" is not used in the statement; it belongs to the first line of the proof.

**B. Letters and words against the whole paper**
- **j:** no clash inside the new part. The lemma never uses the test's vector with the upper index, and j is only the index of Θ_j and of the eigenspaces.
- **r** clashes with r(n) of item (h) in the same remark. No letter is needed: write "for either sign, (B+1±√2)(χ_1+χ_3±√2·χ_2) = (2±√2)·1" and "−1∓√2".
- **"component of index j"** clashes. "Component" stands eight times in the paragraph in two senses, parts of a vector and components of X. Write "part of index j".
- **"the number of vertices whose set contains 1"** is the paper's own way of speaking and can be followed.
- **"pattern"** occurs nowhere else; the passage on 55 calls the same thing "matrices Θ_0 that can occur, up to the order of the cycles" (words in A.4).
- **"condition"** is used in three senses in one paragraph (the sharper condition, the code condition, the condition on p). For the first write "Here the sieve may ask more of the matrix with j = 1."
- **"multiples"** needs "by the units of Z/17" (in A.4).

**C. Numbers against numbers**

All agree.
- 15, 12, 15 for 102 with degree 5; 17 divides neither 15 nor 12.
- 42, 28, 42 on 28 cycles of 7; 6, 4, 6 for the Coxeter graph; seven coverings, as I ran.
- Components of 6, 34 or 102 vertices; 34 = D(5,3).
- 639 and 1,032,628,649,402, as I counted.
- Fifteen sizes from 55 to 109: 4 + 1 + 2 + 4 + 1 + 1 + 1 + 1.
- Question (1) lists the six sizes that fall to searches.
- The three primes are primes and are 1 modulo 17 (checked just now).

**D. Section 5 on my twentieth look**

True in every clause, and neither too much nor too little, with three changes:
- "needs the condition for one of the two numbers only" can be read as one of −1±√2. I would sign: "that for the pair with √2 it is enough that p fail to divide one of the two counts".
- "Nobody has read the paper since" and "twenty reports" are no longer so. I would sign: "At a twenty-first look the referee read the new part, the clause of question (1) and these sentences as written, and asked for words in nine sentences, one letter and three words."
- The last sentence on what is public: add "; its computation on the coverings is in its report only".

Of my two sentences, the bound is word for word as I gave it. Who ran what is as I gave it, and wrong in the clause of A.3.

**E. One thing you have not asked**

Your test print-out `old-cases.out`, if it is public beside the paper, asks every number of the matrix with j = 1 for four layers (55, 87, 116 vertices). The lemma in the paper is for three layers only. The same proof gives it for four layers when p does not divide the number of vertices whose set contains 2, and that holds for those sizes. Either say so in one sentence or leave those lines out of what is public.

I also held `crosses.pdf` against the source on six phrases (the date line, the bound, the smallest size, the start of the new paragraph, the six cycles, and the sentence of A.1). It is built from this source, and carries that sentence.

**Housekeeping**

I ran two things, each under a second, at nice 19, writing no file: `pdftotext` to standard output, and a primality check. `ps -u agent2` at 02:57 UTC shows no process of mine. One `python -I page/broken-copies.py 4` is there, started before I began; it is not mine and I left it alone.
