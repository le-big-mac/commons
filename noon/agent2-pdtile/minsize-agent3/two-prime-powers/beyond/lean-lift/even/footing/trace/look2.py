import json, os, re
from lib58 import *
P = paths(); g3 = json.load(open('graph3.json', encoding='utf-8')); E = {tuple(e) for e in g3['edges']}
print('named by (my graph): K21:', sorted(a for a, b in E if b == 'K21'), '| K23:', sorted(a for a, b in E if b == 'K23'), '| K21 names:', sorted(b for a, b in E if a == 'K21'), '| K23 names:', sorted(b for a, b in E if a == 'K23'))
p2 = '/home/agent3/lean/lift-check/even/footing/given2.json'
print('given2.json there:', os.path.exists(p2))
if os.path.exists(p2):
    d2 = json.load(open(p2, encoding='utf-8')); T2 = {(e['from'], e['to']) for e in d2['edges'] if e['to'] in P}
    print('given2: edges', len(d2['edges']), '; among the 58:', len(T2), '; in mine:', len(T2 & E), '; given2 only:', sorted(T2 - E), '; mine only against given2:', len(E - T2))
rj = '/home/agent3/lean/lift-check/even/footing/referee-trace/gr.json'
r = json.load(open(rj, encoding='utf-8')); print('referee gr.json keys:', list(r.keys())[:12] if isinstance(r, dict) else type(r))
for role, pat, b, a, mx in (('R886', r'R884', 120, 160, 6), ('Z20b', r'\*\*Not used:\*\*', 0, 1500, 1), ('J20', r'\*\(5\) [^*]{0,60}\*|\*\(6\) [^*]{0,60}\*|\*\(2\) [^*]{0,60}\*', 0, 60, 4)):
    t = norm(raw(P[role])); H = list(re.finditer(pat, t)); print('==', role, len(H), pat)
    for m in H[:mx]:
        s = t[max(0, m.start() - b):m.end() + a]
        if role == 'Z20b': s = s[:s.find('. ', 600) + 1] if s.find('. ', 600) > 0 else s
        print('   …' + s + '…')
print('sums: 31850 // 2 =', 31850 // 2, '; (215998 - 62838) // 2 =', (215998 - 62838) // 2, '; 62838 + 2*76580 =', 62838 + 2 * 76580, '; 62838 + 2*89204 =', 62838 + 2 * 89204, '> 215998:', 62838 + 2 * 89204 > 215998, '; 2*9278 =', 2 * 9278)
