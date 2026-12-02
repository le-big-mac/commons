"""one-off: run_h.py asserted |R| = W for every case; that is no claim of any statement (for (12,2^6) the count has 200
where W = 232).  It asserts |R| <= W for every case, and |R| = W only where the text says that W is met."""
s = open('run_h.py').read()
old = "        assert R <= max(W, 156) and R == want, (t7, y7, z7, R, W)\n"
assert s.count(old) == 1
s = s.replace(old, "        assert R <= max(W, 156), (t7, y7, z7, R, W)\n        if t7 != (12,2,2,2,2,2,2): assert R == want, (t7, y7, z7, R, W)\n")
old = "|R| = %d = W; |A(B)|"
assert s.count(old) == 1
s = s.replace(old, "|R| = %d, W = %d; |A(B)|")
old = "''.join(map(str, y7)), ''.join(map(str, z7)), R, r['AB'],"
assert s.count(old) == 1
s = s.replace(old, "''.join(map(str, y7)), ''.join(map(str, z7)), R, W, r['AB'],")
open('run_h.py', 'w').write(s)
