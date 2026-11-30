"""one-off: assemble.py fills @@TESTC@@"""
s = open('assemble.py').read()
a = "    if '@@SRCH133@@' in s:"
b = "    if '@@TESTC@@' in s: s = s.replace('@@TESTC@@', many('test-o21c-*.out'))\n" + a
assert s.count(a) == 1; s = s.replace(a, b)
a = "glob.glob('test-o21b-*.out') + glob.glob('srch133-*.out')"
b = "glob.glob('test-o21b-*.out') + glob.glob('test-o21c-*.out') + glob.glob('srch133-*.out')"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
