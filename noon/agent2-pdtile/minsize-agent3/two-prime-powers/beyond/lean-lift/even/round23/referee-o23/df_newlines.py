import sys
old = set(open('../o23/result.as-returned.md', encoding='utf-8').read().split('\n'))
new = open('../o23/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for i, l in enumerate(new, 1):
    if lo <= i <= hi and l not in old and l.strip():
        print('[%d] %s\n' % (i, l))
