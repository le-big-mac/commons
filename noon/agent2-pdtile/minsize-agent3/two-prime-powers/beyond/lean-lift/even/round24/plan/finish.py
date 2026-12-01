"""Plan for twenty-four elements: one more replacement in plan24.src.md and the time mark in maketables.py.
usage: finish.py"""
s = open('plan24.src.md').read()
old = "was made by an inline command with the system interpreter, not through `cap2g.sh`; it computed nothing, and the three outputs that showed the wrong lines were made again."
new = "was made by an inline command with the system interpreter, not through `cap2g.sh`, and so was one empty inline command later; they computed nothing, and the three outputs that showed the wrong lines were made again."
assert s.count(old) == 1
open('plan24.src.md', 'w').write(s.replace(old, new))
m = open('maketables.py').read()
old = "open('plan24.md', 'w').write(src.replace('@@TABLE1@@', table1).replace('@@TABLE2@@', table2))"
new = "import time\nassert src.count('@@NOW@@') == 1\nopen('plan24.md', 'w').write(src.replace('@@TABLE1@@', table1).replace('@@TABLE2@@', table2).replace('@@NOW@@', time.strftime('%H:%M', time.gmtime())))"
assert m.count(old) == 1
open('maketables.py', 'w').write(m.replace(old, new))
print('done')
