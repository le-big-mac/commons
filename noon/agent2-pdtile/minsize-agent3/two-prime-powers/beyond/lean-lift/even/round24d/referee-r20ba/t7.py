"""U22's kind 17 inside the list (6,6,4,4,4), on Z_1785: A = C u P has the structure ((6,1^16); 0) of 17 with (16,1^6)
of 7 and every class of s elements modulo 5 holds (s-2)/2 of the six (so Exc(A) holds the two signings of kind 17);
P = two elements of A chosen at random; P' = P modulo 119, laid modulo 5 so that B is (6,6,4,4,4).
All clauses of Statements 1, 3, 4, 5, 6 asserted; the soft checks counted.  usage: t7.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf, extra

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
n = 1785
cnt = 0
stats = {}
soft = []
ntw = [0]
while time.time() - t0 < secs:
    sizes = [(6, 6, 4, 4, 2), (6, 4, 4, 4, 4)][cnt % 2]
    perm5 = [int(x) for x in rng.permutation(5)]
    x7 = [int(x) for x in rng.permutation(6) + 1]
    y17 = [int(x) for x in rng.permutation(16) + 1]
    A = []   # (class label, residue mod 7, residue mod 17)
    for lab, s in enumerate(sizes):
        nx = (s - 2) // 2
        for _ in range(nx):
            A.append((lab, x7.pop(), 0))
        for _ in range(s - nx):
            A.append((lab, 0, y17.pop()))
    assert not x7 and not y17 and len(A) == 22
    # P: two elements of A; with probability 1/2 forced inside one class
    while True:
        i1, i2 = [int(x) for x in rng.choice(22, size=2, replace=False)]
        if rng.integers(2) == 0 or A[i1][0] == A[i2][0]:
            break
    if cnt % 6 < 2:   # the class of two of A / a class holding one of the six and three others: the cases alpha, beta
        lab = 4 if sizes[4] == 2 else int(rng.integers(1, 5))
        mem = [k for k in range(22) if A[k][0] == lab]
        i1, i2 = [int(x) for x in rng.choice(mem, size=2, replace=False)]
    # P' joins: the class of two of A, or a class of four of A (not the six)
    if sizes == (6, 6, 4, 4, 2):
        labq = 4
    else:
        labq = A[i1][0] if (A[i1][0] == A[i2][0] and A[i1][0] != 0 and rng.integers(3) > 0) else int(rng.integers(1, 5))
    el = lambda t, r3: rc.crt([r3, perm5[t[0]], t[1], t[2]], [3, 5, 7, 17])
    C = [el(A[k], 0) for k in range(22) if k not in (i1, i2)]
    P = [el(A[i1], 1), el(A[i2], 1)]
    Pp = [el((labq, A[i1][1], A[i1][2]), 2), el((labq, A[i2][1], A[i2][2]), 2)]
    crossed = (cnt % 3 == 2) and A[i1][0] != A[i2][0]
    if crossed:   # D*'s lay: P' = P modulo 5 uncrossed, modulo 119 crossed; B is then not of the list: the frame only
        Pp = [el((A[i1][0], A[i2][1], A[i2][2]), 2), el((A[i2][0], A[i1][1], A[i1][2]), 2)]
        r = rf.analyse(C, P, Pp, n)
        cnt += 1
        st = stats.setdefault('crossed (B not of the list; the frame only)', dict(n=0, S=0, tw=0, exc=0, S1=0, S5=0, s1not5=0))
        st['n'] += 1; st['S'] = max(st['S'], r['S']); st['tw'] = max(st['tw'], r['twiceA'], r['twiceAp']); st['exc'] = max(st['exc'], r['ExcA'])
        ntw[0] += int(r['twiceA'] > 0 or r['twiceAp'] > 0)
        print('crossed | %s | B=%s' % (rf.line(r), C + P + Pp), flush=True)
        continue
    r = rf.analyse(C, P, Pp, n, lev5=1)
    fl = extra.soft(r, 1)
    cnt += 1
    if fl:
        soft.append((cnt, r['placement'], fl))
    X = r['_']
    S = X['S']
    s1 = int(X['sets']['A']['bad'][5][X['sets']['A']['map'](S)].sum())
    st = stats.setdefault(r['placement'], dict(n=0, S=0, tw=0, exc=0, S1=0, S5=0, s1not5=0))
    st['n'] += 1; st['S'] = max(st['S'], r['S']); st['tw'] = max(st['tw'], r['twiceA'], r['twiceAp']); st['exc'] = max(st['exc'], r['ExcA'])
    st['S1'] = max(st['S1'], s1); st['S5'] = max(st['S5'], r['S5']); st['s1not5'] += int(s1 > r['S5'])
    print('%s | S_1(A)=%d %s | B=%s' % (rf.line(r), s1, ('SOFT FAIL %s' % fl) if fl else '', C + P + Pp), flush=True)
for pl, st in sorted(stats.items()):
    print('SUMMARY %s: multisets %d, largest |S| %d, most values of eta twice %d, largest |Exc(A)| %d, largest |S_1| %d, largest |S_5| %d, multisets with |S_1| > |S_5|: %d' % (
        pl, st['n'], st['S'], st['tw'], st['exc'], st['S1'], st['S5'], st['s1not5']))
print('soft checks x1, x2, x3 (not in the text): %d multisets with a failure %s' % (len(soft), soft[:6]))
print('crossed multisets with a value of eta or eta\' taken twice: %d' % ntw[0])
print('ALL ASSERTIONS HELD on %d multisets with the kind 17 in A; %.0f s' % (cnt, time.time() - t0))
