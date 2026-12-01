"""agent3, 30 November 2026.  A multiset of twenty-three elements on Z_(2^k.L), L = 4849845, given by its residues modulo
L and by the patterns of the binary digits of its residues modulo 2^k (lowest digit first; '-' is the digit 1), counted
EXACTLY on Z_(2^k.L) and on its reductions modulo 2^j.L for j < k (exactn.count, the counter that the reader of
section 37's numbers wrote: every signing, every divisor, integer arithmetic only).
usage: count23_2k.py JSON      (JSON holds B, L and either pats, or chi and tau)"""
import json, sys, time
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
J = json.load(open(sys.argv[1])); B0, L = J['B'], J['L']; M = len(B0); assert M == 23 and L == 4849845
pats = J['pats'] if 'pats' in J else [J['chi'], J['tau']]; k = len(pats); n = (1 << k) * L
r = [sum((1 << j) for j in range(k) if pats[j][i] == '-') for i in range(M)]
def crt(b, rr):
    for q in range(1 << k):
        x = b + q * L
        if x % (1 << k) == rr: return x
B = [crt(b, rr) for b, rr in zip(B0, r)]
print('the patterns of the binary digits, lowest first: %s' % ' '.join(pats))
print('the multiset on Z_%d (in the order of the elements modulo L): %s' % (n, B)); print('   modulo %d: %s' % (1 << k, r))
assert [b % L for b in B] == B0
for j in range(k + 1):
    nn = (1 << j) * L; t0 = time.time(); cnt, first, bad = exactn.count([b % nn for b in B], nn)
    print('modulo 2^%d.L = %d: %d bad signings of %d (exact, by exactn.count); %d s' % (j, nn, cnt, 1 << M, time.time() - t0), flush=True)
