def load(f):
    global s
    s = open(f).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
load('part5.md')
rep("So that U20's (E3) carries over for R ≥ 8 is that referee's remark, and the values 11016 (the bound of Statement 3 (f), so it is attained), 12352 and 14926 were met by it before me.",
    "So that U20's (E3) carries over for R ≥ 8 is that referee's remark, and the values 11016, 12352 and 14926, which are 8960 + 2056, 10296 + 2056 and 12870 + 2056, were met by it before me (I did not look up which multisets had them).")
rep("(U20's own (E3) has one full group; at twenty-two two even full groups hold twenty elements too, and U20's Theorem E sends them to its crude last case).",
    "(U20's own (E3) is stated for exactly one full group; as I read U20's Theorem E, two even full groups fall under its last, crude case).")
rep("- The programs `tabh24.py`, `h24lib.py`, `testh24.py` are mine; the counting program is N22's through N24.",
    "- The programs `tabh24.py`, `h24lib.py`, `testh24.py`, `second17438.py`, `summary.py` are mine; the counting program is N22's through N24.")
open('part5.md', 'w').write(s)
load('part7.md')
rep("the five structures with 1680 have five groups too, and the same argument would need the signings of nine, eleven and thirteen elements at ALL divisors prime to 15 (N24 has them for the powers of 7 and for 7^b·11^a).",
    "the five structures with 1680 have five groups too; four of them hold a group (1^5) and a class of two, and the argument of Statement 4b would do them with |N| ≤ 26, 330 for nine and thirteen elements; the fifth, (7,1^4)+(3,1^4) with three classes of two, has classes of eleven and seven at the lower level and needs the signings of nine elements at divisors prime to 15 in their form. I did not write this out, so 16252 stands.")
rep("- **Not tested:** moduli with 49, 13, 17, 19 (N24's numbers for those primes are taken, not re-tested); levels of 5 above the third; the form of the signings of T″ (only their number).",
    "- **Not tested:** moduli with 17 or 19, and with 121 but for the three multisets of part 3 (3); 49 and 13 only in one run each (N24's numbers for those primes are taken, not re-tested); levels of 5 above the third; the form of the signings of T″ and of X_j (only their number).")
rep("My first form of Statement 3 (d) said \"64 is met\"; with the generator's mode \"seven\" 68 is met.",
    "My first form of Statement 3 (d) said \"64 is met\"; with the generator's mode \"seven\" 68 is met. My first form of the theorem had the two structures of Statement 4b in case C, the number 16588 for 16252, and \"more than 16456 only for ((6,4,4,4,4); 2)\" as not proved; Statement 4b was written after the first runs, and the runs of part 3 (4) are from before it.")
rep("- The helper scripts `edit1.py` to `edit6.py` are the one-off edits of my programs, kept as they ran.",
    "- The helper scripts `edit*.py` and `textedit*.py` are the one-off edits of my programs and of the parts of this text, kept as they ran; `laneA.sh` and `laneB.sh` start the runs of part 3 (2) one after the other; `summary.py`, `assemble.py` and `verify_quotes.py` put the text together and look the quotations up in their sources.")
open('part7.md', 'w').write(s)
load('part1.md')
rep("- (f) so |N′(B)| ≤ P(S) + |T⁺| + |T″| + 2056, which over all such structures is at most **11016 = 8960 + 2056** (at (4,4,4,2,2) with one class of eight outside;",
    "- (f) so |N′(B)| ≤ P(S) + |T⁺| + |T″| + 2056, which over all such structures is at most **11016 = 8960 + 2056** (at (4,4,4,2,2) with one class of eight outside, where it is attained;")
open('part1.md', 'w').write(s)
load('part2.md')
rep("(f) By (c), (d), (e) and Lemma A24. The numbers: `tabh24.py` (asserted). ∎",
    "(f) By (c), (d), (e) and Lemma A24. The numbers: `tabh24.py` (asserted). *11016 is attained:* let level i be (4,4,4,2,2) with one class of eight outside, and B one full group (4,4,4,4,4,2,2) at a level of 7 and one full group (4,2^10) at a level of 11 (the Chinese remainder theorem). The 8960 signings of Pure_i(B) \\ F_0(B) have sums ±10 (five equal sums ±2) and the 2056 of A(B) have sums ±14, ±22 (N24's Lemma A24, (A7), (A11)): 11016 signings of N′(B). (N24's referee n24b met 11016 in a search; my runs: part 3.) ∎")
open('part2.md', 'w').write(s)
s = open('tabh24.py').read()
a = "say('all assertions hold')\n"
b = "assert sorted(nm for b, p, nm in best['C'] if p == 1680) == sorted(['(7,3,1^3)+(1^5) ; classes outside (2^3) in 3 groups', '(7,1^4)+(3,1^4) ; classes outside (2^3) in 3 groups', '(7,1^4)+(1^5) ; classes outside (4,2^2) in 3 groups', '(3,1^4)+(1^5) ; classes outside (8,2^2) in 3 groups', '(1^5)+(1^5) ; classes outside (8,4,2) in 3 groups'])\nassert INFO[(((4, 4, 4, 2, 2),), (8,), 1)]['P'] == 8960 == 2 * 4 ** 3 * 70\nsay('all assertions hold')\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
print('text edits 7 made')
