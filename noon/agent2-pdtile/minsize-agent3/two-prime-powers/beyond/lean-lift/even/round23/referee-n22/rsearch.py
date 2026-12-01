# Referee's search: random structured starts and hill climbing, every multiset through rcheck.check (all clauses asserted).
# usage: rsearch.py MODULUS SEED SECONDS OBJECTIVE [fix7 list like 10,2,2,2,2,2,2] [steps]
#   OBJECTIVE: A (signings outside sum 0 bad at a divisor > 1 prime to 15), Np (N prime), beside7 (A minus A_7), N7, N11, nh (N prime of multisets not heavy)
import sys, time, random
import rcount as rc, rcheck as ck, rgen as rg

n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3]); obj = sys.argv[4]
fix = tuple(int(x) for x in sys.argv[5].split(',')) if len(sys.argv) > 5 and sys.argv[5] != '-' else None
steps = int(sys.argv[6]) if len(sys.argv) > 6 else 40
rnd = random.Random(seed)
t0 = time.time()
fac = rc.factorize(n)
fixed = {7: fix} if fix else {}
frozen = ()
if fix and fac.get(7, 0) == 1:
    frozen = (7,)

def value(r):
    if obj == 'A': return r['A']
    if obj == 'Np': return r['Nprime']
    if obj == 'beside7': return r['A'] - r['Aq'].get(7, 0)
    if obj == 'N7': return r['Nq'].get(7, 0)
    if obj == 'N11': return r['Nq'].get(11, 0)
    if obj == 'nh': return 0 if r['heavy'] else r['Nprime']
    raise SystemExit('objective?')

count = 0; best = -1; bestB = None; bestr = None
tops = {}
def note(r, B):
    for key, v in (('Nprime', r['Nprime']), ('A', r['A']), ('pure5', r['pure5']), ('Lprime', r['Lprime'])):
        if v > tops.get(key, (-1,))[0]: tops[key] = (v, sorted(B))
    for q, v in r['Nq'].items():
        if v > tops.get('N%d' % q, (-1,))[0]: tops['N%d' % q] = (v, sorted(B))
    for q, v in r['Aq'].items():
        if v > tops.get('A%d' % q, (-1,))[0]: tops['A%d' % q] = (v, sorted(B))
    if not r['heavy'] and r['Nprime'] > tops.get('not heavy', (-1,))[0]: tops['not heavy'] = (r['Nprime'], sorted(B))
    if r['heavy']:
        k = 'heavy %s' % (r['heavy'],)
        if r['Nprime'] > tops.get(k, (-1,))[0]: tops[k] = (r['Nprime'], sorted(B))
        k = 'T higher %s' % (r['heavy'],)
        if r['Thigher'] > tops.get(k, (-1,))[0]: tops[k] = (r['Thigher'], sorted(B))
        k = 'T rest %s' % (r['heavy'],)
        if r['Trest'] > tops.get(k, (-1,))[0]: tops[k] = (r['Trest'], sorted(B))
    if r['s7'] in ck.SUM7:
        k = 'A under %s' % (r['s7'],)
        if r['A'] > tops.get(k, (-1,))[0]: tops[k] = (r['A'], sorted(B))
        k = 'A11 under %s' % (r['s7'],)
        if r['Aq'].get(11, 0) > tops.get(k, (-1,))[0]: tops[k] = (r['Aq'].get(11, 0), sorted(B))
        k = 'A13 under %s' % (r['s7'],)
        if r['Aq'].get(13, 0) > tops.get(k, (-1,))[0]: tops[k] = (r['Aq'].get(13, 0), sorted(B))
    if r.get('remarkD'):
        if r['Nprime'] > tops.get('Remark D', (-1,))[0]: tops['Remark D'] = (r['Nprime'], sorted(B))

starts = 0
while time.time() - t0 < secs:
    res = rg.gen(n, rnd, fixed)
    B = ck.crt(res, n)
    r = ck.check(B, n); count += 1; note(r, B); starts += 1
    v = value(r)
    for _ in range(steps):
        if time.time() - t0 > secs: break
        res2 = rg.move(res, rnd, tuple(q for q in res if q % 7 == 0) if frozen else ())
        B2 = ck.crt(res2, n)
        r2 = ck.check(B2, n); count += 1; note(r2, B2)
        v2 = value(r2)
        if v2 >= v:
            res, v, r, B = res2, v2, r2, B2
    if v > best:
        best, bestB, bestr = v, sorted(B), r
print('END modulus', n, 'seed', seed, 'seconds', round(time.time() - t0), 'objective', obj, 'fix7', fix, 'starts', starts, 'multisets checked (every clause of rcheck asserted, none failed)', count)
print('  largest objective', best, 'B =', bestB)
for k in sorted(tops):
    print('  top', k, tops[k][0], tops[k][1] if k in ('A', 'Nprime', 'not heavy') or k.startswith('A under') else '')
