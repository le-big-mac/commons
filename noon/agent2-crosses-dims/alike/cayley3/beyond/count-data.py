"""cubic/beyond/count-data.py HUBS CAP : how many data has the search to treat?  For every skeleton whose group on the cosets has at most CAP
elements (found as fast-order.py finds it, by going out from the identity) the number of choices of the elements h, counted by
data-search.py's own enumeration; no order is worked out.  Prints the number of skeletons treated and the sum."""
import sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG, CAP = sys.argv[1], int(sys.argv[2])
src = open(B + 'data-search.py', encoding='utf-8').read(); cut = src.index('t0 = time.time(); tally = {}; example = {}'); _a = sys.argv; sys.argv = ['data-search.py', HUBS_ARG]; exec(compile(src[:cut], 'data-search.py (its definitions)', 'exec')); sys.argv = _a
def small(S, perm, cap):
    e = tuple(range(k)); seen = {e}; todo = [e]
    for x in todo:
        for s in S:
            y = tuple(perm[s][x[i]] for i in range(k))
            if y not in seen:
                seen.add(y); todo.append(y)
                if len(seen) > cap: return False
    return True
t0 = time.time(); treated = 0; total = 0; nsk = 0; per = {}
for kind in ('I', 'II'):
    for S, INVS, perm in skeletons(kind):
        nsk += 1
        if not small(S, perm, CAP): continue
        c = sum(1 for h in hs(S, INVS, perm)); treated += 1; total += c; per[c] = per.get(c, 0) + 1
print('%s hub cosets: %d skeletons, %d with a group on the cosets of at most %d elements; their data: %d (data a skeleton: %s) (%.0f s)' % (HUBS_ARG, nsk, treated, CAP, total, sorted(per.items()), time.time() - t0))
