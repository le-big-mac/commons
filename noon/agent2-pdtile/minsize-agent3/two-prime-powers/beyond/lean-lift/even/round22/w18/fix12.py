s = open('edit8.py', encoding='utf-8').read()
old = "As it stands after the last replacements it has been read by nobody.)"
assert s.count(old) == 1
s = s.replace(old, "As it stands after the last replacements it has been read by no referee.)")
open('edit8.py', 'w', encoding='utf-8').write(s)
