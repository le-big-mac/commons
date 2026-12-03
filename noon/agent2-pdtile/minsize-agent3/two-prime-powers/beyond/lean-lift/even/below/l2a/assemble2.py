# assemble2.py -- the revised text: as assemble.py, with part 10 (sec10.md) at the end and three fills changed after
# the referees' reports (the largest exact heavy even row: referee l2ac's scan, formed again by v2_numbers.py).
import subprocess

src = open('result.src.md', encoding='utf-8').read()


def cut(a, b=None):
    assert src.count(a) == 1, a
    i = src.index(a)
    j = src.index(b) if b else len(src)
    assert j > i
    return src[i:j]


def sec(name):
    return open(name, encoding='utf-8').read().rstrip('\n') + '\n\n'


head = src[:src.index('## 0. In short')]
p1to4 = cut('## 1. Setting and words', '## 5. The tests')
p6 = cut('## 6. What is taken from which text', '## 7. What it does not give')
out = head + sec('sec0.md') + p1to4 + sec('sec5.md') + p6 + sec('sec7.md') + sec('sec8.md') + sec('sec9.md') + sec('sec10.md')
fills = {}
for l in open('fills.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l.strip():
        continue
    k, v = l.split(' := ', 1)
    fills[k] = v
del fills['SCANMAX0'], fills['EXACTMAX0']
fills['EXACTMAX'] = '0.237066'
fills['EXACTROOM'] = '0.012934'
fills['SCANMAX'] = ('0.237054·Z(m), at 1190 (the row (1164,17,9)).** Over EVERY even size from 1100 to 1300 the largest row with one '
                    'large even class and two odd classes is 0.237066·Z(m), at 1182, the row (1156,17,9), room 0.012934 (referee '
                    'l2ac\'s finding, its own and by its report unread; formed again by my `v2_numbers.py`, (1): 101 sizes, 2450 '
                    'families each; read by nobody but its referee and me). **So "the largest" of the sentence before is the largest '
                    'on my grid.')
now = subprocess.run(['date', '-u', '+%H:%M UTC on %Y-%m-%d'], capture_output=True, text=True).stdout.strip()
fills['TIME'] = now
for k, v in fills.items():
    assert out.count('@@%s@@' % k) >= 1, k
    out = out.replace('@@%s@@' % k, v)
assert '@@' not in out, out[out.index('@@') - 40:out.index('@@') + 60]
open('result.md', 'w', encoding='utf-8').write(out.rstrip('\n') + '\n')
print('result.md: %d characters, %d words; put together at %s' % (len(out), len(out.split()), now))
