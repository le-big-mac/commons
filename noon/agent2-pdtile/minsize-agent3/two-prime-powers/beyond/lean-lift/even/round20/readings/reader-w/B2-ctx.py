"""B2-ctx.py FILE WORDS [before] [after] [maxhits]: show each place of the fixed WORDS in FILE with line number and context."""
import sys, os
p = sys.argv[1]; w = sys.argv[2]; b = int(sys.argv[3]) if len(sys.argv) > 3 else 250; a = int(sys.argv[4]) if len(sys.argv) > 4 else 350
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
if not p.startswith('/'): p = os.path.expanduser('~/lean/lift-check/even/round20/') + p
n = 0; rep = None
for i, l in enumerate(open(p, encoding='utf-8').read().split('\n'), 1):
    if l.startswith('## Report (the referee)'): rep = i
    j = l.find(w)
    while j >= 0 and n < mx:
        n += 1
        print('%s:%d (referee part from %s): …%s[[%s]]%s…\n' % (os.path.basename(p), i, rep, l[max(0, j - b): j], w, l[j + len(w): j + len(w) + a]))
        j = l.find(w, j + len(w) + a)
print('hits shown:', n)
