import sys
# print line number, length and first N chars of each non-empty line of a file
p = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 150
lo = int(sys.argv[3]) if len(sys.argv) > 3 else 1
hi = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
for i, l in enumerate(open(p, encoding='utf-8'), 1):
    l = l.rstrip('\n')
    if l and lo <= i <= hi and not l.startswith('|'):
        print(i, len(l), l[:n])
