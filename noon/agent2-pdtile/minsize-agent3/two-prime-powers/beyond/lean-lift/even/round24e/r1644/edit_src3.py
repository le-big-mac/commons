"""one-off: three quotations made word for word (two bold marks of the sources; the map's "24 above")"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [('The map\'s "+24 with the crudest numbers" for (8,4,4,4,4)', 'The map\'s "24 above with the crudest numbers" for (8,4,4,4,4)')])
sub('result.src.2.md', [
 ('a multiset C_16 of sixteen elements has |Z(C_16)| ≤ 2208".', 'a multiset C_16 of sixteen elements has **|Z(C_16)| ≤ 2208**".'),
 ('"So |A(B)| ≤ 1680 + 252 + 76 + 6 + 2 = 2016 unless B is one of the four full groups of (A7)"', '"So |A(B)| ≤ 1680 + 252 + 76 + 6 + 2 = **2016** unless B is one of the four full groups of (A7)"'),
])
print('sources corrected (3)')
sub('result.src.1.md', [('the largest K(a) of each list is in the table of Statement 9. The set of (2)', 'the largest K(a) of each list is in part 3 (1). The set of (2)')])
print('sources corrected (3b)')
sub('result.src.1.md', [('The map\'s split of S′ into "the multiples of 5^i by the formula" and "the rest at divisors prime to 15" does not hold them; Lemma S (b) bounds them.',
  'The map\'s formula for "the signings of S′ outside N′(B) that are bad at a multiple of 5^i" counts the signings that are pure on both sides; these two kinds are bad at a multiple of 5^i and are not of that form (they are few in the counts, and they stand in placements where the formula has 0, so no number of the map is passed by them); Lemma S (b) is what bounds them.')])
print('sources corrected (3c)')
sub('result.src.1.md', [('@@NCOUNT@@ exact counts of multisets of twenty-four elements over all 16777216 signings (meeting', '@@NCOUNT@@ exact counts of multisets of twenty-four elements over all 16777216 signings (a few multisets stand in two runs; meeting')])
print('sources corrected (3d)')
