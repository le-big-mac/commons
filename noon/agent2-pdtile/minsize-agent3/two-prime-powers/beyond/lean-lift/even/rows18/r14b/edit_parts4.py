t = open('part2.md').read()
a = "(the third pairing would make the slice of P zero)"
b = "(for each of the two cases π(p) = κ(q), π(p) = −κ(q) Fact Q leaves two pairings, and one of them, y^p = y^(p′), would make the slice of P zero)"
assert a in t; t = t.replace(a, b, 1)
open('part2.md', 'w').write(t); print('ok')
