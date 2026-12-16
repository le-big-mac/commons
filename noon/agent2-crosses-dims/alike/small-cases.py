# small-cases.py [NMAX] : which finite graphs on at most NMAX points (54 if none is given) with k >= 4 neighbours at
# every point can have a perfect packing in h >= 3 layers at all, BY THE COUNT OF THE LAYERS ALONE?
#
# Let c_i be the number of points that have a centre over them in layer i (c_0 = c_{h+1} = 0).  Every point of layer i is covered exactly
# once: by a centre at itself or at one of its k neighbours in the layer, or by the centre below or above it.  So for i = 1, ..., h
#         (k + 1) c_i + c_{i-1} + c_{i+1} = n          (n the number of points of the graph).
# For k >= 2 no c_i with 1 <= i <= h is 0 (then c_{i-1} + c_{i+1} = n, while each of them is at most n/(k + 1)).  So from c_1 the numbers
# follow one by one, c_{i+1} = n - (k + 1) c_i - c_{i-1}, and the pile ends where a 0 comes; a negative number rules c_1 out.  The run cannot
# go on for ever: the step can be undone, so it would have to come back to (0, c_1), and a 0 ends it.  Every n, every k and every c_1 is
# tried; the search over h is therefore complete, for every number of layers.
#
# What then settles the cases found: on a PRIME number of points a graph with all points alike is a circulant (its group of symmetries moves
# the p points transitively, so p divides its order and it has a symmetry of order p, which turns all p points in one ring; number the points
# along the ring: x is joined to y exactly when x + 1 is joined to y + 1).  A circulant is the Cayley graph of the group of whole numbers
# modulo p, which is abelian; with four neighbours or more the write-up's theorem applies: no perfect packing in three layers or more.
# On TWICE A PRIME number of points, 2p, a graph with all points alike has a symmetry of order p (2p divides the number of its symmetries),
# and a graph on 2p points with k <= p - 1 neighbours and a symmetry of order p cannot be packed in 3, 4, 5 or 6 layers: the write-up has
# the proof (two rings of p points), and two-rings.py tries it on every such graph for small p.
# On c TIMES A PRIME p points (c = 3, 4, ...; k <= p - 1) such a graph has a symmetry of order p, which turns some of its points in rings of p
# (at most c rings), and these rings are a part of the graph by themselves.  One ring: the theorem.  Two rings: the statement above.  More:
# rings.py goes through every graph of so many rings (a sieve on small tables; the write-up says why it is one); if its print-out for that
# number of rings says that no graph passes, and so for every number of rings whose points the count allows, the case is settled.
# Where vt-search.py searched the list of Holt and Royle (its print-out: vt-search.out), that is said beside it.
import sys, os
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 54
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def closes(n, k, h):                        # does the count of the layers close for n points, k neighbours and h layers?
    for c1 in range(1, n // (k + 1) + 1):
        prev, cur, m = 0, c1, 1
        while True:
            nxt = n - (k + 1) * cur - prev
            if nxt < 0: break
            if nxt == 0:
                if m == h: return True
                break
            prev, cur, m = cur, nxt, m + 1
    return False
def two_orbits(n, k, h):                    # 98 points, nine neighbours, three layers: the two print-outs of two-orbits-98.py (and the argument in the write-up)
    if (n, k, h) != (98, 9, 3): return False
    for g in ('49', '7x7'):
        f = '/home/agent2/crosses-dims/alike/two-orbits-98-%s.out' % g
        if not (os.path.exists(f) and 'graphs that have the needed eigenvalues: 0; with a packing: 0; none: 0; not decided: 0' in open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]): return False
    return True
def by_hand(n, k, h):                       # few rings, by hand (15 December 2026): at most as many rings as layers, or one ring more with no pattern left by the trace identity
    p = max(q for q in range(2, n + 1) if n % q == 0 and isprime(q)); c = n // p
    if c < 3 or not 2 <= k <= p - 1 or h not in (3, 4): return None
    more = False
    for cc in range(3, c + 1):
        if not closes(cc * p, k, h): continue          # so many rings have not a number of points that the count allows
        if cc <= h: continue                           # at most as many rings as layers: no packing, by hand
        f = '/home/agent2/crosses-dims/alike/one-more-%d-%d-%d-%d.out' % (cc, p, k, h)
        if cc == h + 1 and os.path.exists(f) and open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1].endswith('the trace identity leaves 0'): more = True; continue
        return None
    return p, c, more
def six_rings(n, k, h):                     # 102 points, five neighbours, three layers: the summary of ringsq.py's run through all patterns of six rings of 17 (and the argument in the write-up)
    if (n, k, h) != (102, 5, 3): return False
    f = '/home/agent2/crosses-dims/alike/ringsq/fullb-6-17-5-3.out'
    if not os.path.exists(f): return False
    t = open(f, encoding='utf-8').read()
    return 'patterns of sizes that join the rings: 639, all looked at; every graph asked for all three numbers' in t and 'pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0' in t
def sieved(n, k, h):                        # c times a prime: is every number of rings up to c ruled out (theorem, two rings, print-outs of rings.py or rings2.py)?
    p = max(q for q in range(2, n + 1) if n % q == 0 and isprime(q)); c = n // p
    if c < 3 or k > p - 1 or not 3 <= h <= 6 or (h == 4 and p == 5) or (h == 6 and p == 7): return None
    used = []; progs = []
    for cc in range(3, c + 1):
        if not closes(cc * p, k, h): continue          # so many rings have not a number of points that the count allows
        for prog in ('rings', 'rings2'):           # rings2.py: the same sieve after two cuts, for five rings of 11 (its print-out here is the summary of its parts, by rings2-sum.py)
            f = '/home/agent2/crosses-dims/alike/%s-%d-%d-%d-%d.out' % (prog, cc, p, k, h)
            if os.path.exists(f) and 'pass the sieve: 0; with a packing: 0; none: 0; not decided: 0;' in open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]: break
        else: return None
        used.append(cc)
        if prog + '.py' not in progs: progs.append(prog + '.py')
    return p, c, used, progs
cases = []; tried = 0
for n in range(5, NMAX + 1):
    for k in range(4, n):
        for c1 in range(1, n // (k + 1) + 1):
            prev, cur, seq = 0, c1, [c1]; tried += 1
            for step in range(4 * n * n + 8):
                nxt = n - (k + 1) * cur - prev
                if nxt <= 0: break
                prev, cur = cur, nxt; seq.append(cur)
            else: raise SystemExit('the run did not end: n = %d, k = %d, c_1 = %d' % (n, k, c1))
            if nxt == 0 and len(seq) >= 3: cases.append((n, k, len(seq), seq))
print('points n from 5 to %d, neighbours k from 4 to n - 1, every first number c_1: %d runs; cases with three layers or more that pass the count: %d' % (NMAX, tried, len(cases)))
searched = {}
for line in open('/home/agent2/crosses-dims/alike/vt-search.out', encoding='utf-8'):
    import re
    m = re.search(r': (\d+) graphs on (\d+) points with (\d+) neighbours at every point \((\d+) connected\); with a perfect packing in 3 layers: (\d+) ', line)
    if m: searched[(int(m.group(2)), int(m.group(3)), 3)] = (int(m.group(1)), int(m.group(5)))
left = 0
for n, k, h, seq in cases:
    if (n * k) % 2: how = 'no graph at all: n k is odd'
    elif isprime(n): how = '%d is a prime: a graph on it with all points alike is a circulant, an abelian Cayley graph, and the theorem forbids it' % n
    elif n % 2 == 0 and isprime(n // 2) and n // 2 > 2 and k <= n // 2 - 1 and 3 <= h <= 6:
        how = 'twice the prime %d: a graph on it with all points alike has a symmetry of order %d, and two rings of %d points cannot be packed' % (n // 2, n // 2, n // 2)
        if (n, k, h) in searched and searched[(n, k, h)][1] == 0: how += ' (the search agrees: none of the %d graphs of the list, vt-search.out)' % searched[(n, k, h)][0]
    elif by_hand(n, k, h):
        p_, c_, more_ = by_hand(n, k, h)
        how = '%d times the prime %d: a graph on it with all points alike has a symmetry of order %d with at most %d rings, which are a graph by themselves; with at most as many rings as layers there is no packing, by hand (every needed number is an eigenvalue of every table B_j with j not 0: too few rows, or the trace makes every ring a complete graph)' % (c_, p_, p_, c_)
        if more_: how += '; with one ring more than layers the trace identity leaves no pattern of sizes, by hand as well (one-more.py agrees)'
    elif sieved(n, k, h):
        p_, c_, used_, progs_ = sieved(n, k, h)
        how = '%d times the prime %d: a graph on it with all points alike has a symmetry of order %d with at most %d rings, and no graph of %s rings of %d passes the sieve of %s (one ring: the theorem; two: the statement on two rings)' % (c_, p_, p_, c_, ' or '.join(map(str, used_)), p_, ' and '.join(progs_))
    elif two_orbits(n, k, h): how = 'twice the square of the prime 7: a graph on it with all points alike has a group of symmetries of 7-power order with two orbits of 49 points; either the edges between the orbits are seven complete bipartite graphs, which the eigenvalues forbid, or an abelian group of order 49 acts with two orbits, and no such graph has the eigenvalues that three layers need (two-orbits-98.py, and by hand)'
    elif six_rings(n, k, h) and seq[0] % 17 and seq[1] % 17: how = '6 times the prime 17: a graph on it with all points alike is connected (its parts would have 34 points, which is settled) and has a symmetry of order 17 that moves every point, so it is made of six rings of 17; 17 divides neither number of centres, so every one of the three numbers that three layers need must be an eigenvalue of the table B_1; and no graph of six rings of 17 has all three (alike/ringsq/: every pattern of sizes, in exact arithmetic modulo a prime)'
    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]
    else: how = 'NOT SETTLED'; left += 1
    print('   n = %2d, k = %d, h = %d: centres in the layers %s; %s' % (n, k, h, ', '.join(map(str, seq)), how))
    assert all((k + 1) * seq[i] + (seq[i - 1] if i else 0) + (seq[i + 1] if i + 1 < h else 0) == n for i in range(h))
print('cases not settled: %d' % left)
if left == 0: print('SO: no graph on at most %d points with all points alike and four neighbours or more has a perfect packing in three layers or more.' % NMAX)
