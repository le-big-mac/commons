s = open('test_rules.py').read()
old = """    done[name] = done.get(name, 0) + 1
    if actual == bound and actual > 0: tight[name] = tight.get(name, 0) + 1"""
new = """    done[name] = done.get(name, 0) + 1
    if actual > 0: nonzero[name] = nonzero.get(name, 0) + 1
    if bound > 0 and actual / bound > ratio.get(name, 0): ratio[name] = actual / bound
    if actual == bound and actual > 0: tight[name] = tight.get(name, 0) + 1"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "fails = 0; done = {}; tight = {}"
new = "fails = 0; done = {}; tight = {}; nonzero = {}; ratio = {}"
assert s.count(old) == 1; s = s.replace(old, new)
old = """for name in sorted(done): print(f"  {name}: {done[name]} cases, bound met with equality (and not 0) in {tight.get(name, 0)}")"""
new = """for name in sorted(done): print(f"  {name}: {done[name]} cases, count not 0 in {nonzero.get(name, 0)}, largest count/bound {ratio.get(name, 0):.3f}, bound met with equality (and not 0) in {tight.get(name, 0)}")"""
assert s.count(old) == 1; s = s.replace(old, new)
open('test_rules.py', 'w').write(s); print("ok")
