"""Plan for twenty-four elements: second list of replacements in plan24.src.md (each old text must stand exactly once).
usage: edit_src2.py"""
R = [
("(W18's Lemma 10: a sub-multiset that misses a class modulo 5^i has no signing outside \"sum 0\" that is bad at a power of 5) is stated for",
 "(W18's Lemma 10: a sub-multiset of an even number of elements that meets \"at most four of the five classes modulo 5^i\" \"is 5-free\"; by its Theorem 9 that is what keeps a union of two classes of C from having a signing of N′ that needs a 5; I did not look up the definition of the word) is stated for"),
("NP(22) enters S′ of (20,2,2) (16412 = 2·8206) and, through NU(22), nothing else that matters ((21,2,1) has II = 0 because NU(3) = 0);",
 "NP(22) enters rule (R4) where two classes have twenty-two elements together and is the row's number in (20,2,2) (S′ ≤ 16412 = 2·8206); through NU(22) it enters nothing that matters ((21,2,1) has II = 0 because NU(3) = 0);"),
("All of these rows but (21,3) are closed with more than 200000 to spare, so the table does not need β(22) or T23's lemma at full value.",
 "The rows (22,2), (22,1,1), (20,3,1) are closed with more than 200000 to spare, so the closed part of the table does not need β(22) or T23's lemma at full value; (21,3) is in 2.3 and (20,2,2) in part 3."),
("No row with a class of odd size is near the record from below (at twenty-two none had more than 828330 of the 836930).",
 "From below I know nothing of this row: no first split with a class of odd size was searched for twenty-four (at twenty-two T22 proved that no multiset with a class of odd size at its first split has more than 828330 of the 836930)."),
("3-split by 3-split (eleven 3-splits of three even classes, each a row text of twenty). I did not open those texts.",
 "3-split by 3-split (eight 3-splits of three even classes, five of them with a row text of twenty, and the 3-splits of two classes). I did not open those texts."),
]
s = open('plan24.src.md').read()
for old, new in R:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
open('plan24.src.md', 'w').write(s)
print('%d replacements made' % len(R))
