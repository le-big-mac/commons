s = open('r1.md').read()
reps = [("has |N′(B)| ≤ 2106. (What the proof of (iv) needs is the weaker 4·s_C + |S| + |N′(B)| ≤ 2722 for these B.)",
         "has |N′(B)| ≤ 2106. (N′ and the structure of 5 depend only on the residues modulo the part of the modulus prime to 3, and every multiset of twenty elements on a modulus prime to 3 becomes one of the row by residues modulo 3; so H is the same as: **every multiset of twenty elements on an odd modulus has |N′| ≤ 2106 unless it is one full group at a level of 5 with sizes in H20**. It follows from any Lemma N20 that has |N′(B)| > 2106 only for such full groups; for them Lemma N20h has the numbers. What the proof of (iv) needs is the weaker 4·s_C + |S| + |N′(B)| ≤ 2722 for the multisets of the row outside the five lists.)"),
        ("the best proved number for the whole row is 32328 + sup |N′(B)|.",
         "for the whole row this text proves 32328 + |N′(B)| and no bound for |N′(B)| outside the five lists.")]
for old, new in reps:
    assert s.count(old) == 1, old[:30]
    s = s.replace(old, new)
open('r1.md', 'w').write(s)
