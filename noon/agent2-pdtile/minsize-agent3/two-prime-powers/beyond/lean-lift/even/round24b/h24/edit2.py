s = open('tabh24.py').read()
# make the table importable: no printing when imported
a = 'M = 24\n'
b = 'M = 24\nQUIET = __name__ != "__main__"\ndef say(*x):\n    if not QUIET: print(*x)\n'
assert s.count(a) == 1; s = s.replace(a, b)
n = s.count('\nprint(') + s.count('    print(')
s = s.replace('\nprint(', '\nsay(').replace('    print(', '    say(')
assert 'print(' not in s.replace('if not QUIET: print(*x)', ''), 'a print is left'
# keep the numbers of each structure for the tests
a = "    kinds[c] += 1; case[(full, lam, g)] = c\n"
b = "    kinds[c] += 1; case[(full, lam, g)] = c\n    INFO[(full, lam, g)] = dict(case=c, P=P, bound=bound, X=(X if c in ('E+', 'M') else (16 if c == 'O24' else None)), T=(T if c == 'E+' else 0))\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "case = {}; best = defaultdict(list)\n"
b = "case = {}; best = defaultdict(list); INFO = {}\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
print('prints replaced:', n)
