s = open('h24lib.py').read()
a = "    assert NP <= 17440, ('THEOREM', B, n, NP)\n"
b = "    assert NP <= 17440, ('THEOREM', B, n, NP)\n    if n % 11: assert NP <= 17432, ('Statement 6 (e), prime to 11', B, n, NP)\n    if n % 7: assert NP <= 15392, ('Statement 6 (e), prime to 7', B, n, NP)\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('h24lib.py', 'w').write(s)
print('edit 20 made')
