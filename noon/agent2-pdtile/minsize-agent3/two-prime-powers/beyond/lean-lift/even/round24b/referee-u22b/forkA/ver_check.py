# are the kept versions "the version before + the patches"?  every line that is new in version k (against k-1) is looked up in the
# text of the patch scripts (read as text, not run), after undoing the escapes \' and \\ of their string literals
import os, difflib
U = '/home/agent3/lean/lift-check/even/round24b/u22'
rd = lambda f: open(os.path.join(U, f)).read()
def unesc(s): return s.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\')
pat = {2: ['patch1.py'], 3: ['patch2.py', 'patch2b2.py', 'patch2c.py', 'patch2d.py'], 4: ['patch5.py', 'patch6.py', 'patch6b.py']}
for k in (2, 3, 4):
    a = rd('exc22.v%d.py' % (k - 1)).split('\n'); b = rd('exc22.v%d.py' % k).split('\n')
    ptxt = unesc(''.join(rd(p) for p in pat[k]))
    added = [l[2:] for l in difflib.ndiff(a, b) if l.startswith('+ ')]; removed = [l[2:] for l in difflib.ndiff(a, b) if l.startswith('- ')]
    miss = [l for l in added if l.strip() and l.strip() not in ptxt]
    # a changed line may be made by a replacement of a part of it: look for a long piece of it
    miss2 = []
    for l in miss:
        s = l.strip(); ok = any(s[i:i + 40] in ptxt for i in range(0, max(1, len(s) - 40), 10))
        if not ok: miss2.append(l)
    print('v%d against v%d: lines added %d, removed %d; added lines not found whole in %s: %d; of them with no piece of forty characters in the patches: %d' % (
        k, k - 1, len(added), len(removed), '+'.join(pat[k]), len(miss), len(miss2)))
    for l in miss2: print('    NOT IN THE PATCHES:', l[:200])
