s = open('test18.py').read()
old = """        sw = [rnd.random() < 0.5 for _ in qs]
"""
new = """        sw = [rnd.random() < 0.5 for _ in qs]
        if m3 == 5005 and rnd.random() < 0.7:
            sw = rnd.choice([[False, True, False, True], [False, True, True, False]])
        if m3 == 455 and rnd.random() < 0.7:
            sw = [False, True, True]
"""
assert s.count(old) == 1
open('test18.py', 'w').write(s.replace(old, new))
