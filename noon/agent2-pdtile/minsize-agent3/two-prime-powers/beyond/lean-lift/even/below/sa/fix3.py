s = open('salib.py').read()
add = '''

# ---------------------------------------------------------------- Lemma A6: independent places pay
_BT = {}


def btop_table(p, rmax):
    """BT[R][N] >= prod of c(n) over the s = min(p-1, N) largest of N classes (each >= 1 element)
    that hold R elements in all (N <= R <= rmax); exact fractions."""
    if p in _BT and _BT[p][0] >= rmax:
        return _BT[p][1]
    s = p - 1
    # Bj[t][j][A]: largest product of M(n_i) over j parts >= t with sum A
    Bs = {}
    Ball1 = None
    for t in range(1, rmax // s + 1):
        prev = [M(A) if A >= t else 0 for A in range(rmax + 1)]
        levels = [None, prev]
        for j in range(2, s + 1):
            cur = [0] * (rmax + 1)
            for A in range(j * t, rmax + 1):
                b = 0
                for n in range(t, A - (j - 1) * t + 1):
                    y = M(n) * prev[A - n]
                    if y > b:
                        b = y
                cur[A] = b
            prev = cur
            levels.append(prev)
        Bs[t] = prev
        if t == 1:
            Ball1 = levels
    BT = [[None] * (rmax + 1) for _ in range(rmax + 1)]
    for R in range(1, rmax + 1):
        for N in range(1, R + 1):
            if N < s:
                BT[R][N] = F(Ball1[N][R], 2 ** R)
                continue
            best = F(0)
            for t in range(1, rmax // s + 1):
                A = max(s * t, R - (N - s) * t)
                if A > R - (N - s):
                    break
                v = F(Bs[t][A], 2 ** A)
                if v > best:
                    best = v
            BT[R][N] = best
    _BT[p] = (rmax, BT)
    return BT


def new_term_k(pat, m, k, rmax=MMAX):
    """Lemma A6 with S = the p-1 largest classes of the cell with the most elements (p = 5 or 7 only)."""
    (p, jp), (q, jq) = pat
    if p not in (5, 7):
        return None
    g = p * q
    r1 = rho1_table(p, q)
    BT = btop_table(p, rmax)
    e0 = Emin(pat, k)
    Rs = -(-m // k)
    best = F(0)
    for Ns in range(1, min(g, m - 2 * (k - 1)) + 1):
        s = min(p - 1, Ns)
        ex = max(e0, r1[Ns] + k - 2) + 1 - s
        assert ex >= 0
        v = F(1, 2 ** ex) * BT[max(Ns, Rs)][Ns]
        if v > best:
            best = v
    return best
'''
s = s.replace("\n\nTAIL = F(574", add + "\n\nTAIL = F(574")
old = '''        for h, (e, N) in byh.items():
            w = F(1, 2 ** e)
            if mode == 'J':
                w = min(w, W_J(p, q, k))
            v = w * c(h)
            if v > best[0]:
                best = (v, k, N)
    return best'''
new = '''        bk = (F(0), k, None)
        for h, (e, N) in byh.items():
            w = F(1, 2 ** e)
            if mode == 'J':
                w = min(w, W_J(p, q, k))
            v = w * c(h)
            if v > bk[0]:
                bk = (v, k, N)
        if refine:
            nk = new_term_k(pat, m, k, rmax)
            if nk is not None and nk < bk[0]:
                bk = (nk, k, 'A6')
        if bk[0] > best[0]:
            best = bk
    return best'''
assert old in s
s = s.replace(old, new)
s = s.replace("def two_prime_term(pat, m, mode):", "def two_prime_term(pat, m, mode, refine=True, rmax=MMAX):")
open('salib.py', 'w').write(s)

t = open('sanum.py').read()
old = '''            tC = L.two_prime_term(x, m, 'C')
            tJ = L.two_prime_term(x, m, 'J')'''
new = '''            tC = L.two_prime_term(x, m, 'C', REFINE, RM)
            tJ = L.two_prime_term(x, m, 'J', REFINE, RM)'''
assert old in t
t = t.replace(old, new)
t = t.replace("mlow, mhigh = int(sys.argv[1]), int(sys.argv[2])", "mlow, mhigh = int(sys.argv[1]), int(sys.argv[2])\nREFINE = (len(sys.argv) < 4 or sys.argv[3] != 'plain')\nTAG = '' if REFINE else '-plain'\nprint('Lemma A6 used:', REFINE)")
t = t.replace("json.dump(rows, open('sanum-%d-%d.json' % (mlow, mhigh), 'w'))", "json.dump(rows, open('sanum%s-%d-%d.json' % (TAG, mlow, mhigh), 'w'))")
open('sanum.py', 'w').write(t)
