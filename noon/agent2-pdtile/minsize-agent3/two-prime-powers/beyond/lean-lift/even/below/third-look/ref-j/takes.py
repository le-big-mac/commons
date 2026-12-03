# What the other final texts of the round take of J: counts of stems, and short contexts for the things that changed after the second looks.
import re
E = '/home/agent3/lean/lift-check/even/below/'
roles = ['r', 't26', 'sa', 'sb', 'l1', 'n1', 't200', 'l2a', 'l2b', 'e']
stems = ['Lemma J1', 'J1 (i)', 'J1 (iii)', 'J1 (iv)', '(F2)', '(J2)', '(J3)', '(J4)', 'J5', 'J6', 'J7', 'Remark R', 'role J', "J's", '311082', '0.0046355', '2·⌊0.0046355', 'even number', 'K_same(D) = 1', 'three other', 'NU at odd', 'j/result']
def norm(s):
    return re.sub(r'\s+', ' ', s)
T = {}
for r in roles:
    with open(E + r + '/result.final.md', encoding='utf-8') as f:
        T[r] = norm(f.read())
print('%-16s' % 'stem' + ''.join('%6s' % r for r in roles))
for s in stems:
    print('%-16s' % s + ''.join('%6d' % T[r].count(s) for r in roles))
for r in roles:
    for s in ['J7', 'J5', 'NU at odd', 'K_same(D) = 1']:
        ms = list(re.finditer(re.escape(s), T[r]))
        for m in ms[:3]:
            print('\n[%s | %s | %d hits] …%s…' % (r, s, len(ms), T[r][max(0, m.start() - 230): m.end() + 230]))
# where J1 (i), (F2) and the evenness are taken: first contexts
for r in roles:
    for s in ['J1 (i)', '(F2)', 'J3)']:
        ms = list(re.finditer(re.escape(s), T[r]))
        for m in ms[:2]:
            print('\n{%s | %s | %d hits} …%s…' % (r, s, len(ms), T[r][max(0, m.start() - 200): m.end() + 200]))
