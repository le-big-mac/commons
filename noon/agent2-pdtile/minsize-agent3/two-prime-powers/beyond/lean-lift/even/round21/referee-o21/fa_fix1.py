p = "fa_test.py"
s = open(p).read()
old = "('shape', (2, 2, 1, 1, 1, 1, 1)), ('shape', (2, 1, 1, 1, 1, 1, 1, 1)[:7] + (1,)), 'full', 'rand'])"
new = "('shape', (2, 2, 1, 1, 1, 1, 1)), ('shape', (8, 1)), 'full', 'rand'])"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w").write(s)
print("replaced one place")
