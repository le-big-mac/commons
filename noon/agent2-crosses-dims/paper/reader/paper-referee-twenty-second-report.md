*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's twenty-second report, on a corollary of the lemma (as many layers as cycles, or more: 69, 87 and 116 vertices by hand), word for word

*The same instance, given a page of claims (kept beside this as `claims-as-sent-for-the-twenty-second-look.md`) with the brief `brief-paper-referee-twenty-second.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. The statement without a condition on the prime, the two sentences for the paper and the argument for 92 vertices are the referee's.*

CROSSES-PAPER-REFEREE-TWENTY-SECOND

The corollary holds, and 69, 87 and 116 fall by hand; it can be stated without any condition on p, and with the trace identity 92 falls by hand as well.

**A. The corollary line by line**

Both parts are right, and so is the turning back.
- **Part 1** is right: h different eigenvalues need h rows.
- **Part 2** is right. With C = h the eigenvalues of B_j are exactly the h numbers, and their sum is −h because the path's table has trace 0.
- **The turning back** is right: f(x) = (1/p)·[t − C·(p·[x = 0] − 1)] = (t + C)/p − C·[x = 0]. Then f(0) = 0 gives t = C·(p − 1) and f(x) = C for every x ≠ 0, so every L_a is everything but 0.

Sentences I would not sign as they stand:
1. "if p divides neither number of centres c_1, c_2 (h = 3)" is not what the paper's lemma says. There, p not dividing c_1 alone gives all three numbers.
2. "What it gives (… the rings are a graph by themselves, packed if X is …)": the lemma's condition must then be checked for that graph's own counts, which are not the ones in your three lines. They are 4C′ and 3C′ (69), 5C′ and 4C′ (87, 116), for C′ rings. None is a multiple of p, so the lines stand; say it.
3. "where the lemma's condition holds" (two rings): it always holds for k ≥ 2 (see C). The proviso can go.
4. "Not tried" (one ring more than layers): tried now, see F.

**B. The lemma for four layers**

"p not 5 and p does not divide the number of vertices whose set contains 2" is the right condition, and enough.
- The four vectors are (χ_1 ± χ_4) + 2cos(iπ/5)·(χ_2 ± χ_3), with the plus sign for i odd and the minus sign for i even.
- 2cos(iπ/5) is not rational and lies in the field of √5, which meets the field of the p-th roots of unity only in the rationals exactly when p ≠ 5. So a part of index j ≠ 0 vanishes only if that of χ_2 ± χ_3 does.
- Then χ_2 ± χ_3 is constant on every cycle. No vertex has both 2 and 3 in its set, so p divides the second count (for the plus sign it divides the second plus the third, which are equal by regularity, and p is odd).
- The first count would not do in its place: a vertex may have both 1 and 4 in its set, so χ_1 − χ_4 constant on cycles says nothing about that count.

**C. The use for 69, 87 and 116**
- **The reduction** is right, with the point of A.2. For 87, part 1 alone is enough.
- **The counts** are right: 12, 9, 12; 15, 12, 12, 15; 20, 16, 16, 20. In all three cases k = 4 is far below p − 1.
- **The line in brackets** is right in its second working. D is prime to k, so it divides 3p; D ≥ 7, so D is p or 3p; the counts are then positive and smaller than p.
- **It holds more widely,** by the same argument. With c cycles, D = d·p with d dividing c, and the count in question is (c/d)·k.
  - Three layers, c ≤ 3: (c/d)·k is below p because c·k < k² + 2k − 1 for k ≥ 2.
  - Four layers, c ≤ 4: it is below p because c·k < k² + 3k + 1. Also p = 5 cannot occur, since k² + 3k + 1 is none of 5, 10, 15, 20 for k ≥ 2.

  So no condition on p is needed at all.

**D. Trivial members**
- **Disjoint complete graphs K_p (k = p − 1).** Part 2 does not exclude them; Theorem 1 does. With that, k = p − 1 can be allowed.
- **k = 1.** p disjoint edges are two rings and their product with P_3 has a perfect code. The lemma's condition fails there (p divides the first count, p, and the second, 0), so the corollary is rightly silent. "k ≥ 2" must stay in every sentence.
- **k = 0.** Likewise silent: the first count is 0.
- **Known graphs.** The Coxeter graph has four cycles and three layers, one cycle more than layers, and is not touched. A cycle of length 21 as three rings of 7 comes out excluded, as it must.

**E. The sentences I would sign, and what still rests on searches**

> \emph{Let $p$ be an odd prime and $X$ a graph in which every vertex has exactly $k$ neighbours, $2\le k\le p-1$, with an automorphism of order $p$ all of whose cycles have length $p$. If there are at most three such cycles, $X\cp P_3$ has no perfect code; if there are at most four, $X\cp P_4$ has none.} Let there be $c$ cycles and $h$ layers. $D(k,h)$ divides $cp$ and exceeds $c$, so it is $dp$ with $d$ dividing $c$, and the number of vertices whose set contains $1$ (for $h=3$), or $2$ (for $h=4$), is $(c/d)k$, positive and less than $p$; and $p\ne5$ for $h=4$. So, by the lemma, the $h$ needed numbers are eigenvalues of every $\Theta_j$ with $j\ne0$; they are different, and $\Theta_j$ has $c$ rows: so $c=h$, they are all its eigenvalues, and $\operatorname{tr}\Theta_j=-h$ for every $j\ne0$ (the numbers $2\cos(i\pi/(h+1))$ are the eigenvalues of $P_h$, with sum $0$). Fourier inversion gives $\mu(x)=(\sum_a|U_{aa}|+h)/p-h[x=0]$ for the number $\mu(x)$ of $a$ with $x\in U_{aa}$; as $\mu(0)=0$, $\mu(x)=h$ for every $x\ne0$: every $U_{aa}$ is all of $\Z/p$ but $0$. Then $k=p-1$, there are no edges between the cycles, and $X$ consists of complete graphs, which Theorem~\ref{T1} excludes.

> So $69=3\cdot23$, $87=3\cdot29$ and $116=4\cdot29$ vertices fall without a search (the cycles of length $p$ make up a union of components with at most that many cycles), and the statement on two cycles is shown again for three and four layers.

Below 110 the searches left would be 55, 68, 92 and 102; with F, only 55, 68 and 102.

**F. One thing not asked, and one cycle more than layers**

Not asked: that the conditions hold by themselves (C above), so the corollary needs no proviso and its three uses need no table of counts.

One cycle more than layers: by the lemma the trace identity of the passage on 55 now holds for every matrix Θ_0, with the needed numbers summing to −3 and their squares to 7 for three layers.
- **92 falls by hand.** For four cycles of 23 with k = 4 the identity reads 23·Σμ² = 16 − tr Θ_0² + T² + 6T, with T = tr Θ_0.
  - Σμ² ≥ T and tr Θ_0² ≥ Σ|U_aa|² + 16 − T, so Σ|U_aa|² ≤ T·(T − 16), with T ≤ 16.
  - That leaves T = 0 (T = 16 would need 64 ≤ 0).
  - Then the squares of the sizes between cycles would add to at most their sum, 8, so every size is at most 1; but there are only six pairs.
  - A program of a few lines agrees: 0 of the 10 matrices.
- **68 does not fall, but shrinks.** Of the 26 matrices one is left: a cycle with two inner neighbours joined by one difference to each of three cycles with four inner neighbours, Σμ² = 18. That is 175,616 graphs before the multipliers.
- **55 does not fall.** 17 of the 291 matrices are left: the 15 of the sixteenth look and 2 of the 7 where the old rule said nothing.

**Housekeeping**

I ran one program, under a second, at nice 19, with no file written: the trace identity on the matrices of sizes for 68, 92 and 55. `ps -u agent2` at 08:44 UTC shows no process of mine.
