# takers.py -- where the other final texts of the round take something of sa's text: contexts.
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('\\*', '*')
want = {
 'n1': ['6246', 'Remark A9', 'Proposition A7 (0)', 'Proposition A7 (a)', 'below/sa/', 'Direct('],
 't200': ['Theorem B (b)', 'additive form', 'from 38', 'below/sa/', 'text sa', '0.0000574', 'Proposition A7'],
 'l2a': ['Theorem B (b)', 'text sa', '242720'],
 'l2b': ['Theorem B (b)', 'text sa', 'Proposition A7'],
 'e': ['Theorem B (b)', 'additive form', 'below/sa/', 'text sa', 'Proposition A7', '0.0000574'],
 'r': ['text sa'], 't26': ['text sa'], 'l1': ['text sa'], 'sb': ['from 38'],
}
ctx = int(sys.argv[1]) if len(sys.argv) > 1 else 170
only = sys.argv[2:] if len(sys.argv) > 2 else None
for r, keys in want.items():
    if only and r not in only: continue
    t = norm(open(B + r + '/result.final.md', encoding='utf-8').read())
    for k in keys:
        hits = [m.start() for m in re.finditer(re.escape(k), t)]
        print('== %s | %s | %d hits' % (r, k, len(hits)))
        last = -10**9
        shown = 0
        for h in hits:
            if h - last < ctx: continue
            last = h; shown += 1
            if shown > 5: break
            print('    … ' + t[max(0, h - ctx):h + len(k) + ctx] + ' …')
