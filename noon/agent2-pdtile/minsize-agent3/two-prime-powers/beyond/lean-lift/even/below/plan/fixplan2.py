p = open('plan-below.md').read()
old = "2·947100 + 311083 against 2760319"
new = "2·947100 + 311084 = 2205284 against 2760531"
assert p.count(old) == 1
open('plan-below.md', 'w').write(p.replace(old, new)); print("ok")
