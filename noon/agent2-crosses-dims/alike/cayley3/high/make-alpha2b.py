"""cubic/high/make-alpha2b.py : alpha2b.py from alpha3b.py: the same search by letters in the OTHER eigenspace, that of the needed number -1,
for the graphs whose eigenspace of -1 - sqrt 2 is too large and whose eigenspace of -1 is small.
If the graph is filled, with A, B, C the points that are centres in the first, the middle and the third layer, then the vector
      g = (1 on A, -1 on C, 0 elsewhere)
satisfies (Adj + 1) g = 0 (a point of A has one neighbour in C and none in A; a point that is no centre has one neighbour in A and
one in C; a point of B has neither): g is a vector of the eigenspace of -1 whose every entry is one of the letters -1, 0, 1, and
it is not the zero vector (A is not empty).  Conversely g gives the filling back: A and C are read off; a point with entry 0 that
has a neighbour in A or in C is no centre; the others with entry 0 are B.  So ALL fillings are found by going through the
vectors of that eigenspace with letters only (3^m tries, m its multiplicity; meeting in the middle above m = 10), and each
candidate is CHECKED FROM THE DEFINITION.  If none passes, the graph has no filling.  Floating point for the eigenspace.
All patterns are asserted; alpha3b.py is not changed."""
H = '/home/agent2/cayley-census/cubic/high/'; s = open(H + 'alpha3b.py', encoding='utf-8').read()
i = s.index('def finish(nbr, g):'); j = s.index('def vectors(A, maxlog):')
FINISH = '''def finish(nbr, g):
    """the vector's A (entry 1) and C (entry -1); the points with entry 0 are no centre if they have a neighbour in A or C, and B otherwise; None unless that is a filling by the definition"""
    n = len(nbr); kind = [int(np.argmin(np.abs(L - x))) for x in g]          # 0 is C, 1 is entry 0, 2 is A
    if 2 not in kind: return None          # (the zero vector, or one without A: no filling has an empty first layer)
    code = sorted([(v, 1) for v in range(n) if kind[v] == 2] + [(v, 3) for v in range(n) if kind[v] == 0] + [(v, 2) for v in range(n) if kind[v] == 1 and all(kind[u] == 1 for u in nbr[v])])
    return code if check(nbr, 3, code) else None
'''
t = s[:i] + FINISH + s[j:]
reps = [
 ('"""cubic/high/alpha3b.py LIST OUT [MAXLOG] [PART OF] :', '"""cubic/high/alpha2b.py LIST OUT [MAXLOG] [PART OF] : alpha3b.py turned to the eigenspace of -1, with the letters -1, 0, 1 (1 on the centres of the first layer, -1 on\nthose of the third); every vector with letters only is finished and checked from the definition (see make-alpha2b.py).  alpha3b.py\'s head follows.\ncubic/high/alpha3b.py LIST OUT [MAXLOG] [PART OF] :'),
 ("R2 = math.sqrt(2); LAM = -1 - R2; ALPHA = (2 + R2) / (4 + R2); LETTERS = [0.0, 1.0, R2]; L = np.array(LETTERS); TOL = 1e-6", "R2 = math.sqrt(2); LAM = -1.0; ALPHA = 0.0; LETTERS = [-1.0, 0.0, 1.0]; L = np.array(LETTERS); TOL = 1e-6"),
 ("os.makedirs(H + 'found-alpha', exist_ok=True)", "os.makedirs(H + 'found-alpha2', exist_ok=True)"),
 ("open(H + 'found-alpha/%s.line-%d.h-3.packing.json'", "open(H + 'found-alpha2/%s.line-%d.h-3.packing.json'"),
 ("    if m == 0: return 0, []          # (the needed number is no eigenvalue: only the constant is left, and it is no letter)", "    if m == 0: return 0, []          # (the needed number is no eigenvalue: only the zero vector is left, and it gives no filling)"),
]
for a, b in reps: assert t.count(a) == 1, a[:70]
for a, b in reps: t = t.replace(a, b)
assert 'ALPHA * (1 - M.sum(axis=1))' in t          # (the constant part is zero here: alpha is 0)
compile(t, 'alpha2b.py', 'exec'); open(H + 'alpha2b.py', 'w', encoding='utf-8').write(t); print('alpha2b.py written (%d characters)' % len(t))
