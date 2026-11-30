"""Referee's tests of Lemma S17: multisets of seventeen elements with a prescribed 3-split; N, II, III from the
definition (refcount.py) held against the columns of the table as recomputed by rows_mine.py's formulas; the quoted
numbers nu, nu', b held against the derived multisets (classes, pairs of classes) of every multiset.
usage: rowtest.py MODE SEED SECONDS [SPLITS]"""
import sys, time, random
import numpy as np
from math import comb
from refcount import Count, analyse, divisors, v3, split3
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654}
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34}
nu = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204}
for r, v in nup.items(): nu[r] = comb(r, r // 2) + v
NB = 4448
def cols(s):
    """(N, II, III, kind): the columns of the table, from the proof's formulas; II is for II outside N when kind = 'two'"""
    if len(s) == 1: return (NB, 0, 0, 'one')
    if len(s) == 2: return (NB, 0, 0 if s[1] == 1 else b[s[0]] * b[s[1]], 'two')
    a, bb, c = s; III = b[a] * b[bb] * b[c]
    if c == 1: return (NB, 2 * (nu[a + 1] // 2) * (nu[bb + 1] // 2), III, 'three')
    odd = [x for x in s if x % 2]
    if len(odd) == 3:
        M = sum(comb(a, (a + t) // 2) * comb(bb, (bb + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
        return (NB, M + nup[a + bb] * 2 ** c + nup[a + c] * 2 ** bb + nup[bb + c] * 2 ** a, III, 'three')
    o = odd[0]; ev = [x for x in s if x % 2 == 0]
    return (NB, min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0]), III, 'three')
SPLITS = [(17,)] + [(a, 17 - a) for a in range(16, 8, -1)] + [(a, bb, 17 - a - bb) for a in range(15, 5, -1) for bb in range(a, 0, -1) if 0 < 17 - a - bb <= bb]
assert len(SPLITS) == 33
BRIEF = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
def crt(res):
    """res: list of (residue, modulus), pairwise coprime moduli"""
    x, M = 0, 1
    for r, q in res:
        k = ((r - x) * pow(M, -1, q)) % q
        x += M * k; M *= q
    return x % M, M
def sub_bad(B, n, ks):
    """bad signings (all divisors) and N (divisors prime to 3) of the sub-multiset with positions ks: (Count, all, N)"""
    C = Count([B[k] for k in ks], n); ds = divisors(n)
    allb = C.all_bad(ds); N = C.all_bad([d for d in ds if d % 3])
    return C, allb, N
def sums_nonzero(C, mask):
    idx = np.nonzero(mask)[0]
    if len(idx) == 0: return 0
    return 2 * int((C.signs(idx).sum(axis=1) != 0).sum())
STAT = {}; FAIL = []; DER = {}
def fail(what, B, n, res): FAIL.append((what, list(B), n, res)); print('FAILURE', what, B, n, res, flush=True)
def check(B, n, tag, derived=True):
    res, C, sets, classes = analyse(B, n)
    s = res['split']
    if res['false_pos']: print('note: filter passed', res['false_pos'], 'pairs that the exact step rejected', B, n)
    if res['mid_outside_N']: fail('Lemma T first case: bad at 3^j e, j < j0, not in N', B, n, res)
    if res['total'] > 17394: fail('REFUTATION: more than 17394', B, n, res)
    if res['N'] > NB: fail('N above 4448', B, n, res)
    st = STAT.setdefault(s, dict(n=0, total=0, II=0, IIoutN=0, III=0, N=0, best=None))
    st['n'] += 1
    for k in ('total', 'II', 'IIoutN', 'III', 'N'):
        if res[k] > st[k]:
            st[k] = res[k]
            if k == 'total': st['best'] = (list(B), n, tag)
    if s == (15, 1, 1): return res
    N_, II_, III_, kind = cols(s)
    if res['total'] > N_ + II_ + III_: fail('REFUTATION of a row: total above the row', B, n, res)
    if kind == 'two':
        if res['IIoutN']: fail('two classes: II not inside N', B, n, res)
    elif kind == 'three':
        if res['II'] > II_: fail('II above its column', B, n, res)
    if res['III'] > III_: fail('III above its column', B, n, res)
    if s in ((17,), (16, 1), (14, 2, 1)) and res['total'] != res['N']: fail('Bad is not N', B, n, res)
    if 1 in s and res['III']: fail('III not empty with a class of one', B, n, res)
    if derived and len(s) > 1:
        # the classes against b(r); III inside the product; pairs of classes against nu, nu'
        subs = []
        for ks in classes:
            Cc, allb, Nc = sub_bad(B, n, ks); r = len(ks); cnt = 2 * int(allb.sum()); subs.append((ks, Cc, allb))
            D = DER.setdefault(('Bad of a class', r), [0, 0]); D[0] += 1; D[1] = max(D[1], cnt)
            if r <= 15 and cnt > b[r]: fail('class of %d elements with more than b(r) bad signings' % r, [B[k] for k in ks], n, cnt)
        idx = np.nonzero(sets['III'])[0]
        if len(idx):
            E = C.signs(idx)
            for ks, Cc, allb in subs:
                sub = E[:, ks] * E[:, ks[0]:ks[0] + 1]
                if len(ks) == 1: fail('III with a class of one', B, n, res); continue
                code = ((1 - sub[:, 1:]) / 2) @ (2.0 ** np.arange(len(ks) - 1))
                if not allb[code.astype(np.int64)].all(): fail('III: a restriction to a class is not bad for the class', B, n, res)
        for i in range(len(classes)):
            for j in range(i + 1, len(classes)):
                ks = classes[i] + classes[j]; r = len(ks)
                if r > 15: continue
                Cc, allb, Nc = sub_bad(B, n, ks)
                if r % 2:
                    cnt = 2 * int(Nc.sum()); D = DER.setdefault(('N of two classes together', r), [0, 0]); D[0] += 1; D[1] = max(D[1], cnt)
                    if cnt > nu[r]: fail('N of %d elements above nu' % r, [B[k] for k in ks], n, cnt)
                else:
                    cnt = sums_nonzero(Cc, Nc); D = DER.setdefault(("N' of two classes together", r), [0, 0]); D[0] += 1; D[1] = max(D[1], cnt)
                    if cnt > nup[r]: fail("N' of %d elements above nu'" % r, [B[k] for k in ks], n, cnt)
    return res
# ---------------- generators
def shape(rnd, r, q):
    opts = [[r]] * 2
    if r >= q: opts += [[r - q + 1] + [1] * (q - 1)] * 4
    if r - q - 1 >= 1: opts += [[r - q - 1, 3] + [1] * (q - 2)]
    if q == 5 and r >= 10 and r % 2 == 0:
        for _ in range(3):
            p = [2] * 5
            for _ in range((r - 10) // 2): p[rnd.randrange(5)] += 2
            opts.append(p)
    if q == 5 and r % 2 == 1 and r >= 5:
        p = [1] * 5
        for _ in range((r - 5) // 2): p[rnd.randrange(5)] += 2
        opts += [p, p]
    if q == 7 and r >= 14:
        p = [2] * 7
        for _ in range(r - 14): p[rnd.randrange(7)] += 1
        opts.append(p)
    k = rnd.randint(2, min(q, r)) if r >= 2 else 1
    p = [1] * k
    for _ in range(r - k): p[rnd.randrange(k)] += 1
    opts.append(p)
    if r >= 3: opts += [[r - 1, 1], [r - 2, 2], [r - 2, 1, 1]]
    return sorted(rnd.choice(opts), reverse=True)
def lay(rnd, elems, q, order_base):
    """residues modulo q for elems, by a random shape; singles and small classes at the end of an order related to order_base"""
    r = len(elems)
    if rnd.random() < 0.5: order = [e for e in order_base if e in elems]
    else:
        order = list(elems); rnd.shuffle(order)
    if rnd.random() < 0.5:
        k = rnd.randrange(r); order = order[k:] + order[:k]
    sh = shape(rnd, r, q); labs = rnd.sample(range(q), len(sh)); out = {}; pos = 0
    for size, lab in zip(sh, labs):
        for e in order[pos:pos + size]: out[e] = lab
        pos += size
    return out
def gen3(rnd, split):
    """residues modulo 3^a with the split at level j0 and sub-splits below; returns (r3 list, a, classes)"""
    m = 17
    if len(split) == 1:
        a = rnd.choice([0, 1, 2]); return [1] * m, a, [list(range(m))]
    a = rnd.choice([1, 2, 2, 3, 3]); j0 = rnd.randint(1, a)
    perm = list(range(m)); rnd.shuffle(perm); labs = [0, 1, 2]; rnd.shuffle(labs)
    r3 = [0] * m; classes = []; pos = 0
    def deepen(L, level):
        if level > a or len(L) < 2: return
        c = len(L); menu = [[c], [c]]
        if c >= 3: menu += [[c - 2, 1, 1]] * 3
        if c >= 4: menu += [[c - 3, 2, 1], [c - 2, 2]]
        if c >= 5: menu += [[c - 4, 2, 2], [c - 4, 3, 1]]
        if c == 3: menu += [[1, 1, 1]] * 3
        if c == 2: menu += [[1, 1]]
        sh = rnd.choice(menu); L = list(L); rnd.shuffle(L); dig = [0, 1, 2]; rnd.shuffle(dig); p = 0
        for size, dg in zip(sh, dig):
            for e in L[p:p + size]: r3[e] += dg * 3 ** (level - 1)
            deepen(L[p:p + size], level + 1); p += size
    for t, c in enumerate(split):
        L = perm[pos:pos + c]; pos += c; classes.append(L)
        for e in L: r3[e] = labs[t] * 3 ** (j0 - 1)
        deepen(L, j0 + 1)
    return r3, a, classes
def gen_built(rnd, split):
    m = 17
    r3, a, classes = gen3(rnd, split)
    kind = rnd.choice(['brief', 'brief', 'shape', 'dup', 'dup', 'dup', 'dupq'])
    primes = rnd.choice([[5, 7, 11, 13, 17]] * 3 + [[5, 7, 11, 13], [5, 7, 11], [5, 7]])
    rq = {q: [0] * m for q in primes}
    base = list(range(m)); rnd.shuffle(base)
    if kind == 'brief':
        sig = list(range(m)); rnd.shuffle(sig)
        for q in primes:
            for e in range(m): rq[q][e] = BRIEF[sig[e]] % q
    elif kind == 'shape':
        for q in primes:
            lab = lay(rnd, list(range(m)), q, base)
            for e in range(m): rq[q][e] = lab[e]
    else:
        # anchor: the largest class, alone or with one element or with a whole other class; the rest copies elements of the anchor
        A = list(classes[0])
        if len(classes) > 1:
            t = rnd.randrange(1, len(classes)); mode = rnd.choice(['none', 'one', 'one', 'whole', 'whole'])
            if mode == 'one': A.append(rnd.choice(classes[t]))
            elif mode == 'whole' and len(classes[0]) + len(classes[t]) <= 16: A += classes[t]
        rest = [e for e in range(m) if e not in A]
        anchor_el = A[-1]
        for q in primes:
            lab = lay(rnd, A, q, base)
            for e in A: rq[q][e] = lab[e]
        for e in rest:
            src = anchor_el if rnd.random() < 0.7 else rnd.choice(A)
            for q in primes:
                if kind == 'dupq' and rnd.random() < 0.3: rq[q][e] = rnd.randrange(q)
                else: rq[q][e] = rq[q][src]
    B = []; n = 3 ** a
    for q in primes: n *= q
    for e in range(m):
        x, M = crt([(r3[e] % 3 ** a, 3 ** a)] + [(rq[q][e], q) for q in primes]) if a else crt([(rq[q][e], q) for q in primes])
        B.append(x)
    return B, n, kind
def report(mode, seed, t0):
    print('%s seed %d: seconds %.0f; multisets by 3-split (count; largest total met / row; II met / column; II outside N met; III met / column; N met):' % (mode, seed, time.time() - t0))
    tot = 0
    for s in SPLITS:
        st = STAT.get(s)
        if not st: print(' ', s, 'none'); continue
        tot += st['n']
        if s == (15, 1, 1): print(' ', s, st['n'], 'largest total', st['total']); continue
        N_, II_, III_, kind = cols(s)
        print(' ', s, st['n'], ' total', st['total'], '/', N_ + II_ + III_, ' II', st['II'], '/', II_ if kind == 'three' else '-', ' II outside N', st['IIoutN'], ' III', st['III'], '/', III_, ' N', st['N'], ' best:', st['best'])
    print('multisets:', tot, ' failures:', len(FAIL))
    print('derived multisets (kind, size): number, largest met, bound:')
    for k in sorted(DER):
        bd = b.get(k[1], '-') if k[0] == 'Bad of a class' else (nu[k[1]] if k[1] % 2 else nup[k[1]])
        print('  ', k, DER[k][0], DER[k][1], bd)
    for f in FAIL: print('FAILURE', f)
    sys.stdout.flush()
if __name__ == '__main__':
    mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    if mode == 'built':
        splits = [s for s in SPLITS if s != (15, 1, 1)]; i = 0
        while time.time() - t0 < secs:
            s = splits[i % len(splits)]; i += 1
            B, n, kind = gen_built(rnd, s)
            got = split3(B, n)[0]
            assert got == s or len(s) == 1, (s, got, B, n)
            check(B, n, kind)
        report(mode, seed, t0)
