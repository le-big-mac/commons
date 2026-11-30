"""one-off edit of mkpart3.py: shorter blocks for test_e20.py, named20.py; the lines of rows16.py are dropped (they stand in the list of programs)."""
p = 'mkpart3.py'; s = open(p).read()
a = s.index("print()\nimport os\n"); s = s[:a] + '''print()
import os
if os.path.exists('test_n10.out'):
    print('**`test_n10.py`** (the counts for an odd number of elements at powers of 7 that Lemma E20 uses, from the definition; its lines):')
    for line in open('test_n10.out'):
        if line.strip() and not line.startswith('seconds'): print('- ' + line.strip())
    print()
if os.path.exists('named20.out'):
    recs = []; cur = None
    for line in open('named20.out'):
        if line[:1] != ' ' and line.strip(): cur = [line.strip().split(' [')[0]]; recs.append(cur)
        elif line.startswith('   pieces:'): cur.append(line.strip())
        elif line.startswith('   S inside'): cur.append(line.strip())
    assert len(recs) == 3 and len(set(tuple(r[1:]) for r in recs)) == 1, recs
    print('**`named20.py`** (every piece asserted): %s; the three have the same numbers: %s; %s.' % ('; '.join(r[0] for r in recs), recs[0][1][:330], recs[0][2]))
    print()
'''
old = """    for line in txt.splitlines():
        mm = re.match(r"^largest (.*?): (\\d+) at (.*)$", line)
        if mm: print('- largest %s: %s' % (mm.group(1), mm.group(2)))
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, """    print('Largest values (E = all of E(B); E7 = bad at a power of 7; EX = the rest): ' + '; '.join('%s: %s' % (mm.group(1), mm.group(2)) for mm in (re.match(r"^largest (.*?): (\\d+) at (.*)$", line) for line in txt.splitlines()) if mm) + '.')
""")
open(p, 'w').write(s); print('mkpart3.py edited')
