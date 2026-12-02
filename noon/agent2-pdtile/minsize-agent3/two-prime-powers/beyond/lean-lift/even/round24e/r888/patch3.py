"""Role R888.  Registers walk G (walk24g.py) in the assembly and in part 3 (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
a = open(D + 'assemble.py').read()
assert a.count("'ABCDEF'") == 3
a = a.replace("'ABCDEF'", "'ABCDEFG'")
old = "walks['D'][1] == walks['E'][1] == walks['F'][1] == 3190822"
new = "walks['D'][1] == walks['E'][1] == walks['F'][1] == 3190822 and walks['G'][1] == 3190830"
assert old in a; a = a.replace(old, new)
old = "met nothing above D0 from D0, and nothing above 3189390 from the map\\'s multiset.'"
new = "met nothing above D0 from D0, nothing above 3190830 from D0 with 11, and nothing above 3189390 from the map\\'s multiset.'"
assert old in a; a = a.replace(old, new)
old = "from D0 and from the map\\'s multiset met nothing above their starts (part 3 (7)).'"
new = "from D0, from D0 with 11 and from the map\\'s multiset met nothing above their starts (part 3 (7)).'"
assert old in a; a = a.replace(old, new)
open(D + 'assemble.py', 'w').write(a)
for name in ('part3.md', 'part3-short.md'):
    s = open(D + name).read()
    old = "@@GREP:^walk .: seed\\|nothing above\\|END above:walkF-2.out@@"
    if name == 'part3.md':
        assert old in s; s = s.replace(old, old + "\n@@GREP:^walk .: seed\\|nothing above\\|END above:walkG-2.out@@")
        o2 = "F (`walk24f.py`): D0 on Z_99225 = Z_(81·25·49), only the second digit of 7 of an element or of a pair moves."
        assert o2 in s; s = s.replace(o2, o2 + " G (`walk24g.py`): D0 with 11 on Z_155925; an element or a pair changes its residue modulo 25, modulo 7 or modulo 11.")
    else:
        o2 = "F: D0 on Z_99225 = Z_(81·25·49), only second digits of 7 move."
        assert o2 in s; s = s.replace(o2, o2 + " G (`walk24g.py`): D0 with 11 on Z_155925, an element or a pair changes its residue modulo 25, 7 or 11.")
    open(D + name, 'w').write(s)
print('patch3: done')
