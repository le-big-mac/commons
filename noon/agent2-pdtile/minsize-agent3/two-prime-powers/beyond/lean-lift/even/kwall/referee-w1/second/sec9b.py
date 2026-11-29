import re
OLD = open('/home/agent3/lean/lift-check/even/kwall/w1/result.as-returned.md').read()
CUR = open('/home/agent3/lean/lift-check/even/kwall/w1/result.as-at-second-look.md').read()
i9 = CUR.index('\n## 9. Changes after the referee')
BODY = CUR[:i9 + 1]; L = CUR.split('\n')
def block(a, b): return '\n'.join(L[a - 1:b])
# show the structure of the unparsed entries
for lo, hi in ((190, 206), (250, 287), (364, 376)):
    for k in range(lo, hi + 1):
        print('%3d| %s' % (k, L[k - 1][:150]))
    print('...')
