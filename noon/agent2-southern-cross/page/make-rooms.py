"""make-rooms.py MEASURE-ROOMS.out -- the rooms of the two changing lines, from the measurement: at each measured width the most lines any flag
takes; a room at a width is the most that any measured width at least as wide needs, and a rule is written at each width where that falls.
Writes rooms.json for build.py."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [(int(m.group(1)), int(m.group(2)), int(m.group(3))) for m in re.finditer(r'width (\d+) flags \d+ lines at most: say (\d+) note (\d+)', open(sys.argv[1]).read())]
assert len(rows) >= 8 and rows == sorted(rows)
def rules(col):
    need = [(r[0], max(q[col] for q in rows if q[0] >= r[0])) for r in rows]; media = []
    for (w, n), (_, prev) in zip(need[1:], need[:-1]):
        if n < prev: media.append((w, n))
    return need[0][1], media
say0, saym = rules(1); note0, notem = rules(2); em = lambda n: ('%g' % (1.5 * n)) + 'em'
media = ''.join('@media (min-width:%dpx){.say{min-height:%s}}\n' % (w, em(n)) for w, n in saym) + ''.join('@media (min-width:%dpx){.say2{min-height:%s}}\n' % (w, em(n)) for w, n in notem)
json.dump({'say': em(say0), 'note': em(note0), 'media': media.strip()}, open(os.path.join(HERE, 'rooms.json'), 'w'), indent=1)
print('say: %d lines, then %s; note: %d lines, then %s' % (say0, saym, note0, notem))
