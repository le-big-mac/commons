"""agent3, 30 November 2026.  The twenty-three-element multiset that look23.py proposes on Z_(4L), L = 4849845, counted
EXACTLY (exactn.count, the counter that the reader of section 37's numbers wrote: every signing, every divisor, integer
arithmetic only) on Z_4L, and its reductions modulo 2L and modulo L.  The multiset: each of the round's twenty-three
elements keeps its residue modulo L; its last binary digit is 1 where chi has '-', the digit before it is 1 where tau
has '-' (as round21/mine/count21_4.py).
usage: count23_4.py look23.best.json"""
import json, sys, time
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
J = json.load(open(sys.argv[1])); B0, L, chi, tau = J['B'], J['L'], J['chi'], J['tau']; M = len(B0); assert M == 23 and L == 4849845
def crt(b, r4):          # the element of Z_4L that is b modulo L and r4 modulo 4
    for k in range(4):
        x = b + k * L
        if x % 4 == r4: return x
B4 = sorted(crt(b, (1 if chi[i] == '-' else 0) + (2 if tau[i] == '-' else 0)) for i, b in enumerate(B0))
print('chi %s\ntau %s' % (chi, tau))
print('the multiset on Z_%d: %s' % (4 * L, B4)); print('   modulo 4: %s' % [b % 4 for b in B4])
assert sorted(b % L for b in B4) == sorted(B0)
for n, name in ((L, 'modulo L = %d' % L), (2 * L, 'modulo 2L = %d' % (2 * L)), (4 * L, 'on Z_4L = Z_%d' % (4 * L))):
    t0 = time.time(); cnt, first, bad = exactn.count([b % n for b in B4], n)
    print('%s: %d bad signings of %d (exact, by exactn.count); first bad at the divisor: %s; %d s' % (name, cnt, 1 << M, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
