# Referee ta, T200, second look, run 4: places of the revised text that may still tell the old state.
import re
new = ' '.join(open('/home/agent3/lean/lift-check/even/below/t200/result.as-at-second-look.md', encoding='utf-8').read().split())
lines = open('/home/agent3/lean/lift-check/even/below/t200/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
def part_of(pos):
    # the heading before the position
    hs = [(m.start(), m.group(0)) for m in re.finditer(r'## \d+\. [^.*]{0,40}', new)]
    cur = 'head'
    for p, h in hs:
        if p <= pos:
            cur = h[:14]
    return cur
for key in ('Theorem B', 'read by nobody', 'two programs', 'Three programs', 'three programs', 'no value', 'from 23 on', 'r ≥ 23', 'last term carries', 'Not done', 'not formed by a program', 'A referee should'):
    ms = list(re.finditer(re.escape(key), new))
    print('==', key, ':', len(ms), 'places')
    for m in ms:
        print('   [%s] ...%s' % (part_of(m.start()), new[max(0, m.start() - 110):m.end() + 150]))
