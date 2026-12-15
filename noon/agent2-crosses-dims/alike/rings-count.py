# rings-count.py C P K H : how many graphs rings.py would go through for C rings of P points with K neighbours (H is only passed on):
# the patterns of sizes and the number of choices of the jump sets, without making a single graph.  It reads the head of rings.py.
import sys, math
src = open('/home/agent2/crosses-dims/alike/rings.py', encoding='utf-8').read(); head = src.split("total = 0; passed_all = 0;")[0]
g = {}; exec(head, g)
C, P, pairs, patterns = g['C'], g['P'], g['pairs'], g['patterns']; tot = 0; big = 0
for l, m in patterns:
    tree = set(); seen = {0}; grow = True
    while grow:
        grow = False
        for (a, b), v in zip(pairs, m):
            if v and ((a in seen) != (b in seen)): tree.add((a, b)); seen.update((a, b)); grow = True
    cnt = math.prod([math.comb((P - 1) // 2, l[a] // 2) for a in range(C) if l[a]] + [(math.comb(P - 1, v - 1) if ab in tree else math.comb(P, v)) for ab, v in zip(pairs, m) if v])
    tot += cnt; big = max(big, cnt)
print('%d rings of %d points, %d neighbours: %d patterns; %d graphs in all (about %.1e); the largest pattern has %d' % (C, P, g['K'], len(patterns), tot, tot, big))
