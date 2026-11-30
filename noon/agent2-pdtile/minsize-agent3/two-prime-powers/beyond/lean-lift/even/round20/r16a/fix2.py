s = open('tables20.py').read()
for old, new in [("10: 8v or -6v (10)", "10: 8v or -6v (11, R10's Fact O)"), ("9: 126, 10: 10}", "9: 126, 10: 11}"), ("assert max(v[0] for v in k11.values()) == 20 and", "assert max(v[0] for v in k11.values()) == 22 and"),
                 ("assert max(128, 20 + 6) == 128", "assert max(128, 22 + 6) == 128")]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open('tables20.py', 'w').write(s)
