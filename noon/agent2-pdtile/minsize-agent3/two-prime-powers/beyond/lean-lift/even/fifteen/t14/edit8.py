D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p3.md'; s = open(p).read()
a = "**Lemma N14 structure by structure**"
b = """**Lemma R14 on multisets with two live levels** (`test_r14.py`: the classes at the first level of 5 (of 7) all occupied and one class spread again at the second level; asserted: no signing, sum 0 included, is bad at a divisor prime to 3 whose level is live above another live level; the line says how many multisets had two live levels, so (i) is tested on those, and (ii), for 7, on next to nothing):
@@R14@@

**Lemma N14 structure by structure**"""
assert a in s; open(p, 'w').write(s.replace(a, b, 1))
p = D + 'parts/p4567.md'; s = open(p).read()
a = "`test_cross.py`, `test12prime.py`, the edit scripts `edit1.py` to `edit7.py`,"; b = "`test_cross.py`, `test12prime.py`, `test_r14.py`, the edit scripts `edit1.py` to `edit8.py`,"
assert a in s; open(p, 'w').write(s.replace(a, b))
a = D + 'assemble.py'; t = open(a).read()
old = "     '@@CROSS@@': code(cross),"; new = "     '@@R14@@': code(pick('test-r14.out', None, 900)), '@@CROSS@@': code(cross),"
assert old in t; t = t.replace(old, new)
old = "'test-twelve-prime.out', 'test-cross-81.out'"; new = "'test-twelve-prime.out', 'test-r14.out', 'test-cross-81.out'"
assert old in t; t = t.replace(old, new)
open(a, 'w').write(t); print('edited')
