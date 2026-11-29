import sys
d = open('section-32.draft.md', encoding='utf-8').read()
w = open('whose.txt', encoding='utf-8').read()
g = open('given.txt', encoding='utf-8').read()
t = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md', encoding='utf-8').read()
olds_d = [
 "My climb moved one element at a time (`lean-lift/even/fourteen/climb14.py`), so that from a multiset with pairs it could reach another only through worse ones.",
 "in a run that starts from seven pairs of equal elements and moves a pair together",
 "a multiset with 4046 has a modulus divisible by 945, and its two pairs together are one of the two classes of four at its first live level of 5",
 "It says itself that it uses in five places what earlier proofs show and their statements do not say;",
 "*Neither* opened the other's folder, by their reports;",
 "it gives necessary conditions (its Corollary D and Remark D′), among them that 945 divides the modulus,",
 "Both texts were written in under an hour.",
]
for o in olds_d: print('draft', d.count(o), '|', o[:70])
olds_w = [
 ". Section 17's third text's and the thirteen-element text's, after RK's report: ",
 ", and from the notes on fourteen elements in its part 7 \"the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2)\" and \"the structures",
 "to every odd modulus through Lemma T and (8.2) to (8.6)\"; \"Lemma 11s",
]
for o in olds_w: print('whose', w.count(o), '|', o[:70])
quotes = [
 "the one-line proof that a signing bad at a power of 3 has a sum divisible by 3 (Lemma 9 (a)), which Lemma 11s repeats for eleven elements",
 "(γ), (G), (H) as it states them; Lemma X with (C), (D)",
 "the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2), the 450 and the product 168 for (6,6,2)",
 "need the common divisor to be followed",
 "Lemma S6 does that",
 "new are the case (4,1,1), \"bad only at d with 3^(j_1) | d\" and the count 8 of (b)",
 "I checked these proofs only by reading them once.",
 "I did not check them line by line",
 "but I wrote all 24 in one pass",
 "In lists of running processes I saw the names of three processes of the other role (a program name and its arguments); I opened nothing of its folder.",
 "The text as returned said \"in four places\"; the fifth is the third referee's change 4.",
 "Let B, a multiset of fourteen elements on Z_n, n odd, have 4046 bad signings",
 "moves: one element, or a pair of equal elements together",
 "4044 and nothing above it came out of all three",
 "and (ii), for 7, on next to nothing",
 "at one level only",
 "I expect \"3-split (10,2,2) with the two pairs forming one class of four modulo 5^(i_1), the other class of four inside C, the seven classes modulo a power of 7 pairs, and C attaining 38\", but I proved none of it",
]
for q in quotes: print('T14', t.count(q), '|', q[:70])
print(1313538 + 1219320 + 1264599)
