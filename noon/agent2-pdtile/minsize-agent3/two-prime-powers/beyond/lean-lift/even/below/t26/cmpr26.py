# cmpr26.py : my rows against R's own rule functions (rules_r.py, rules4_r.py of R's folder), row by row, with MY
# numbers handed to them.  R's two modules are imported from its folder and run, not copied; my functions A and B
# were written before I opened them.  Odd sizes 5..37, even sizes 26..38.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/r')
import rules_r
import rules4_r
import core26
from core26 import build, Z

inp = core26.read_inputs()
full, env = build(inp, upto=38)
env.size = None


def nut(r):
    return env.NUd[r] if r % 2 else Z(r) + env.NPd[r]


def npt(r):
    return env.NUd[r] if r % 2 else env.NPd[r]


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


same = smaller = larger = 0
notes = []
for m in range(5, 38, 2):
    for t in full[m]['rows']:
        II, III, IIo, kind = rules_r.odd_row(t['split'], b=env.bd, nut=nut, npt=npt)
        rnum, ros = env.NUd[m] + II + III, env.NUd[m] + IIo + III
        mine, mos = t['number'], t['os_noO7']
        if (mine, mos) == (rnum, ros):
            same += 1
        elif mine <= rnum and mos <= ros:
            smaller += 1
            notes.append((m, t['split'], kind, mine, rnum, mos, ros))
        else:
            larger += 1
            print('LARGER than R:', m, t['split'], kind, mine, rnum, mos, ros)
print('RESULT odd sizes 5..37: rows equal to R function (number and (O6) number without O7): %d; mine smaller: %d; mine larger: %d' % (same, smaller, larger))
kinds = sorted({n[2] for n in notes})
print('   the rows where mine is smaller are all of the kind:', kinds)
print('   the first of them:', [(m, sp(s), a, b) for m, s, k, a, b, c, d in notes[:6]])
print('   largest difference:', max(notes, key=lambda n: n[4] - n[3]) if notes else None)
print('   is one of them a largest row or a largest os row of its size:',
      any(n[3] == full[n[0]]['big'] or n[4] >= full[n[0]]['big'] or n[6] >= full[n[0]]['osrule_noO7'] for n in notes))
esame = ediff = 0
for m in range(26, 39, 2):
    for t in full[m]['rows']:
        E, II, III, kind = rules4_r.even_row(t['split'], b=env.bd, os=env.osd, nut=nut, npt=npt, with6pp=True, withD=True)
        if (E, II, III) == (t['E'], t['II'], t['III']):
            esame += 1
        else:
            ediff += 1
            print('DIFFERS from R:', m, t['split'], kind, (E, II, III), (t['E'], t['II'], t['III']))
print('RESULT even sizes 26..38: rows equal to R function in E, II, III: %d; different: %d' % (esame, ediff))
print('rows compared:', same + smaller + larger, 'odd;', esame + ediff, 'even')
