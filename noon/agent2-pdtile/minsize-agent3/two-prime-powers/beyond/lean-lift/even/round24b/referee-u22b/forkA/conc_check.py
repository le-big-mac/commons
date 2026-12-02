import os
U = '/home/agent3/lean/lift-check/even/round24b/u22'
iv = []
for f in os.listdir(U):
    if f.endswith('.err'):
        o = os.path.join(U, f[:-4] + '.out')
        iv.append((os.path.getmtime(os.path.join(U, f)), os.path.getmtime(o), f[:-4]))
ev = sorted([(a, 1, n) for a, b, n in iv] + [(b, -1, n) for a, b, n in iv])
cur = set(); worst = 0; when = []
for t, s, n in ev:
    if s == 1: cur.add(n)
    else: cur.discard(n)
    if len(cur) > 2: when.append(sorted(cur))
    worst = max(worst, len(cur))
print('runs with an .err and an .out:', len(iv), '; largest number running at once (start = time of .err, end = time of .out):', worst)
for w in when: print('  three or more at once:', w)
print('longest run, seconds:', round(max(b - a for a, b, n in iv)), max(iv, key=lambda x: x[1] - x[0])[2])
import time
ex = os.path.getmtime(os.path.join(U, 'exc22.py'))
late = sorted(n for a, b, n in iv if a >= ex and not n.startswith(('o15', 'recount')))
print('runs started after the last change of exc22.py:', len(late), late)
for v in (1, 2, 3, 4): print('exc22.v%d.py saved at' % v, time.strftime('%H:%M:%S', time.localtime(os.path.getmtime(os.path.join(U, 'exc22.v%d.py' % v)))))
