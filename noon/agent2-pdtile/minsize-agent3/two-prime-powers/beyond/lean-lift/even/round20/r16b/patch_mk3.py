"""one-off edit of mkpart3.py after the report: the wording on the hypotheses, and the lines of ax.py, z1001.py, rec2.py."""
p = 'mkpart3.py'; s = open(p).read()
old = "failures of asserted clauses: %s; failures of the hypotheses: %s.**' % (tot, dict(fa) or 'none', dict(hy) or 'none'))"
assert s.count(old) == 1
s = s.replace(old, "failures of asserted clauses: %s; failures of the hypotheses as each round had them ((HU) and its consequences in rounds two to six, (HS) in the seventh): %s. (HU) and the injectivity DO fail, on multisets that rounds two to six never built: see below.**' % (tot, dict(fa) or 'none', dict(hy) or 'none'))")
s += '''
for f, head in (('ax.out', '**`ax.py`** (after the report: R16a's A_X and B_X, counted by my programs; its lines):'), ('z1001.out', "**`z1001.py`** (after the report: the referee's multiset with the kinds 11 and 13 together; its lines):"), ('rec2.out', "**`rec2.py`** (after the report: Remark R20' (2+) on the three records; its lines):")):
    if os.path.exists(f):
        print(head)
        for line in open(f):
            if line.strip(): print('- ' + line.strip()[:420])
        print()
'''
open(p, 'w').write(s); print('mkpart3.py edited after the report')
