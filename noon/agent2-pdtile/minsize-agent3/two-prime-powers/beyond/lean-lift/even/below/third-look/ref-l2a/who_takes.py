# which final texts of the round name text a (stems, line breaks taken out)
import re
B = '/home/agent3/lean/lift-check/even/below/'
for role in ['r', 'j', 't26', 'sa', 'sb', 'l1', 'n1', 't200', 'l2b', 'e']:
    t = re.sub(r'\s+', ' ', open(B + role + '/result.final.md', encoding='utf-8').read())
    out = []
    for stem in ['l2a', 'author a', 'Theorem L', 'Statement L', '(L2)', 'role L2', 'text a']:
        c = len(re.findall(re.escape(stem) + r'(?![a-z])', t))
        if c: out.append('%s: %d' % (stem, c))
    print(role, '|', '; '.join(out))
    if role in ('j', 'sa', 'l1', 'n1', 't200', 'r', 't26', 'sb'):
        for stem in ['l2a', 'author a', 'Theorem L', 'Statement L', '(L2)', 'role L2', 'text a']:
            for m in re.finditer(re.escape(stem) + r'(?![a-z])', t):
                print('      …%s[[%s]]%s…' % (t[max(0, m.start() - 110):m.start()], stem, t[m.end():m.end() + 110]))
