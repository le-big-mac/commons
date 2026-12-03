# Referee ta, second look, run 5: (I) with a rule switched off; T24's os(15), os(17) in (I); part 0 table, the columns of (II);
# sentences of the text as returned that no longer stand in the revised text.
import sys, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *
from rtab2 import run_I, Ucache

EV = list(range(26, 39, 2))
S0, R0 = run_I(18, 38)
for name, opt in (('without (R6")', {'R6pp': False}), ('without rule D', {'D': False}), ("without (R4')", {'R4p': False}), ('without Remark O7', {'O7': False})):
    S, R = run_I(18, 38, opt=opt)
    print('(I)', name, ': shares', [fmt5(share_up(R[m]['X'], m)) for m in EV], 'fail', [m for m in EV if not closes(R[m]['X'], m)],
          '; X changed at', [m for m in EV if R[m]['X'] != R0[m]['X']], '; b(18..24)', [S.b[r] for r in range(18, 25)])
S, R = run_I(18, 38, os_given_upto=17)
print("(I) with T24's os(15) = %d, os(17) = %d:" % (S.os[15], S.os[17]), 'X same', [R[m]['X'] for m in range(18, 39, 2)] == [R0[m]['X'] for m in range(18, 39, 2)],
      '; triples same', all((R[r]['b'], R[r]['os']) == (R0[r]['b'], R0[r]['os']) for r in range(19, 38, 2)),
      [(r, R[r]['os'], R0[r]['os']) for r in range(19, 38, 2) if R[r]['os'] != R0[r]['os']])
# part 0, columns of (II)
S2, R2 = rtab.run('smaller', {}, 38, Uvals={m: Ucache(m) for m in range(25, 42, 2)}, keep=True)
txt = open('/home/agent3/lean/lift-check/even/below/t26/result.as-at-second-look.md', encoding='utf-8').read()
ok = True
n = 0
for line in txt.split('\n'):
    c = [x.strip().replace('*', '') for x in line.strip().strip('|').split('|')]
    if len(c) == 14 and c[0].isdigit() and int(c[0]) in range(26, 39, 2):
        m = int(c[0]); q = R2[m]; t = q['at'][0]
        mine = [str(t['III']), str(q['X']), str(largestX(m) - q['X']), fmt5(share_up(q['X'], m))]
        n += 1
        if mine != c[10:14] or '(' + ','.join(map(str, t['split'])) + ')' != c[3]:
            ok = False
            print('DIFF', c[10:14], mine)
    if len(c) == 10 and c[0].isdigit() and int(c[0]) in range(19, 38, 2):
        r = int(c[0])
        if r >= 25:
            mine = [str(R2[r]['b']), str(R2[r]['os']), '(' + ','.join(map(str, R2[r]['osat'][0])) + ')']
        else:
            mine = [str(S2.b[r]), str(S2.os[r]), None]
        th = [c[7].split(' ')[0], c[8], c[9]]
        n += 1
        if mine[:2] != th[:2] or (mine[2] and mine[2] != th[2]):
            ok = False
            print('DIFF odd', th, mine)
print('part 0, the columns of (II): lines', n, 'all equal to mine:', ok)
lines = [l for l in txt.split('\n') if re.match(r'\| (19|21|23) \|', l)]
for l in lines:
    print('   ', l)

# sentences of the text as returned that do not stand in the revised text
old = open('/home/agent3/lean/lift-check/even/below/t26/result.as-returned.md', encoding='utf-8').read()
def sents(t):
    t = t.replace('\n', ' ')
    return [s.strip() for s in re.split(r'(?<=[.;:])\s+', t) if s.strip()]
new_one = ' '.join(txt.split())
gone = [s for s in sents(old) if ' '.join(s.split()) not in new_one]
print('pieces (cut at . ; :) of the text as returned:', len(sents(old)), '; not standing in the revised text:', len(gone))
for s in gone:
    print('  GONE:', s[:230])
