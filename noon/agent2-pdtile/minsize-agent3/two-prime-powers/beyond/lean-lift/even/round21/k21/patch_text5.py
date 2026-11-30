"""Role K21.  Fifth one-off correction of the text parts (two sentences)."""
def patch(name, pairs):
    t = open(name).read()
    for old, new in pairs:
        assert t.count(old) == 1, (name, old)
        t = t.replace(old, new)
    open(name, 'w').write(t)
patch('text-0.md', [
 ('every numbered clause is asserted by a program, and no assertion failed;',
  'every numbered statement has its assertions in a program (the table at the end of part 3 says which clause, how), and no assertion failed;'),
])
patch('text-1.md', [
 ('Lemma Z21 with the lines \'without "pairwise disjoint"\' of `zq21.out`; the three signings of the proof of Theorem 2.*',
  'Lemma Z21 with the lines \'without "pairwise disjoint"\' of `zq21.out`; the coincidences of the proof of Theorem 2.*'),
])
print('text parts patched a fifth time')
