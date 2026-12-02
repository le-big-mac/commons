"""one-off: "Tool 1 for the prime 7" is named as what it is: T18's Tool 1 is stated for the powers of 5; for 7 it is the
count from (F1) with x = 1, which N24's "Given" has "in the form of N22's paragraph" """
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
    for old, new in pairs: s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [('T18\'s Tool 1 for the prime 7; and, for the one list (8,6,2^5) at 7,',
                         '(F1) with x = 1 for the prime 7, with the count of one level that follows from it (T18\'s Tool 1 is stated for the powers of 5; N24\'s "Given" has it "for the primes 7 and 11 in the form of N22\'s paragraph", which I did not open: the count is formed again by my program); and, for the one list (8,6,2^5) at 7,')])
sub('result.src.2.md', [('and Tool 1\'s count for the prime 7 bounds their number outside F_0 by the number of the structure of level l.',
                         'so their number outside F_0 is at most the number of the structure of level l (the sum, over the common sums of the full groups that do not add up to 0, of the products of the binomial coefficients, times Z of the number of the other elements: Tool 1\'s count, for the prime 7).')])
print('ok')
