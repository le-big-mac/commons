"""N22: two touch-ups of part 0."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part0.md', [
 ("which are bad at a power of 11 when every class of B modulo that power has two elements (one full group (2^11)), or when B is two full groups (1^11), (1^11) at a level of 11**",
  "which are bad at a power of 11 when B is one full group (2^11) at a level of 11 (on a modulus with 11 and not 121: every class modulo 11 has two elements), or two full groups (1^11), (1^11) at a level of 11**"),
 ("the form met in the first split (21, 1, 1) of twenty-three elements in the setting M: at most 3898).", "the form met in the first split (21, 1, 1) of twenty-three elements in the setting M: at most 3898; 3848 is met)."),
])
print('part 0 touched up')
