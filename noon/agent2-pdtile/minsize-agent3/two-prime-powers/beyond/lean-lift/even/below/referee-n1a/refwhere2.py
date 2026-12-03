# refwhere2.py -- referee n1a, second look: a few places looked up (line, and words around a string).
import sys
B = '/home/agent3/lean/lift-check/even/below/'
def show(path, x, before, after, maxn=6):
    n = 0
    for i, line in enumerate(open(path).read().split('\n'), 1):
        j = line.find(x)
        while j >= 0 and n < maxn:
            n += 1
            print('%s line %d: ...%s...' % (path.split('below/')[-1], i, line[max(0, j - before):j + len(x) + after]))
            j = line.find(x, j + 1)
    if n == 0:
        print('%s: "%s" not found by these words' % (path.split('below/')[-1], x))
sa = B + 'sa/result.final.md'; sb = B + 'sb/result.final.md'; n1 = B + 'n1/result.as-at-second-look.md'
for i, line in enumerate(open(sa).read().split('\n'), 1):
    if i in (137, 139):
        print('sa line %d begins: %s' % (i, line[:150]))
show(sa, '(2) "At the first live level of 5', 0, 700)
show(sb, 'half of these signings have sum 0', 900, 10)
show(sb, 'half of the signings counted at 25', 500, 80)
for i, line in enumerate(open(sb).read().split('\n'), 1):
    if line.startswith('## '):
        print('sb line %d: %s' % (i, line[:60]))
show(n1, 'rad(', 60, 60)
show(n1, 'g = ', 60, 60, 3)
show(n1, 'E−1', 0, 0, 1)
for f in ('rn1p5.out', 'rn1p5b.out', 'rn1p5c.out'):
    show(B + 'referee-n1b/' + f, '1848', 200, 120, 3)
print(open(B + 'n1/n1mk2.py').read()[:700])
