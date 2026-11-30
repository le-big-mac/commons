# prints context around a regular expression in a file: ctx.py FILE REGEX [BEFORE AFTER MAXHITS]
import re, sys
f, rx = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 3
t = open(f, encoding='utf-8').read()
k = 0
for m in re.finditer(rx, t):
    ln = t.count('\n', 0, m.start()) + 1
    print('[line %d] ...%s...' % (ln, t[max(0, m.start() - b): m.end() + a].replace('\n', ' ')))
    print()
    k += 1
    if k >= mx: break
if k == 0: print('NO HIT for', rx, 'in', f)
