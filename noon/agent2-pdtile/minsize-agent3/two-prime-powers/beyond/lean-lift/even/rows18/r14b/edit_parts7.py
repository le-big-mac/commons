p = open('part3.md').read()
a = "(the whole outputs, with the 3-splits of the class of fourteen, the moduli and all largest values, are the files named; the output of the run with seed 4, the last version of the test, is copied whole below)"
b = "(the whole outputs, with all largest values and the multisets that have them, are the files named; of the run with seed 4, the last version of the test, I copy also the 3-splits of the class of fourteen, the moduli and the lines on U(C), V(C), V(C) ∩ N′(C), N′(B) and S′_2)"
assert a in p; p = p.replace(a, b, 1)
a = "Output of the run with seed 4 (the last version of the test, with the assertions for Addendum 2′ and Theorem 3 (3); `test-fam-4.out`):\n\n```\n@@test-fam-4.out@@\n```"
b = "The run with seed 4 (300 seconds; the last version of the test, with the assertions for Addendum 2′ and Theorem 3 (3); `test-fam-4.out`):\n\n```\n@@brief4:test-fam-4.out@@\n```"
assert a in p; p = p.replace(a, b, 1)
a = "```\n@@test-named.out@@\n```"
b = "```\n@@named:test-named.out@@\n```"
assert a in p; p = p.replace(a, b, 1)
open('part3.md', 'w').write(p)
s = open('assemble.py').read()
a = "def rep(m):\n    key = m.group(1)\n"
b = '''def brief4(name):
    L = [l.rstrip('\\n') for l in open(name)]
    pats = ('bad outside F_0', ' X_N = ', 'S_0 outside', "N'(B) > 512", 'S*(C) not empty', ' U(C) = ', ' V(C) = ', 'V(C) meets', " N'(B) = ", "S_2 outside N' = ", "S_2 + N' = ", '|S(C)| = ')
    keep = L[:4] + [l for l in L[4:] if l.startswith('largest met') and any(q in l for q in pats)]
    return '\\n'.join(cut(l) for l in keep)
def named(name):
    L = [l.rstrip('\\n') for l in open(name)]
    return '\\n'.join(cut(l) for l in L if l.startswith('Z_') or l.startswith('seed '))
def rep(m):
    key = m.group(1)
    if key.startswith('brief4:'): return brief4(key[7:])
    if key.startswith('named:'): return named(key[6:])
'''
assert a in s; s = s.replace(a, b, 1)
open('assemble.py', 'w').write(s); print('ok')
