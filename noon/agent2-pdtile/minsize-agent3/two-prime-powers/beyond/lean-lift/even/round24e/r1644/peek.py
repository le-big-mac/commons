"""one-off: print the neighbourhood of a number in a line range of a text"""
import sys, re
path, a, b, pat = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
lines = open(path, encoding='utf-8').read().split('\n')[a - 1:b]
for ln in lines:
    for m in re.finditer(pat, ln):
        print('...' + ln[max(0, m.start() - 220):m.end() + 160] + '...')
