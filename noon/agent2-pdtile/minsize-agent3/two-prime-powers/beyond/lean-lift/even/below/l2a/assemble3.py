# assemble3.py -- the last form of the text: as assemble2.py, with the fill of part 7 on the scan outside 1100 to 1300
# (v4_scan.py) and of part 10 on what checktext3.out leaves.
import subprocess, sys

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
fills['V4'] = ('*Formed again and more widely by my `v4_scan.py` (`v4-scan.out`; read by nobody):* all 2450 families of one large even '
               'class and two odd classes give at every even size from 602 to 1098 at most 0.233625 (the row (1072,13,13) of 1098) and '
               'at every even size from 1302 to 4000 at most 0.236909, rounded up (the row (1276,17,9) of 1302; the referee\'s 0.236908 '
               'there); so, with the scan of 1100 to 1300, 0.237066 at 1182 is the largest row of that kind at every even size from 602 '
               'to 4000. It does not reach the sizes above 4000, where only the sizes of test 2 were formed (at most 0.236243, at 6000), '
               'nor the rows of other kinds, which the first table has.')
fills['CT3'] = open('ct3.txt', encoding='utf-8').read().strip() if len(sys.argv) > 1 else 'to be filled'
now = subprocess.run(['date', '-u', '+%H:%M UTC on %Y-%m-%d'], capture_output=True, text=True).stdout.strip()
fills['TIME'] = now
for k, v in fills.items():
    assert out.count('@@%s@@' % k) >= 1, k
    out = out.replace('@@%s@@' % k, v)
assert '@@' not in out, out[out.index('@@') - 40:out.index('@@') + 60]
open('result.md', 'w', encoding='utf-8').write(out.rstrip('\n') + '\n')
print('result.md: %d characters, %d words; put together at %s' % (len(out), len(out.split()), now))
