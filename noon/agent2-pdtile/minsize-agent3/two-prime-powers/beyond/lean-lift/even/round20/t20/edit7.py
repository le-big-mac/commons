p = 'part3.md'; s = open(p).read()
old = "@@OUT:test_n20-3.short2:400@@\n"
new = """@@OUT:test_n20-3.short2:400@@

A fourth run, climbs only (each multiset counted is the end of a climb of 25 steps for |N′| among the multisets that are not one heavy group; the starts widened by the structures of `mid5` after the three runs above):

@@OUT:test_n20-4.short2:400@@
"""
assert old in s; open(p, 'w').write(s.replace(old, new)); print('part 3: fourth run inserted')
