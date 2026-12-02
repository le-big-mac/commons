def load(f):
    global s
    s = open(f).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
load('part0.md')
rep("whose numbers 17440, 16456, 16392 are attained; 17440 exactly if B has that structure at 5 and is one full group", "whose numbers 17440, 16456, 16392 are attained; 17440 exactly if B has ((6,4,4,4,4); 2) at a level of 5 and is one full group")
rep("the inclusions of Statements 2, 3, 4; the numbers 12, 12, 8, 8 and 68, all five attained;", "the inclusions of Statements 2, 3, 4, 4b; the numbers 12, 12, 8, 8 and 68, all five attained;")
open('part0.md', 'w').write(s)
print('text edits 10 made')
load('part1.md')
rep("From Q3 (`quarter/three/result.md`, §1 and §3): (F1) in both directions, (F2), Lemma G (i), (ii), (iii), and that a group of exactly one element is not flat.",
    "From Q3 (`quarter/three/result.md`, §1 and §3): (F1) in both directions, (F2), (F3) (once, in (S7) of Statement 4b), Lemma G (i), (ii), (iii), and that a group of exactly one element is not flat.")
rep("and |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements (N1's Lemma N, T12's Lemma N12, T14's Lemma N14).",
    "and |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements (N1's Lemma N, T12's Lemma N12, T14's Lemma N14); |N| ≤ 1202 for fifteen elements (T15's Proposition B′; in Statement 4b only).")
open('part1.md', 'w').write(s)
load('part4.md')
rep("(F1) and (F2) stand there with the names of their Lean theorems, which I did not open. (F3) is not used.", "(F1) and (F2) stand there with the names of their Lean theorems, which I did not open. (F3) is used once, in (S7).")
rep("- **(8.2) to (8.8), |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements:** in the form in which N24's \"Given\" quotes them; I did not open N1, T12 or T14.",
    "- **(8.2) to (8.8), |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements, |N| ≤ 1202 for fifteen:** in the form in which N24's \"Given\" quotes them; I did not open N1, T12, T14 or T15.")
open('part4.md', 'w').write(s)
print('text edits 10, second half, made')
load('part3.md')
rep("(kept as they came; before Statement 4b was written, and before the moduli with 49 and 13; what they asserted is a subset of what the runs of (2) assert: the clause on the structure with 16588 for 16456 and 16252; in `test-C91-875.out` case C still held the two structures of case C5, 91 structures, with P(S) + 14572 as their only bound; `test-C-875.out` and `test-c5-175.out` have case C5 and its assertions).",
    "(kept as they came, from the time when the text was being written: before the moduli with 49 and 13, and before the clause of Statement 6 (c) was asserted with 16456 and 16252: they assert it with 16588. The first five are from before Statement 4b: in `test-C91-875.out` case C still held the two structures of case C5, 91 structures, with P(S) + 14572 as their only bound; `test-c5-175.out` and `test-C-875.out` have case C5 and its assertions.)")
open('part3.md', 'w').write(s)
print('text edits 10, third part, made')
load('part0.md')
rep("*The like of U20's Statement 13* (\"more than t signings at 7 leave none at a power of 5\"), which the brief expected to be needed, **is not needed and not proved**:", "*The like of U20's Statement 13* (\"more than t signings at 7 leave none at a power of 5\"), the first of the two ways that the brief names, **is not needed and not proved**; the second way, the structures of 5 sorted, is the one taken:")
open('part0.md', 'w').write(s)
print('text edits 10, fourth part, made')
load('part4.md')
rep("in the form in which N24's \"Given\" quotes them; I did not open N1, T12, T14 or T15.", "in the form in which N24's \"Given\" quotes them; I did not open N1, T12 or T14. Of T15 (`fifteen/t15/result.final.md`) I read the statement of Proposition B′ in place (\"For every multiset B of fifteen elements: |N(B)| ≤ 1202\"; its head says that it was added after T15's reports and who read it), not its proof.")
open('part4.md', 'w').write(s)
load('part7.md')
rep("- **Not done:** the list of the multisets with the second value 17438", "- **Not done:** a sharper number for the 1202 of Statement 4b (c): it is the bound for ALL signings of fifteen elements at divisors prime to 3 (T15: \"So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204\", where, as I read that line without its proof, the 924 are at the powers of 5, which the signings of X_j do not need); nothing rests on it being sharp.\n- **Not done:** the list of the multisets with the second value 17438")
open('part7.md', 'w').write(s)
s = open('verify_quotes.py').read()
a = "for num in (15384,"
b = "Q.append((E + 'fifteen/t15/result.final.md', \"For every multiset B of fifteen elements: |N(B)| ≤ 1202\"))\nQ.append((E + 'fifteen/t15/result.final.md', \"So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204\"))\nfor num in (15384,"
assert s.count(a) == 1; s = s.replace(a, b)
open('verify_quotes.py', 'w').write(s)
print('text edits 10, fifth part, made')
load('part4.md')
rep("**I did not compute again the numbers 13006, 1202, 330, 26, 8 (the sum 14572) or 2056, 2054, 2048, 8: they are taken from N24's statements**,",
    "**I did not compute again the numbers 13006, 1202, 330, 26, 8 (the sum 14572) or 2056, 2054, 2048, 8: they are taken from N24's statements** (by hand I looked only at the top line of each of N24's five lists: 13006, 1202, 330, 26, 8 are the earlier texts' bounds for sixteen, fifteen, thirteen, nine and seven elements, each for one large class with a single element of the full group, as Tool B gives; not at the lists themselves),")
open('part4.md', 'w').write(s)
print('text edits 10, sixth part, made')
load('part1.md')
rep("- (c) (S7) a signing of seven elements that is bad at some e prime to 15 has seven equal signs. For (13,5,2,2,2):",
    "- (c) (S7) a signing of seven elements that is bad at some e prime to 15 has seven equal signs (this is the case r = 7 of R14a's (D7), `rows18/r14a/result.final.md`: \"Let ζ be a signing of a multiset D of r ≤ 7 elements that is bad at some e″ ≥ 1 all of whose prime factors are at least 7. Then σ(ζ) = 0 (so r is even), or r = 7, ζ has seven equal signs\"; I found it there after I had written my three lines, which stay in the proof). For (13,5,2,2,2):")
open('part1.md', 'w').write(s)
load('part5.md')
rep("(S7) is not: for the powers of 7 it is the number 2 for seven elements in N24's list, and the line with (F3) is the step by which N24's proofs exclude the primes from 11 on. I did not search the earlier texts for a lemma of this kind beyond U20's Statements 13 and 14, which treat such levels through the list at 7.",
    "(S7) is not: it is the case r = 7 of R14a's (D7) (U20's \"Given\" quotes it), which I found by a search for the words \"seven equal signs\" in six texts (U20, N24, N22, T20, W18, R18a) after writing my own lines. In the same six texts I searched for a level of 5 below the lowest level with a pure signing (the words \"live level below\", \"lower live level\", \"both parities\"): U20's Statement 13 meets such levels, full groups with sizes of both parities, and uses them through its remark (D′) to show that NO signing is bad at a power of 5; I found no count of the signings at 5^j·e″ of such a level. A search by words in six texts is not a reading of them.")
open('part5.md', 'w').write(s)
load('part4.md')
rep("- **N22** (`round23/n22/result.final.md`): \"Setting and words\" only.", "- **N22** (`round23/n22/result.final.md`): \"Setting and words\" only. **R14a** (`rows18/r14a/result.final.md`): the statement of (D7) only, in place.")
open('part4.md', 'w').write(s)
s = open('verify_quotes.py').read()
a = "for num in (15384,"
b = "Q.append((E + 'rows18/r14a/result.final.md', \"Let ζ be a signing of a multiset D of r ≤ 7 elements that is bad at some e″ ≥ 1 all of whose prime factors are at least 7. Then σ(ζ) = 0 (so r is even), or r = 7, ζ has seven equal signs\"))\nfor num in (15384,"
assert s.count(a) == 1; s = s.replace(a, b)
open('verify_quotes.py', 'w').write(s)
print('text edits 10, seventh part, made')
load('part5.md')
rep("and uses them through its remark (D′) to show that NO signing is bad at a power of 5;", "and uses them through its remark (D′) to show that no signing outside F_0 is bad at a power of 5;")
rep("A search by words in six texts is not a reading of them.", "For Statements 3 and 4 I searched U20, N24, N22 and three of N24's referee reports (n24a's first, n24b's first and second) for the words \"even full groups\" and \"class of fourteen\": nothing on two even full groups, and the lines with a class of fourteen are about a class of fourteen INSIDE the full group. A search by words is not a reading of these texts.")
open('part5.md', 'w').write(s)
print('text edits 10, eighth part, made')
load('part5.md')
rep("What I add: the form \"a class of one element and at most four groups\",", "N24's referee n24b counted \"two odd full groups at the second level of 5\" (\"10 structures, 4 each\") and met \"= Tool 1 + a each time\" for |N′|: the equality of Statement 2 (b) without T″, seen in counts before me, not proved there. What I add: the form \"a class of one element and at most four groups\",")
open('part5.md', 'w').write(s)
s = open('verify_quotes.py').read()
a = "for num in (15384,"
b = "Q.append((E + 'round-n24/report-referee-n24b.md', \"two odd full groups at the second level of 5\"))\nQ.append((E + 'round-n24/report-referee-n24b.md', \"10 structures, 4 each\"))\nQ.append((E + 'round-n24/report-referee-n24b.md', \"= Tool 1 + a each time\"))\nfor num in (15384,"
assert s.count(a) == 1; s = s.replace(a, b)
open('verify_quotes.py', 'w').write(s)
print('text edits 10, ninth part, made')
