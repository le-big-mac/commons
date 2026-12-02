s = open('part1.md').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
rep("**Every other multiset that is not heavy has |N′(B)| ≤ 17438.** (I do not claim that 17438 occurs.)",
    "**Every other multiset that is not heavy has |N′(B)| ≤ 17438, and 17438 occurs** (on Z_21175 = Z_(25·7·121): the structure of (c) with (4,4,4,4,4,2,2) at 7 and, at the second level of 11, the form (3,1^10), (1^11) of N24's Lemma A24 (A11), which has 6 signings: |A(B)| = 2054; part 3 (3)). A multiset with 17438 has the structure of (c) and |A(B)| = 2054; I do not claim the list of them.")
rep("- (e) *By the modulus.* If 11 has no live level for B (a modulus prime to 11): |N′(B)| ≤ 15384 + 2048 = **17432**, which occurs on Z_175. If 7 has no live level for B (a modulus prime to 7): |N′(B)| ≤ 15384 + 8 = **15392**, which occurs on Z_275.",
    "- (e) *By the modulus.* On a modulus prime to 11, and whenever 11 has no live level for B: |N′(B)| ≤ 15384 + 2048 = **17432**, which occurs on Z_175. On a modulus prime to 7: |N′(B)| ≤ 15384 + 8 = **15392**, which occurs on Z_275.")
open('part1.md', 'w').write(s)
s = open('part2.md').read()
rep("and if |A(B)| < 2056 then |A(B)| ≤ 2054 and |N′(B)| ≤ 17438; every other structure has at most 16588.",
    "and if |A(B)| < 2056 then |A(B)| ≤ 2054 and |N′(B)| ≤ 17438; every other structure has at most 16588. *17438 occurs:* let B have the structure of (c) at the second level of 5, be one full group (4,4,4,4,4,2,2) at the first level of 7, and at the second level of 11 two full groups (3,1^10) and (1^11) (on Z_21175, by the Chinese remainder theorem). By N24's Lemma A24, (A7) and (A11), A(B) holds the 2048 signings with seven equal sums ±2 (sum ±14) and the 6 signings of the form (3,1^10), (1^11) (sum ±22), and |A(B)| ≤ 2054 since level a_11 is not (4,2^10); the 15384 signings of Pure_i(B) \\ F_0(B) have sums ±10, ±20: |N′(B)| = 15384 + 2054 = 17438 (counted on three such multisets: part 3 (3)).")
rep("(e) *A modulus prime to 11:* 11 has no live level, so A_11(B) = ∅,", "(e) *A modulus prime to 11, or 11 without a live level:* A_11(B) = ∅,")
open('part2.md', 'w').write(s)
s = open('part3.md').read()
rep("@@SUMMARY@@\n", """@@SUMMARY@@

**(3) The second value** (`second17438.py`, output `second17438.out`): three built multisets on Z_21175 = Z_(25·7·121) with the structure of Statement 6 (c) at the second level of 5, (4,4,4,4,4,2,2) at 7 and the form (3,1^10), (1^11) at the second level of 11; the program ASSERTS |A(B)| = 2054 and |N′(B)| = 17438 on each, and every clause of (2):

```
@@INCLUDE second17438.out@@
```

**(4) What the tests do not reach.** The moduli have the primes 5, 7 and 11 only, 7 to the first power (N24's numbers for 13, 17, 19 and for the second level of 7 are taken, not tested here), and at most three levels of 5. Case C is tested only as far as its inputs are: the bound P(S) + 14572 cannot fail unless N24's Lemma C24 does. Statement 6 (d) and (e) are met as values on built multisets and asserted as bounds on every multiset; "exactly if" is on paper.
""")
rep("- *Statement 5:* if B is not heavy,", "- *Statement 6:* if B is not heavy,")
rep("- *Case C:* the pure signings of all levels are those of level i", "- *Case V (Statements 1 (c) and 4):* no level below i is live; every signing of N′(B) lies in A(B) or in Pure_i(B); T″(B, i) is empty and no signing outside F_0 is bad at a divisor with a higher exponent of 5; |N′(B)| ≤ P(S) + 2056.\n- *Case C:* the pure signings of all levels are those of level i")
rep("Statement 5 (d), (e) as \"exactly if\" (the values 17440, 17432, 15392 are met", "Statement 6 (d), (e) as \"exactly if\" (the values 17440, 17438, 17432, 15392 are met")
rep("the numbers 13, 61, 157, 1, 331, 98;", "the numbers 13, 61, 157, 1, 331, 7, 91;")
rep("in case C: 2016 and its two structures, 1680, 1632 and its structure, and the two descriptions of Statement 4;", "in case C: 2016 and its two structures, 1680, and at least five groups; in case V: 1632 and its structure, 1630, 1568, and the description of Statement 5;")
rep("and the sums of Statement 5 (e); 9256.", "and the sums of Statement 6 (e); 9256.")
rep("- `M`, `Eplus`, `C`: a structure of that case,", "- `M`, `Eplus`, `V`, `C`: a structure of that case,")
rep("- `walk`: the multiset of Statement 5 (d)", "- `walk`: the multiset of Statement 6 (d)")
rep("- `top`: ((6,4,4,4,4); 2) and the other structures of case E24 with a bound of at least 15000, with (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11;", "- `top`: ((6,4,4,4,4); 2) and the other structures of case E24 with a bound of at least 15000, with (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11 (on Z_175 and Z_275 the modulus has only one of the two);")
open('part3.md', 'w').write(s)
print('text edits 2 made')
