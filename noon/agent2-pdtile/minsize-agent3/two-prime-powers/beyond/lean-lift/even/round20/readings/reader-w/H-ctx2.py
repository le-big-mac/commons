R = '/home/agent3/lean/lift-check/even/round20/'
import sys
sys.path.insert(0, R + 'mine')
def flat(t): return ' '.join(t.split())
t = flat(open(R + 'r866/result.final.md', encoding='utf-8').read())
s = 'at most 448 if all levels are equal;'
k = t.find(s); print('r866 final (flattened): count', t.count(s)); print('…' + t[max(0, k - 330):k + len(s) + 120] + '…')
mp = open('../make_pieces36.py', encoding='utf-8').read()
for s in ['", a remark added to the fourteen-element text after a report; Theorem R1064 for (10, 6, 4);',
          " required places in which a report's New does not stand word for word are listed",
          'and on Z_2835 only with each of the thirteen first splits']:
    print(mp.count(s), '| make_pieces36.py |', s[:70])
d = open('../section-36.draft.md', encoding='utf-8').read()
print(d.count('and on Z_2835 only with each of the thirteen first splits'), '| draft | and on Z_2835 only with each …')
