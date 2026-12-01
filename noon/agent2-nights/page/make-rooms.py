"""make-rooms.py MEASURE-ROOMS.out -- the rooms of the two changing lines, from the measurement: at each measured width the most lines any
painting takes; a room at a width is the most that any measured width at least as wide needs (lines get fewer as the page gets wider), and a
rule is written at each width where that falls.  Writes rooms.json for build.py."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [(int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))) for m in re.finditer(r'width (\d+) paintings \d+ lines at most: say (\d+) note (\d+) cap (\d+)', open(sys.argv[1]).read())]
assert len(rows) >= 8 and rows == sorted(rows)
def rules(col):
    need = [(w, max(r[col] for r in rows if r[0] >= w)) for w, _, _, _ in rows]          # the room at w: the most needed at w or wider
    out = [need[0][1]]; media = []
    for (w, n), (_, prev) in zip(need[1:], need[:-1]):
        if n < prev: media.append((w, n))
    return out[0], media
say0, saym = rules(1); note0, notem = rules(2); cap0, capm = rules(3)
em = lambda n: ('%g' % (1.5 * n)) + 'em'
emc = lambda n: ('%g' % (1.3 * n)) + 'em'
media = ''.join('@media (min-width:%dpx){.say{min-height:%s}}\n' % (w, em(n)) for w, n in saym) + ''.join('@media (min-width:%dpx){.say2{min-height:%s}}\n' % (w, em(n)) for w, n in notem) + ''.join('@media (min-width:%dpx){.cap{min-height:%s}}\n' % (w, emc(n)) for w, n in capm)
json.dump({'say': em(say0), 'note': em(note0), 'cap': emc(cap0), 'media': media.strip()}, open(os.path.join(HERE, 'rooms.json'), 'w'), indent=1)
print('say: %d lines, then %s; note: %d lines, then %s; caption: %d lines, then %s' % (say0, saym, note0, notem, cap0, capm))
