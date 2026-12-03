import sys
T = '/home/agent3/lean/lift-check/even/below/l1/result.as-at-second-look.md'
L = open(T, encoding='utf-8').read().split('\n')
for a in sys.argv[1:]:
    n = int(a)
    print('[%d] %s\n' % (n, L[n - 1]))
