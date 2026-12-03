# Which final texts of the round name T200, and in which sentences?  (Sentences with "T200", cut at sentence ends.)
import re, sys, os
B = '/home/agent3/lean/lift-check/even/below/'
roles = ['r', 'j', 't26', 'sa', 'sb', 'l1', 'n1', 'l2a', 'l2b', 'e']
want = sys.argv[1:] or roles
for role in roles:
    p = B + role + '/result.final.md'
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'\s+', ' ', t.replace('\\*', '*').replace('\\|', '|'))
    n = len(re.findall('T200', t))
    n2 = len(re.findall(r'below/t200', t))
    print('=== %s: "T200" in %d places, "below/t200" in %d; mtime %s' % (role, n, n2, __import__('time').strftime('%H:%M', __import__('time').gmtime(os.path.getmtime(p)))))
    if role not in want or n == 0:
        continue
    sents = re.split(r'(?<=[.;])\s+', t)
    k = 0
    for s in sents:
        if 'T200' in s and re.search(r'GIVEN|Given|given|takes?\b|taken|X\*|X°|NP°|I°|I\*|J3|tail|0\.5783|kpairs', s):
            k += 1
            print('  [%d] %s' % (k, s[:700] + (' …' if len(s) > 700 else '')))
