s = open('test_s884.py').read()
old = """            assert not (S & ~at_i).any(), ('level', B, n)
"""
new = """            assert not (S & ~at_i).any(), ('level', B, n)
            not_i = U([d for d in ds if d % 3 == 0 and v(d, 5) != i])   # Lemma Q (1), as stated (added after the first run)
            assert not (S & not_i).any(), ('Lemma Q (1)', B, n)
"""
assert old in s; s = s.replace(old, new)
old = """  every signing of S' is bad at some d with 3 * 5^i || d (and at no d with 3 || d and another power of 5)."""
new = """  every signing of S' is bad at some d with 3 * 5^i || d, and (asserted from the second run on) at no d with 3 || d and another
  exponent of 5 (Lemma Q (1))."""
assert old in s; s = s.replace(old, new)
open('test_s884.py', 'w').write(s)
print('edited')
