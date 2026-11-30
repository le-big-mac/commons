def rep(fn, pairs):
    s = open(fn).read()
    for old, new in pairs:
        assert s.count(old) == 1, (fn, old[:70], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w').write(s)
rep('r1-add.md', [
 ("**Remark I20′ (when |S| can exceed 518).",
  "**Remark X (two coprime moduli with at most two primes each). ADDED AFTER THE REPORTS: the first referee's (its 5.4), found again by a program of my own.** *Given: (F1) in both directions; the Chinese remainder theorem; the enumeration of `uw2.py` (a count by program: the proof reduces the statement to it).* Let M_1, M_2 be coprime, each a prime or a product of two different primes among 5, 7, 11, 13, 17, 19. (a) A signing with a sum other than 0 of a multiset of at most sixteen elements is not bad at both M_1 and M_2. (b) For eighteen elements there is such a signing exactly for {55, 91}, with sum ±6, and for {65, 77}, with sum ±18: the two of A_X. (c) For twenty elements exactly for {5, 91}, {85, 91}, {91, 95} with sum ±20, for {55, 91} with sum ±6 or ±20, and for {65, 77} with sum ±18. So on such divisors R14a's Lemma U16 has no counterexample of the kind of A_X (that lemma is proved in R14a; this is a count beside it), and for eighteen elements the two kinds of signings without a least divisor that the tests met are the only ones on such divisors. Not covered: prime powers; divisors with three primes.\n\n"
  "**Remark I20′ (when |S| can exceed 518)."),
])
rep('r2-add.md', [
 ("**Proof of Remark I20′.**",
  "**Proof of Remark X.** *One prime.* A signing is bad at p exactly if the p class sums are equal ((F1), x = 1); with f(x) the net count at x (elements counted with their signs), f is a constant c, the signing has p·|c| + 2t elements (t pairs of opposite signs at one residue) and the sum p·c. *Two primes.* Identify Z_pq with Z_p × Z_q and let f(x, y) be the net count at (x, y). By (F1) (level 1 of p, a root ζ of order q) the signing is bad at pq exactly if the p slices Σ_y f(x, y)·ζ^y are equal; an integer combination Σ_y c_y·ζ^y of the powers of a root of prime order q vanishes exactly if the c_y are equal (the minimal polynomial of ζ is 1 + X + … + X^(q−1)); so exactly if f(x, y) − f(x′, y) does not depend on y, that is f(x, y) = u(x) + w(y). The signing then has Σ|f| + 2t elements and the sum q·Σu + p·Σw. *Coprime moduli.* A signing of m elements with sum s that is bad at M_1 and at M_2 exists exactly if each of the two moduli has a signed multiset of m elements with sum s bad at it: pair the elements of equal sign and take residues by the Chinese remainder theorem. *The enumeration* (`uw2.py`). For an f = u + w with at most twenty elements, Σ_y g(w(y)) ≤ 20 with g(t) = Σ_x |u(x) + t|, so min g ≤ 20/q, and after a shift (u + a, w − a) the nonzero values of u have Σ|u(x)| ≤ ⌊20/q⌋ ≤ 2 (q ≥ 7). The program goes through these u and, for each, through all numbers of columns with each value of w, keeps for every sum the least number of elements, holds itself against a direct search on Z_35, and ASSERTS (a) for every size from 1 to 16, (b) and (c). ∎\n\n"
  "**Proof of Remark I20′.**"),
])
rep('r8.md', [
 ("**5.4 NOT taken as a statement**: the exhaustive list on two-prime moduli (R14a's Lemma U16 is safe from a multiset of the kind of A_X on squarefree divisors with at most two primes; for eighteen elements exactly the pairs (55, 91) and (65, 77)) is the referee's count by its program `uw.py`; I had no time to write an enumerator of my own and so cannot assert it by a program of mine; it is the referee's, unrefereed, in its words: \"Sixteen elements: no two coprime moduli (a prime or a product of two) share a sum other than 0\", \"Eighteen elements: exactly (55, 91) at sum 6 and (65, 77) at sum 18, the author's two\", \"Not covered: prime powers and three primes\".",
  "5.4 taken, late in the sitting: Remark X. The exhaustive list on two-prime moduli is the referee's count by its program `uw.py` (which I did not open); I wrote an enumerator of my own (`uw2.py`) with the two reductions of the proof, and it finds the referee's list again, for sixteen, eighteen and twenty elements, word for word (\"Sixteen elements: no two coprime moduli (a prime or a product of two) share a sum other than 0\", \"Eighteen elements: exactly (55, 91) at sum 6 and (65, 77) at sum 18, the author's two\", \"Twenty elements: (5, 91), (85, 91) and (95, 91) at 20; (55, 91) at 6 and 20; (65, 77) at 18\", \"Not covered: prime powers and three primes\")."),
 ("**What I could not do.** A program of my own for the first report's 5.4; a test of Remark W20‴", "**What I could not do.** A test of Remark W20‴"),
])
rep('r0.md', [
 ("- *Not taken* (the first referee's 5.4, its own and unrefereed, by a program that I did not write again): on squarefree divisors with at most two primes a multiset of the kind of A_X cannot exist for sixteen elements, and for eighteen there are exactly the two pairs (55, 91) and (65, 77).",
  "- **Remark X** (the first referee's, by its exhaustive list; found again by an enumerator of my own): on coprime squarefree divisors with at most two primes each (primes 5 to 19) a signing of the kind of A_X does not exist for at most sixteen elements, and for eighteen there are exactly the two pairs (55, 91) and (65, 77). Not covered: prime powers and divisors with three primes."),
])
rep('r4.md', [
 ("the first report's 5.4 (an exhaustive list on two-prime moduli) is NOT taken as a statement (part 8).",
  "the first report's 5.4 (an exhaustive list on two-prime moduli) is taken as Remark X only after an enumerator of my own found the list again (part 8)."),
])
rep('r7.md', [
 ("*Not done:* a program of my own for the first referee's exhaustive list on two-prime moduli (its 5.4), so that statement is not taken; a test of Remark W20‴",
  "*Done late:* a program of my own for the first referee's exhaustive list on two-prime moduli (its 5.4; `uw2.py`, one run, which found the list again at once: Remark X). *Not done:* a test of Remark W20‴"),
])
rep('r6.md', [
 ("No number of Theorem R20 rests on any of them.", "**Remark X** is a count by a program (two short reductions on paper, then an enumeration); the referee's program and mine agree. No number of Theorem R20 rests on any of them."),
])
rep('mk_r3b.py', [
 ("- NOT asserted by any program of mine: Corollary R20-T as a statement about N′ (it is a \"Given\"; the row runs assert Hypothesis H as before, and the largest |N′| met outside the five lists is on their lines and on those of `hcand.py`); T20's numbers 1904, 1842, 2076 one by one; the first referee's exhaustive list (its 5.4); Remark W20′ (iii) outside the family; Remark B.",
  "- `uw2.py` (**Remark X**; no counting of signings: an enumeration of the signed multisets u(x) + w(y) with at most twenty elements on the fifteen moduli pq and of the constant ones on the six primes): ASSERTS (a) for every size from 1 to 16, (b) and (c), and that a direct search on Z_35 finds nothing that the enumeration lacks.\n"
  "- NOT asserted by any program of mine: Corollary R20-T as a statement about N′ (it is a \"Given\"; the row runs assert Hypothesis H as before, and the largest |N′| met outside the five lists is on their lines and on those of `hcand.py`); T20's numbers 1904, 1842, 2076 one by one; Remark W20′ (iii) outside the family; Remark B."),
 ("                 *[cut(x, 330) for x in L('tables20.out') if x.startswith(('Fact E20, kind 11', 'all assertions'))]))",
  "                 *[cut(x, 330) for x in L('tables20.out') if x.startswith(('Fact E20, kind 11', 'all assertions'))],\n                 *[cut(x, 330) for x in L('uw2.out')[:3]]))"),
])
print('Remark X taken into the text')
