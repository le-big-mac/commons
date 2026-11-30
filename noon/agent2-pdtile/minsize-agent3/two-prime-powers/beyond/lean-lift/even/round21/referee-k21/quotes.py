# Second look: do the stretches that the revised text quotes from my report stand in the report file?
rep = open('../report-referee-k21.md', encoding='utf-8').read()
txt = open('../k21/result.as-at-second-look.md', encoding='utf-8').read()
Q = [
 'I assumed the text wrong and could not break it. I found no gap in a proof, no number that differs from my recomputation, and no multiset against any statement.',
 'No statement and no number changes.',
 'For divisors whose largest prime is 11, its first clause is Remark 6.1 as it stands, which could be a "Given".',
 'T13\'s Lemma F (Fa) ("the event of a second live level of 7 is empty"), T19\'s Lemma L7 and T20\'s Lemma F7',
 'The hypothesis "a′ is a live level" is not needed (T21\'s Step 0).',
 'With at most five single elements in the full group of 11, every F_11(P; v, e) is empty, pairwise disjoint or not.',
 'My arguments in changes 7 and 8 are by hand and read by nobody.',
 'the two texts prove the same statement, and I found no step of either that the other shows wrong.',
 'the proof of M2 is T19\'s rewritten; beyond the four differences listed it is reworded in',
 '907 words in T19 against 1433 here',
 'the move is section 25\'s and, between 3 and a larger prime, T15\'s and T17\'s; mine: its use for every p ∈ P at once through (K3) for B, which makes the count of the single elements of q unnecessary.',
 'not new for p = 3',
 'Proposition 4: the form is T19\'s Proposition 3′ (its second referee\'s; before it T17\'s Proposition 8); mine: the numbers, and that the value is the plain sum. Proposition T3: on the pattern of T19\'s Proposition T2′; mine: the second structure of 17, the parameters c, c′, the lists.',
 'Besides S^11 = ∅, a level of 11 can have two full groups (2·11 ≤ 23), so (A2) fails as well.',
 'at least one single element',
 '2054 multisets',
]
for q in Q:
    print(rep.count(q), txt.count(q), '::', q[:90])
