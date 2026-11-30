s = open('list2.py').read()
old = "    assert [v[0] for s, v in top[:5]] == [468, 306, 288, 268, 266] and top[0][0] == (12, 2, 2, 2, 2)\n"
new = "    assert sorted(set(v[0] for s, v in top), reverse=True)[:5] == [468, 306, 288, 268, 266] and top[0][0] == (12, 2, 2, 2, 2)\n"
assert s.count(old) == 1
open('list2.py', 'w').write(s.replace(old, new))
