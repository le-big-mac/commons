"""cubic/high/tally5000.py [DIR] : every graph of the cubic census at the multiples of 14 ABOVE 2016 points (the table of members), with what
each way said of it, read from the ways' own print-outs in DIR (this folder by default):
   K  my own exhaustive search (colour-list.py through work5.py: colour/chunk-*.tsv; a limit of nodes): A PERFECT PACKING (checked
      from the definition), NONE (the whole tree searched), NOT DECIDED;
   T  the plain test of the eigenvalues in floating point (sieve-list3.py: eigen-*.tsv), run on what K left undecided (and on
      whatever else a list names): PASSES or does not pass (then no filling);
   S  the CP-SAT solver (cpsat-list3.py: cpsat-*.tsv), run on what passes T among those (and on whatever else a list names):
      A PERFECT PACKING (checked from the definition), NONE (infeasible), NOT DECIDED;
   L  the alphabet search (alpha3.py: alpha-*.tsv), added after the sheet was sealed for the graphs that pass T (the solver needs
      a minute or more for each of them): A PERFECT PACKING (checked from the definition), NONE (no vector with letters only
      leads to a filling; floating point), NOT DECIDED (too many tries).
A graph is FILLED when a way found a filling, NOT FILLED when K, S or L says NONE or it does not pass T, UNDECIDED otherwise.
The tally STOPS if two ways contradict each other (a filling where another way says none or the test fails), and, unless DIR is a
made-up ruler's (it then holds a file `ruler`), if K has no line for some graph of the table.
Writes tally.tsv (points, line, K, T, S, verdict) and prints the counts."""
import glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; D = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else HERE; ruler = os.path.exists(D + 'ruler')
L = {}
for l in open(HERE + '../members.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) == 5 and p[0].isdigit(): L[int(p[0])] = int(p[2])
num = lambda f: int(f.split('/')[-1][len('cubiccay_'):-3]); W = {'A PERFECT PACKING': 'YES', 'NONE': 'NO', 'NOT DECIDED': 'not decided', 'PASSES': 'passes', 'does not pass': 'NO'}
def read(pattern):
    R = {}
    for f in sorted(glob.glob(D + pattern)):
        for l in open(f, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 5 and p[3] in W:
                k = (num(p[0]), int(p[1])); v = W[p[3]]
                if R.get(k) in ('YES', 'NO', 'passes'): assert v == 'not decided' or v == R[k], ('ONE WAY CONTRADICTS ITSELF', k, f)
                else: R[k] = v
    return R
K = read('colour/chunk-*.tsv'); T = read('eigen-*.tsv'); S = read('cpsat-*.tsv'); A = read('alpha-*.tsv')
keys = sorted(K) if ruler else [(n, k) for n in sorted(L) if n % 14 == 0 and n > 2016 for k in range(1, L[n] + 1)]
missing = [k for k in keys if k not in K]; assert not missing, ('MY OWN SEARCH HAS NO LINE FOR %d GRAPHS' % len(missing), missing[:5])
assert set(K) <= set(keys) and set(T) <= set(keys) and set(S) <= set(keys) and set(A) <= set(keys)
out = open(D + 'tally.tsv', 'w', encoding='utf-8'); out.write('points\tline\town search\ttest of the eigenvalues\tsolver\tverdict\talphabet search\n'); cnt = {'FILLED': 0, 'NOT FILLED': 0, 'UNDECIDED': 0}; clash = []; byn = {}; kund = 0; two = 0
for k in keys:
    c = K[k]; t = T.get(k, '-'); s = S.get(k, '-'); a = A.get(k, '-'); yes = c == 'YES' or s == 'YES' or a == 'YES'; no = c == 'NO' or t == 'NO' or s == 'NO' or a == 'NO'
    if yes and no: clash.append((k, c, t, s, a))
    v = 'FILLED' if yes else ('NOT FILLED' if no else 'UNDECIDED'); cnt[v] += 1; kund += c == 'not decided'; two += (c in ('YES', 'NO')) and (t == 'NO' or s in ('YES', 'NO') or a in ('YES', 'NO'))
    if yes: byn[k[0]] = byn.get(k[0], 0) + 1
    out.write('%d\t%d\t%s\t%s\t%s\t%s\t%s\n' % (k[0], k[1], c, t, s, v, a))
out.close(); assert not clash, ('TWO WAYS CONTRADICT EACH OTHER', clash[:3])
print('graphs at the multiples of 14 above 2016 points: %d%s' % (len(keys), ' (A MADE-UP RULER)' if ruler else ''))
print('FILLED: %d; NOT FILLED: %d; UNDECIDED: %d' % (cnt['FILLED'], cnt['NOT FILLED'], cnt['UNDECIDED']))
print('filled, by number of points: %s' % sorted(byn.items()))
print('my own search left undecided: %d; of those, the test of the eigenvalues refutes %d, the solver decides %d, the alphabet search %d (with a filling: %d)' % (kund, sum(1 for k in keys if K[k] == 'not decided' and T.get(k) == 'NO'), sum(1 for k in keys if K[k] == 'not decided' and T.get(k) != 'NO' and S.get(k) in ('YES', 'NO')), sum(1 for k in keys if K[k] == 'not decided' and T.get(k) != 'NO' and A.get(k) in ('YES', 'NO')), sum(1 for k in keys if K[k] == 'not decided' and A.get(k) == 'YES')))
print('graphs with a verdict of my own search AND of a second way (the test fails, or the solver decides): %d' % two)
