"""one-off: shorter blocks in sumtests.py (which 'max' lines are shown)"""
u = open('sumtests.py').read()
old = "t += summarize('families of twenty-two elements, every clause (chk22)', 'fam-*.out')"
new = "t += summarize('families of twenty-two elements, every clause (chk22)', 'fam-*.out', [\"'out0')\", \"'S')\", \"'XW')\", \"('Z',\", \"'trade')\", \"'n')\", \"'Np')\", \"'ExcA')\", \"'ExcA2')\"])"
assert u.count(old) == 1; u = u.replace(old, new)
old = "summarize('twenty elements (Fact E20+, Lemmas U20, V20)', 'u20-[0-9]*.out')"
new = "summarize('twenty elements, random and aligned deals (Fact E20+, Lemmas U20, V20)', 'u20-[0-9]*.out', ['Exc', 'Np', \"('Np', (5, 4, 4, 4, 3))\", \"('Np', (6, 4, 4, 3, 3))\"], plain=True)\nsummarize('twenty elements around the named multisets', 'u20-p*.out', ['Exc', 'Np'], plain=True)"
assert u.count(old) == 1; u = u.replace(old, new)
old = "def summarize(name, pattern, keys=None):"
new = "def summarize(name, pattern, keys=None, plain=False):"
assert u.count(old) == 1; u = u.replace(old, new)
old = "        if keys is None or any(s in k for s in keys):"
new = "        if plain and k not in keys: continue\n        if keys is None or any(s in k for s in keys):"
assert u.count(old) == 1; u = u.replace(old, new)
old = "for f in ('float22-record.out', 'u20-named.out', 'tab18.out', 'tool1.out', 'rec22.out'):"
new = "for f in ('rec22.out', 'float22-record.out', 'named18.out', 'u20-named.out', 'v20named.out', 'tab18.out', 'tool1.out'):"
assert u.count(old) == 1; u = u.replace(old, new)
open('sumtests.py', 'w').write(u)
print('sumtests patched')
