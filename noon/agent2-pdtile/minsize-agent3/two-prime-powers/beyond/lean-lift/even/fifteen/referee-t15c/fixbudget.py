p = 'climb15.py'; s = open(p).read()
old = "    budget = 25 if mode == 'big' else 60; stale = 0\n"
new = "    budget = int(sys.argv[4]) if len(sys.argv) > 4 else (25 if mode == 'big' else 60); stale = 0\n"
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
