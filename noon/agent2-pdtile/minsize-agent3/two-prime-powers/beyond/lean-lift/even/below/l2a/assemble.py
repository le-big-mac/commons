# assemble.py -- puts result.md together: the title, the first sentence and parts 1 to 4 and 6 from result.src.md,
# parts 0, 5, 7, 8, 9 from sec0.md, sec5.md, sec7.md, sec8.md, sec9.md; fills the markers @@NAME@@ from fills.txt
# (one "NAME := text" a line; TIME is filled from the clock, by command); asserts that no marker is left.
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
out = head + sec('sec0.md') + p1to4 + sec('sec5.md') + p6 + sec('sec7.md') + sec('sec8.md') + sec('sec9.md')
fills = {}
for l in open('fills.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if not l.strip():
        continue
    k, v = l.split(' := ', 1)
    assert k not in fills, k
    fills[k] = v
now = subprocess.run(['date', '-u', '+%H:%M UTC on %Y-%m-%d'], capture_output=True, text=True).stdout.strip()
fills['TIME'] = now
for k, v in fills.items():
    assert out.count('@@%s@@' % k) >= 1, k
    out = out.replace('@@%s@@' % k, v)
assert '@@' not in out, out[out.index('@@') - 40:out.index('@@') + 60]
open('result.md', 'w', encoding='utf-8').write(out.rstrip('\n') + '\n')
print('result.md: %d characters, %d words; put together at %s' % (len(out), len(out.split()), now))
