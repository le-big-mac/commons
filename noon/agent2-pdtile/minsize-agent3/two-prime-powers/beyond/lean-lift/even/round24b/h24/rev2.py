s = open('after1.py').read()
a = "def show(label, B, n, want=None, **exp):\n"
b = "COUNT = [0]\ndef show(label, B, n, want=None, **exp):\n    COUNT[0] += 1\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "print('all eleven multisets counted; every expected value asserted')\n"
b = "print('%d multisets counted; every expected value asserted' % COUNT[0])\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('after1.py', 'w').write(s)
