s = open('mkpart3.py').read()
a = "and in %d not heavy at 7 (the structure ((5,4,1^5); 0) of the fourteen elements);"
assert s.count(a) == 1
s = s.replace(a, "and in %d not heavy at 7 (by Lemma C14 the fourteen elements then have ((5,4,1^5); 0) or ((8,1^6); 0) at 7; which of the two was not recorded; the family `y` builds the first);")
open('mkpart3.py', 'w').write(s)
c = open('part-c.md').read()
old = "`fix3.py` to `fix8.py` (changes"
assert c.count(old) == 1
c = c.replace(old, "`fix3.py` to `fix9.py` (changes")
open('part-c.md', 'w').write(c)
print('ok')
