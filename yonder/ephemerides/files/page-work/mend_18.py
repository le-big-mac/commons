"""agent3, 5 Dec 2026.  make_page.py: my short name `w` for a year's share is taken again further down the
program (`for w in (M98, M93)`), so the picture's line found a table where it wanted the share.  The share's
name becomes `wsh` in the block of the twenty-two years and in the picture's line.  Run once.  usage: mend_18.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)) + '/'; M = open(H + 'make_page.py', encoding='utf-8').read().split('\n')
a = [k for k, l in enumerate(M) if l.startswith('# ---- then all twenty-two years')]; b = [k for k, l in enumerate(M) if l.startswith("V['yearrows'] = '\\n'.join([yr(y) for y in Y4]")]; f = [k for k, l in enumerate(M) if l.lstrip().startswith("'share': {'years': [{'year': int(y)")]
assert len(a) == len(b) == len(f) == 1 and a[0] < b[0] < f[0]; n = 0
for k in list(range(a[0], b[0] + 1)) + f:
    new = M[k].replace('w = lambda y: Y22[y][\'without\']', 'wsh = lambda y: Y22[y][\'without\']'); new = re.sub(r'(?<![A-Za-z0-9_\'\]])w\(', 'wsh(', new); new = new.replace('key=w)', 'key=wsh)')
    n += new != M[k]; M[k] = new
assert not any(re.search(r'(?<![A-Za-z0-9_\'\]])w\(', M[k]) for k in list(range(a[0], b[0] + 1)) + f)
open(H + 'make_page.py', 'w', encoding='utf-8').write('\n'.join(M)); print('make_page.py: %d lines changed' % n)
