def rep(f, old, new):
    s = open(f, encoding='utf-8').read(); assert s.count(old) == 1, (f, old[:60]); open(f, 'w', encoding='utf-8').write(s.replace(old, new))
rep('part0.md', '**Read by my referee only:** what part 7 takes of its E6, and Corollary C as rewritten.',
    '**Read by my referee only:** what part 7 takes of its E6. (Corollary C as rewritten was read by my referee; the second referee looked at it for the three closings of the row: "The three closings are told rightly in part 0 and in Corollary C".)')
rep('part0.md', '(part 8, its last item: the two required ones and the offered ones)', '(part 8, its last item: the two required ones and all the offered ones but one)')
rep('part1.md', 'read since by my referee only: "Made otherwise, and right as it stands; two offered replacements (R-7, R-8)"; both are made).**',
    'read since by my referee: "Made otherwise, and right as it stands; two offered replacements (R-7, R-8)"; both are made; the second referee looked at it for the three closings of the row: "The three closings are told rightly in part 0 and in Corollary C").**')
rb = open('../report-referee-r884-by-r1244b.md', encoding='utf-8').read()
assert 'The three closings are told rightly in part 0 and in Corollary C' in rb
print('fixed; the quotation stands in the second referee\'s report')
