*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's seventh report, a short look at the paper's item (h) as written, word for word

*The same instance, given the paper's source as it stood before this look (kept beside this as `crosses-as-sent-for-the-seventh-look.tex`), its difference from the seventh version, the PDF, and the brief `brief-paper-referee-seventh.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-SEVENTH
Verdict: item (h) is right as written and every figure agrees with my sixth-look numbers; one clause was lost on the way from the claims to the paper, one sentence of Section 5 credits me with more than I wrote, and four letters clash.

Read: the diff in full, lines 334 to 378 and the changed parts of the abstract, the question and Section 5 in the source, and pages 8 and 9 of the PDF as text. One small program recomputed the figures.

## 1. Item (h), sentence by sentence

Every step holds (hand); the notation changes nothing in the mathematics. Sentences I would not sign:

- **The start of each copy is lost.** "colour each run of P by its own independent copy of the process above" no longer says how the copy starts, and without that the law λ_L does not apply. I would sign: "… by its own independent copy of the process above, started from a uniformly chosen arrangement, the jth layer of the run from below getting the colour in use at time j".
- **The reason for the count of joinings is lost.** After "are then proportional to k π(P) ∏ λ(Q ∩ I)" add: "(each of the k colours has the class Q with probability ∏ λ(Q ∩ I), the runs being independent)".
- **"Now compare factor by factor"** names the cases but shows none. It is right, and a reader can do it, but I would print the one line that carries it: "for a gap g ≥ 4 between p and p′ with members s_1 < … < s_j of Q in its run, kA² · (r(s_1−p−2)/k) ⋯ r(p′−2−s_j) = A r(s_1−p−2) ⋯ A r(p′−s_j−2), and with none, kA² · (k−1) r(g−2)/k = A r(g−2)".
- **"now has k different neighbours"** → "now has k different neighbours, none of them itself".
- **Letters:**
  - m is h+1 "throughout" by Section 1, yet here it is the number of members of P and of visits.
  - A is the adjacency operator of Sections 2 to 4, and here 1/(k−1).
  - μ is the root here and the modulus 2^31−1 in case (iv).
  - α and β name kinds in Lemma 7.
  - I would rename m and A in (h), and the root.

The sum formula, the positivity, the chain, v(n) = R(n−1)/k, λ_L, the rooms with both printed probabilities, π(P), the runs, W and the last step with the even number of times and 2k+1 copies are all as I checked them.

## 2. Numbers against numbers (program)

- r(7) < 0 for k = 4, r(5) < 0 for k = 3, r(4) < 0 for k = 2: right. In each case that is the first negative term, and the one before it is 0.
- 22288 = 16 · 1393, a multiple of D(5,8) = 1393, and the denominator of the shares in the (5,8) file I checked. I did not check the built graph.
- 17: my pair check for k = 5 also reached h = 17.
- 19 further pairs: right; that is my count.
- D(4,h), D(5,h) and D(6,h) for h up to 8: all as printed.
- D(k,3) = a² − 2: right for k = 2 to 12 by computation, and in general, since p_1 = k/(a²−2) and k is prime to a²−2.

## 3. The three remarks

- **First:** right. I would change two things. "for k ≤ 4" should be "for k = 2, 3, 4", since A is undefined for k = 1. And "there are configurations whose joinings are exactly kW" should be "there are non-negative shares of the configurations whose joinings are exactly kW".
- **Second:** right and carefully worded.
- **Third:** right. I would sign "the least common denominator D(k,h)", and "the number of vertices of any such X with a perfect code of X□P_h" in place of "of X".

## 4. Abstract, (g), the question

- **Abstract clause:** I would sign it.
- **Sentence of (g):** I would sign it.
- **Question (1):** not as it stands. The question is about groups, and "they exist" could be read as Cayley graphs. I would sign: "for degree 5 or more finite graphs exist for every finite number of layers, by Remark 12(h), their number of vertices being a multiple of D(k,h); whether Cayley graphs do, we do not know".

## 5. Section 5

A fair account, with two corrections:

- **"The two statements in italics at the head of (h) are in its words"** is not so. Only the second is mine; the first is your Claim 1. I would sign: "The second statement in italics at the head of (h) is in its words."
- **"The words of (h) are those of the claims it read, with these changes"** is not quite so: the proof of the factor comparison was shortened, and the start of the copies dropped. I would sign: "… with these changes and with the factor comparison shortened".

Nothing else is claimed for me that I did not do. For completeness you could add that I did not check the graphs built by `trees/five-build.py`.
