# even24_r.py: read only the table lines whose first cell is a first split "(a,b,c)"
s = open('even24_r.py', encoding='utf-8').read()
old = "    if not l.startswith('| ('): continue\n"
assert s.count(old) == 1
s = s.replace(old, "    if not re.match(r'^\\| \\(\\d+(,\\d+)*\\) \\|', l): continue\n")
open('even24_r.py', 'w', encoding='utf-8').write(s)
