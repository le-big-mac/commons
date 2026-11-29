r"""Referee, second look: print the context of a word in the revised text (reading only), or count a string.
usage: ctx.py WORD BEFORE AFTER [line numbers...]   |   ctx.py --count STRING"""
import sys
T = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.md', encoding='utf-8').read()
if sys.argv[1] == '--count':
    for s in sys.argv[2:]: print(T.count(s), repr(s[:90]))
else:
    w = sys.argv[1]; b = int(sys.argv[2]); a = int(sys.argv[3]); want = set(int(x) for x in sys.argv[4:])
    for i, line in enumerate(T.split('\n'), 1):
        if want and i not in want: continue
        k = line.find(w)
        while k >= 0:
            print('=== line %d: …%s…' % (i, line[max(0, k - b):k + a])); k = line.find(w, k + a)
