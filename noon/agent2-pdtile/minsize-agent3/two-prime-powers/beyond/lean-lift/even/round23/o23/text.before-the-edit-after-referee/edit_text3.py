"""Role O23.  One-off edit of parts 3 and 7 of the text: three sentences that the later outputs overtook."""
def patch(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old); s = s.replace(old, new)
    open(name, 'w').write(s)
patch('p3.md', [
 ('(three multisets outside the setting M; the last is the lower end for the moduli prime to 3):', '(three multisets outside the setting M: the lower ends of Corollary P23):'),
 ('the search is a look for a structure that the theorem would not expect, and it found none: its best counts are those of its starts or near them.', 'the search is a look for a structure that the theorem would not expect, and it found none: every count is below the number of its case (the family `split` came from a start without a split to the 3-split (19,3,1), with a count a little below that row, 798668; the family `seven` stayed at its starts, below the candidates above reduced; the family `powers` reached the 3-split (15,7,1) on a modulus with 27).'),
])
patch('p7.md', [
 ('its best counts are those of its starts or near them). The 936346 came from multisets built by hand in O21\'s way, not from a search.', 'its largest counts are for the first splits (19,3,1) and (15,7,1), under their rows, and in the family `seven` those of its starts). The 936346 came from multisets built by hand in O21\'s way, not from a search.'),
])
patch('p3.md', [
 ('the largest |N′(D)| met is `ND` there (with B not heavy at 5: `ND_not5`), against the 23504 of Lemma N22c.', 'the largest |N′(D)| met is `ND` there (with B not heavy at 5: `ND_not5`), over all runs @@NDMAX@@, against the 23504 of Lemma N22c. (8204 would be 7692 + 512, the numbers of one level of 5 at (6,4,4,4,4) and of one level of 7 at (4,4,4,4,2,2,2), which are classes that the family `d22b` builds for D; it is the like of T20\'s 2178 = 2050 + 128. I have no proof that it is the largest, and I did not search for more.) For Lemma N22c: 7692 is met (`D5out`); 2240 and 4380 are not (the largest numbers met for the higher levels of 5 and for one level of 7 are `D5out_higher` and `D7out_level`; at the shape (4,3^6) the largest is in `D7out_nosingle` of the runs of the final program, if that family met it).'),
])
