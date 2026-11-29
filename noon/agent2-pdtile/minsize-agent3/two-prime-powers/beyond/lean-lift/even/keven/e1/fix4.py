s = open('result.md').read()
old = "**6b. Proposition C (elements prime to 3 in one class only; this is shape (1c)).**"
assert s.count(old) == 1
s = s.replace(old, "**6b. Proposition C (elements prime to 3 in one class only: the form that shape (1c) takes after division).**")
old = "`add_c.py`, `fix3.py` (one-off scripts"
assert s.count(old) == 1
s = s.replace(old, "`add_c.py`, `fix3.py`, `fix4.py` (one-off scripts")
open('result.md', 'w').write(s)
