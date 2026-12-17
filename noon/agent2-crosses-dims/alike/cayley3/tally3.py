"""cubic/tally3.py : every graph of the cubic census at the multiples of 14 up to 2016 points (the table of members), with what each way said
of it, read from the ways' own print-outs in this folder:
   T  the plain test of the eigenvalues (collect3.py: passed-final.tsv): a graph that does not pass has no filling (floating point);
   S  the CP-SAT solver on those that pass (cpsat-list3.py: cpsat-final.part*.tsv): A PERFECT PACKING (found and checked from the
      definition), NONE (infeasible), or NOT DECIDED;
   K  my own exhaustive search, which uses neither the test nor the solver, on EVERY graph (colour-list.py and its two variants:
      colour*-*.part*.tsv; a later print-out's verdict replaces an earlier NOT DECIDED): A PERFECT PACKING (checked from the
      definition), NONE (the whole tree searched), or NOT DECIDED;
   X  the test of the eigenvalues made exact (exact3.py: exact-final.tsv), on the graphs that K left undecided: NONE when the determinant
      of A^2 + 2A - I is not 0 modulo a prime (no floating point).
A graph is FILLED when a way found a filling, NOT FILLED when it fails the test or an exhaustive way says none, UNDECIDED otherwise.
The tally STOPS if two ways contradict each other on a graph (a filling where the test fails, or a filling by one way and NONE by
another).  It counts apart the graphs on which the pair (T, S) and the search K have BOTH given a verdict.
Unlike in the census with four neighbours, fillings are expected here."""
import glob
H = '/home/agent2/cayley-census/cubic/'; CAP = 2016; L = {}
for l in open(H + 'members.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) == 5 and p[0].isdigit(): L[int(p[0])] = int(p[2])
keys = [(n, k) for n in sorted(L) if n % 14 == 0 and n <= CAP for k in range(1, L[n] + 1)]; num = lambda f: int(f.split('/')[-1][len('cubiccay_'):-3])
P = {(num(l.split('\t')[0]), int(l.split('\t')[1])) for l in open(H + 'passed-final.tsv', encoding='utf-8') if l.strip()}; assert P <= set(keys)
W = {'A PERFECT PACKING': 'YES', 'NONE': 'NO', 'NOT DECIDED': 'not decided', 'NOT SHOWN': 'not decided'}; S = {}; K = {}; X = {}
def read(pattern, D):
    for f in sorted(glob.glob(H + pattern)):
        for l in open(f, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) == 5 and p[3] in W:
                k = (num(p[0]), int(p[1])); v = W[p[3]]
                if D.get(k) in ('YES', 'NO'): assert v == 'not decided' or v == D[k], ('ONE WAY CONTRADICTS ITSELF', k)
                else: D[k] = v
read('cpsat-final.part*.tsv', S); read('colour*-*.part*.tsv', K); read('exact-final.tsv', X); assert set(S) <= P and set(K) <= set(keys) and set(X) <= set(keys) and 'YES' not in X.values()
out = open(H + 'tally.tsv', 'w', encoding='utf-8'); out.write('points\tline\tpasses the test\tsolver\town search\texact test\tverdict\n'); filled = []; none = []; und = []; clash = []; both = 0; kmiss = []; smiss = []; xmiss = []
for k in keys:
    t = k in P; s = S.get(k, '-'); c = K.get(k, '-'); x = X.get(k, '-'); yes = s == 'YES' or c == 'YES'; no = (not t) or s == 'NO' or c == 'NO' or x == 'NO'
    if yes and no: clash.append((k, t, s, c))
    first = (not t) or s in ('YES', 'NO'); second = c in ('YES', 'NO') or x == 'NO'; both += first and second
    if c not in ('YES', 'NO'): kmiss.append(k)
    if not second: xmiss.append(k)
    if t and s not in ('YES', 'NO'): smiss.append(k)
    (filled if yes else (none if no else und)).append(k)
    out.write('%d\t%d\t%s\t%s\t%s\t%s\t%s\n' % (k[0], k[1], 'yes' if t else 'no', s, c, x, 'FILLED' if yes else ('NOT FILLED' if no else 'UNDECIDED')))
out.close(); assert not clash, ('TWO WAYS CONTRADICT EACH OTHER', clash[:3])
byn = {}
for k in filled: byn[k[0]] = byn.get(k[0], 0) + 1
print('graphs at the multiples of 14 up to %d points: %d; pass the test of the eigenvalues: %d' % (CAP, len(keys), len(P)))
print('FILLED: %d; NOT FILLED: %d; UNDECIDED: %d %s' % (len(filled), len(none), len(und), und[:12]))
print('filled, by number of points: %s' % sorted(byn.items()))
print('fillings by the solver: %d; by my own search: %d; by both: %d' % (sum(1 for k in filled if S.get(k) == 'YES'), sum(1 for k in filled if K.get(k) == 'YES'), sum(1 for k in filled if S.get(k) == 'YES' and K.get(k) == 'YES')))
print('verdicts of both ways (the test in floating point with the solver; my own search, or the exact test where it left a graph undecided): %d of %d' % (both, len(keys)))
print('without a verdict of my own search: %d %s, of which the exact test settles %d; without either: %d; passing the test without a verdict of the solver: %d' % (len(kmiss), kmiss[:40], sum(1 for k in kmiss if X.get(k) == 'NO'), len(xmiss), len(smiss)))
open(H + 'filled.tsv', 'w', encoding='utf-8').write(''.join('%d\t%d\n' % k for k in sorted(filled))); open(H + 'undecided.tsv', 'w', encoding='utf-8').write(''.join('%d\t%d\n' % k for k in sorted(und)))
