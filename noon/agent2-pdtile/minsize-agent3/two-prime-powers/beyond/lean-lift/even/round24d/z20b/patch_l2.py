"""one-off edit of part2.md at the last replacements (after the referees' second looks)"""
s = open('part2.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
rep("(T18's Lemma N18 (b)): above 518 only for (4,4,4,4,2).",
    "(T18's Lemma N18 (b); (b) applies: A lies in one class modulo 5^(i−1), so no lower level has such a signing, and the signings with five equal sums ±2 at level i number 512, 480, 450, 448, all in N_5(A) \\ F_0(A); if it did not apply, Lemma N18 (c), (d) would give 456): above 518 only for (4,4,4,4,2). (The words from \"(b) applies\" on were added at the last replacements, in referee z20ba's words, its change 1 at the second look; referee z20bb's change 3 asks for the same. Lemma N18 (b) is stated under \"|N_5(B) \\ F_0(B)| > 256, with the structure of Lemma C18 (5) at level i\", looked up in place; the four numbers are 2·4^4, 2·15·4·4, 2·15·15 and 2·56·4.)")
rep("(As returned the first line of (b) had 32, 32, 32 for the rows (10,8,2), (10,6,4), (8,8,4), from triples with two such differences, like (4, 0, 2).)",
    "(The first line of (b) has 32, 32, 32 for the rows (10,8,2), (10,6,4), (8,8,4), from triples with two such differences, like (4, 0, 2); it stands, true and not sharp.)")
rep("*Sixteen elements:* by Z20's proof of its Lemma B, |Z(C_16)| ≤ 2208", "*Sixteen elements:* by Statement 3⁰, |Z(C_16)| ≤ 2208")
open('part2.md', 'w').write(s)
print('part2.md edited')
