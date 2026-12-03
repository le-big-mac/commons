# edit15.py : the list of statement (II) carries the name X_II (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
old = "has at most X_II(m) bad signings, where\n\n@@XLIST@@;\n\nand X_II(m)²·m < 4^m"
new = "has at most X_II(m) bad signings, where\n\n@@XLIST_II@@;\n\nand X_II(m)²·m < 4^m"
assert s.count(old) == 1
s = s.replace(old, new)
s = s.replace("`edit10.py` to `edit14.py` (the pieces and scripts of the revision)", "`edit10.py` to `edit15.py` (the pieces and scripts of the revision)")
open(p, 'w', encoding='utf-8').write(s)
print('edited')
