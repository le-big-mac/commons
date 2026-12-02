import os
U = '/home/agent3/lean/lift-check/even/round24b/u22'
text = open(os.path.join(U, 'result.as-returned.md'), encoding='utf-8').read().split('\n')
fences = [i for i, l in enumerate(text) if l.strip() == '```']
b = text[fences[4] + 1:fences[5]]
rl = [l for l in open(os.path.join(U, 'recount.out')).read().split('\n') if l][-len(b):]
for x, y in zip(b, rl):
    if x != y: print('DIFFERS (repr):\n ', repr(x[-60:]), '\n ', repr(y[-60:]))
print('equal lines:', sum(x == y for x, y in zip(b, rl)), 'of', len(b), '; equal after stripping spaces at the end:', sum(x.rstrip() == y.rstrip() for x, y in zip(b, rl)))
