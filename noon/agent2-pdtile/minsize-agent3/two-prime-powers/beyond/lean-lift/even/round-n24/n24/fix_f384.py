"""one-off: Lemma F24 (a): 384 in place of the crude 768 for (7,7,2^5) (when the two classes of seven have their full groups at
different levels, only the lower level has signings); tab24.body.py and the part files"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('tab24.body.py', [
 ("            else: b = max(withfull(big[0]) * withfull(big[1]), withfull(big[0]) * plain(big[1]) + withfull(big[1]) * plain(big[0])) * pr",
  "            else: b = max(withfull(big[0]) * withfull(big[1]), withfull(big[0]) * plain(big[1]), withfull(big[1]) * plain(big[0])) * pr     # one level only has signings"),
 ("max(F24B.values()) == 768 and len(F24B) == 10", "max(F24B.values()) == 384 and len(F24B) == 10 and sorted(F24B.values()) == [256] * 5 + [384] * 5"),
])
rep('part0.md', [("(above the first live level of 7 at most 768 signings, in ten structures;", "(above the first live level of 7 at most 384 signings, in ten structures, and 384 occurs;")])
rep('part1.md', [
 ("and **|L′(B)| ≤ 768** (at most 768 for the first structure, 384 for the next four, 256 for the last five; crude).",
  "and **|L′(B)| ≤ 384** (at most 384 for the first five structures, 256 for the last five; 384 is attained in the first, third, fourth and fifth: part 3 (4)); only one level l′ has such signings."),
])
rep('part2a.md', [
 ("If two have, K_1 and K_2 (both of seven elements): at the level of the full group of K_1 the class K_2 has κ or π patterns, and likewise with the two exchanged: |L′(B)| ≤ max(κκ, κπ + πκ)·2^5 = (2·6 + 6·2)·32 = 768.",
  "If two have, K_1 and K_2 (both of seven elements, and a full group in a class of seven is (1^7)): if both hold a full group, at levels l_1 ≤ l_2, then for l_1 < l_2 the seven elements of K_1 lie in seven classes modulo 7^(l_1) and are groups of one element at level l_2, so only level l_1 has signings; at the one level with signings one class has κ(7) = 2 patterns and the other κ(7) = 2 or π(7) = 6: |L′(B)| ≤ 2·6·2^5 = 384."),
 ("(asserted: ten structures, largest number 768)", "(asserted: ten structures, five with 384 and five with 256)"),
])
rep('part2b.md', [("*l′ > l:* Lemma F24 (a): at most 768, and then no full group of level l has a single element.", "*l′ > l:* Lemma F24 (a): at most 384, and then no full group of level l has a single element.")])
rep('part3.md', [
 ("5832; 768 and the ten structures of Lemma F24, with the numbers by class;", "5832; 384 and the ten structures of Lemma F24, with the numbers by class;"),
 ("the number 384 of the list is met for (10,4,2^5), (12,2^6), (9,5,2^5); for (7,7,2^5) with the two classes of seven at different levels 384 is met, where the list has the crude 768:",
  "the number 384 of the list is met for (10,4,2^5), (12,2^6), (9,5,2^5), and for (7,7,2^5) with one class of seven (1^7) modulo 49 and the other in one class modulo 49:"),
 ("64 is met (Z_49); the numbers 768, 384, 256 are bounds: the largest numbers met by structure are in the lines of (4).",
  "64 is met (Z_49); 384 is met in four of its five structures (built, (4)); 384 for (7,5,4,2^4) and the five numbers 256 are bounds that no count of mine meets."),
])
rep('part4.md', [
 ("6. **Lemma F24 (a)**: its ten structures and numbers are a program's enumeration", "6. **Lemma F24 (a)**: its ten structures and numbers are a program's enumeration"),
])
s = open('built24c.py').read()
old = "('(7,7,2^5), two levels apart', S4,"; new = "('(7,7,2^5), one class of seven (1^7) modulo 49 and the other in one class modulo 49', S4,"
assert s.count(old) == 1; open('built24c.py', 'w').write(s.replace(old, new))
print('ok')
