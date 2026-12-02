"""one-off: part1.md, Lemma N24 (f): the moduli of the searches as they ran"""
s = open('part1.md').read()
old = "- (f) *Searches.* Part 3 (5): nothing above 30928 was met, among pairs or single elements, on moduli with 25, 49, 121, 13."
new = "- (f) *Searches.* Part 3 (5): the six searches, which moved single elements on the moduli 13475 = 25·49·11, 2695 = 5·49·11, 1925 = 25·7·11, 5005 and 1001, met nothing above 30928 (the largest value by a search is 30928, the value of the starts with the record's structures; the multiset is in the first line of part 3 (5)); no multiset of the tests has more."
assert s.count(old) == 1; open('part1.md', 'w').write(s.replace(old, new)); print('ok')
