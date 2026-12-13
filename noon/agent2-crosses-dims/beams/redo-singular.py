# redo-singular.py : the pairs that beamall.py left "singular" are done again with another large prime in place of 2^31 - 1.
# Why they arise: modulo 2^31 - 1 the number 2 has order 31, so -2 is a 62nd root of one there, and for a side h with 31 dividing h + 1 the
# path's neighbour sum has the eigenvalue (-2) + (-2)^(-1) = -5/2 modulo that prime; with two such sides and K = 4 (a = 5) the matrix of (5)
# has the eigenvalue 5 - 5/2 - 5/2 = 0 modulo 2^31 - 1.  Over the whole numbers it is not singular (5 plus two numbers above -2 each is not 0).
import glob, re, sys
sys.path.insert(0, '/home/agent2/crosses-dims/beams'); import beamall as B
OTHER = 2147483629
assert B.isprime(OTHER) and B.isprime(B.PI) and pow(2, 31, B.PI) == 1 and all(pow(2, d, OTHER) != 1 for d in range(1, 2000))
todo = []
for f in sorted(glob.glob('/home/agent2/crosses-dims/beams/beamall-*.out')):
    for line in open(f, encoding='utf-8'):
        m = re.match(r'K = (\d+), smaller side (\d+): .*? not refuted: (.*)$', line)
        if not m: continue
        for c, h, seen in re.findall(r'(\d+)x(\d+) (\{[^}]*\})', m.group(3)):
            assert int(c) == int(m.group(2)); todo.append((int(m.group(1)), int(c), int(h), seen))
print('pairs left by beamall.py: %d; by degree: %s' % (len(todo), {K: sum(1 for t in todo if t[0] == K) for K in sorted(set(t[0] for t in todo))}))
B.PI = OTHER; still = []; other = []; biggest = 0; redone = 0
for K, c, h, seen in todo:
    if "'singular'" not in seen: other.append((K, c, h, seen)); continue          # left for another reason: not redone here
    redone += 1
    p, seen2 = B.settle(c, h, K)
    if p is None: still.append((K, c, h, seen2))
    else: biggest = max(biggest, p)
    print('K = %d, %d x %d: with the prime %d in place of 2^31 - 1: %s' % (K, c, h, OTHER, ('refuted by p = %d' % p) if p else ('NOT refuted: %s' % seen2)), flush=True)
print('pairs that were singular modulo 2^31 - 1, done again modulo %d: %d; of these still not refuted: %s; the largest prime p used here: %d' % (OTHER, redone, [(K, c, h) for K, c, h, _ in still] or 'none', biggest))
print('pairs left by beamall.py for another reason (the equations HAVE a whole-numbered solution in the range for every prime tried): %s' % (['K = %d, %d x %d: %s' % x for x in other] or 'none'))
