# edit19.py : the line of times tells both revisions (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
a = "and put together again at @@T_NOW@@."
b = ("and put together again at @@T_SECOND@@ (the stamp of `result.as-at-second-look.md`). The last replacements after the second looks: "
     "from @@T_REV2@@ (the stamp of the first file of that step) and put together at @@T_NOW@@.")
assert s.count(a) == 1
s = s.replace(a, b).replace("`edit16.py` to `edit18.py`,", "`edit16.py` to `edit19.py`,")
open(p, 'w', encoding='utf-8').write(s)
q = 'asmadd26.py'
t = open(q, encoding='utf-8').read()
old = "    for k, f in (('T_RET', 'result.as-returned.md'), ('T_REV', 'edit10.py')):"
new = "    for k, f in (('T_RET', 'result.as-returned.md'), ('T_REV', 'edit10.py'), ('T_SECOND', 'result.as-at-second-look.md'), ('T_REV2', 'formd26.py')):"
assert t.count(old) == 1
open(q, 'w', encoding='utf-8').write(t.replace(old, new))
print('edited')
