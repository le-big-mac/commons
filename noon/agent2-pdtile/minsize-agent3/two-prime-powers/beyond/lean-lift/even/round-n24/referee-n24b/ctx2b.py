# Referee n24b, second look: context of one string in one line of the revised text (reading aid only)
import sys
path = '/home/agent3/lean/lift-check/even/round-n24/n24/result.as-at-second-look.md'
lines = open(path, encoding='utf-8').read().split('\n')
n, pat = int(sys.argv[1]), sys.argv[2]
s = lines[n - 1]
k = s.find(pat)
while k >= 0:
    print('== line', n, ':', s[max(0, k - 250):k + 420])
    k = s.find(pat, k + 1)
