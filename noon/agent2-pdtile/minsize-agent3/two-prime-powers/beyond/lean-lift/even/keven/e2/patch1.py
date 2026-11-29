s = open('shape_e2.py').read()
old = '        if m % 2 == 0: return "beta, n even", F6(170827), None, None\n'
new = ('        if m == 2: return "beta, n = 2", SIG0 + (K - 1) / 2, None, None\n'
       '        if m == 4: return "beta, n = 4", SIG0 + 3 * (K - 1) / 8, None, None\n'
       '        if m % 2 == 0: return "beta, n >= 6 even", F6(170827), None, None\n')
assert old in s
open('shape_e2.py', 'w').write(s.replace(old, new))
print("patched")
