s = open('fix3.py').read()
assert s.count('b = p1.index("*Corollary 4.*")') == 1 and s.count('a = p1.index("*Corollary 4.*")') == 1
s = s.replace('b = p1.index("*Corollary 4.*")', 'b = p1.index("*Corollary 4.* (i) and the table")').replace('a = p1.index("*Corollary 4.*")', 'a = p1.index("*Corollary 4.* (i) and the table")')
open('fix3.py', 'w').write(s); print("ok")
