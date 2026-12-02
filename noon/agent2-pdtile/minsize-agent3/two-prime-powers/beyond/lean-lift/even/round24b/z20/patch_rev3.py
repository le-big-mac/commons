"""one-off edit of rev/s_part0.md: one sentence on the three counts for twenty-four elements said more than they show."""
p = 'rev/s_part0.md'; s = open(p, encoding='utf-8').read()
old = "show the eight signings costing 376 or more in S and N′(B) there; they bound nothing"
new = "give totals 376 or more below the record: there the eight signings cost more in S and N′(B) than they bring; the counts bound nothing"
assert s.count(old) == 1; open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched')
