p = open('plan-below.md').read()
old = "exact values up to 24, the recursion's own bounds beyond):"
new = "exact values up to 24, the recursion's own bounds beyond; every even m up to 200 is in `run-best-noD-200.out`, `run-best-200.out`, `run-crudeD-200.out`, up to 120 in `run-textD-120.out`, each with its largest row and the row's four terms):"
assert p.count(old) == 1
open('plan-below.md', 'w').write(p.replace(old, new)); print("ok")
