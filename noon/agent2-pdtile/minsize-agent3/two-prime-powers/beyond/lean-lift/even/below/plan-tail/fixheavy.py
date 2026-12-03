# fixheavy.py : heavy.py printed nothing until its end; print each line at once.  Also at most five iterations.
p = 'heavy.py'
s = open(p).read()
assert s.count("import sys, pickle\n") == 1
s = s.replace("import sys, pickle\n", "import sys, pickle, functools\nprint = functools.partial(print, flush=True)\n", 1)
assert s.count("for it in range(8):") == 1
s = s.replace("for it in range(8):", "for it in range(5):")
open(p, 'w').write(s)
print('RESULT heavy.py prints at once')
