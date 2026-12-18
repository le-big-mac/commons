"""sets.py NAME -- every Cayley graph with three neighbours of the group NAME (see groups.py), each once up to the group's symmetries.

A connection set is three elements, closed under inverses, that generate the group:
  kind I    three involutions {a, b, c};
  kind II   one involution and an element of order above 2 with its inverse {a, x, x^-1}.
Two sets that a symmetry of the group carries onto each other give the same graph, so each set is brought to a canonical form: one of its
involutions is moved by a conjugation onto the first involution of its class, and the rest is made least over every conjugation that
keeps that involution (and over the choice of the involution).  Sets that the field's symmetry carries onto each other are then joined.
The canonical form is tried in the program itself: every set is conjugated by elements taken at random and must come back to the same form.
Writes sets-NAME.json: a list of {kind, set (three elements, as numbers in the group's list), orders} and prints the counts."""
import sys, json, time
import numpy as np
sys.path.insert(0, '/home/agent2/cayley-census/cubic/suzuki')
import groups

def prepare(G):
    M, inv, order = G['M'], G['inv'], G['order']; N = len(inv)
    I = np.nonzero(order == 2)[0]; pos = np.full(N, -1, dtype=np.int32); pos[I] = np.arange(len(I))
    conj = lambda x, g: M[inv[g], M[x, g]]          # g^-1 x g  (x, g numbers or arrays of the same shape)
    allg = np.arange(N)
    CI = np.empty((len(I), N), dtype=np.int16)          # CI[u][g]: the place among the involutions of g^-1 I[u] g
    for u in range(len(I)): CI[u] = pos[conj(np.full(N, I[u]), allg)]
    assert (CI >= 0).all()
    rep = CI.min(axis=1)          # the first involution of u's class
    csize = int((CI[0] == 0).sum()) if rep[0] == 0 else None
    GT = [np.nonzero(CI[u] == rep[u])[0] for u in range(len(I))]          # the elements that move I[u] onto the first of its class
    return {'I': I, 'pos': pos, 'conj': conj, 'CI': CI, 'rep': rep, 'GT': GT}

def canon_I(Q, t3):
    """three places among the involutions -> the canonical form (a tuple)"""
    CI, rep, GT = Q['CI'], Q['rep'], Q['GT']; best = None
    for k in range(3):
        t = t3[k]; u, v = t3[(k + 1) % 3], t3[(k + 2) % 3]; g = GT[t]
        a, b = CI[u][g].astype(np.int64), CI[v][g].astype(np.int64); key = np.minimum(a, b) * 100000 + np.maximum(a, b); m = int(key.min())
        cand = (int(rep[t]), m // 100000, m % 100000)
        if best is None or cand < best: best = cand
    return best

def canon_II(G, Q, t, x):
    """a place among the involutions and an element of order above 2 -> the canonical form"""
    g = Q['GT'][t]; inv = G['inv']; c1 = Q['conj'](np.full(len(g), x), g); c2 = inv[c1]
    return (int(Q['rep'][t]), int(np.minimum(c1, c2).min()))

def generates(G, els):
    M = G['M']; N = len(G['inv']); seen = np.zeros(N, dtype=bool); seen[0] = True; front = np.array([0])
    while len(front):
        nxt = np.unique(M[front[:, None], np.array(els)[None, :]].ravel()); nxt = nxt[~seen[nxt]]; seen[nxt] = True; front = nxt
    return bool(seen.all())

def main(name):
    t0 = time.time(); G = groups.build(name); Q = prepare(G); I, rep, CI, GT = Q['I'], Q['rep'], Q['CI'], Q['GT']; N = len(G['inv']); nI = len(I); inv, order = G['inv'], G['order']
    reps = sorted(set(int(r) for r in rep)); print('%s: %d elements, %d involutions in %d classes (sizes %s)' % (name, N, nI, len(reps), [int((rep == r).sum()) for r in reps]))
    # kind I: every set holds an involution conjugate to a class's first; so sets {r, u, v} with r a class's first are enough
    formsI = {}
    for r in reps:
        others = [u for u in range(nI) if u != r]
        for i, u in enumerate(others):
            for v in others[i + 1:]:
                f = canon_I(Q, (r, u, v))
                if f not in formsI: formsI[f] = (r, u, v)
    # kind II
    formsII = {}; xs = [x for x in range(N) if order[x] > 2 and x <= inv[x]]
    for r in reps:
        for x in xs:
            f = canon_II(G, Q, r, x)
            if f not in formsII: formsII[f] = (r, x)
    print('up to conjugation: %d sets of three involutions, %d sets of an involution and an element with its inverse (%.0f s)' % (len(formsI), len(formsII), time.time() - t0))
    # the canonical form, tried: conjugate every set by elements taken at random
    rng = np.random.default_rng(3); M = G['M']; conj = Q['conj']; pos = Q['pos']
    for f, (r, u, v) in list(formsI.items())[:400]:
        for g in rng.integers(0, N, 3):
            t3 = tuple(int(pos[conj(I[t], int(g))]) for t in (r, u, v)); k = int(rng.integers(0, 3)); t3 = t3[k:] + t3[:k]; assert canon_I(Q, t3) == f, 'the canonical form of a set of involutions moved with the set'
    for f, (r, x) in list(formsII.items())[:400]:
        for g in rng.integers(0, N, 3):
            t = int(pos[conj(I[r], int(g))]); y = int(conj(x, int(g))); y = int(inv[y]) if rng.integers(0, 2) else y; assert canon_II(G, Q, t, y) == f, 'the canonical form of a set with one involution moved with the set'
    # join what the field's symmetry carries onto each other
    def join(forms, image):
        parent = {f: f for f in forms}
        def find(f):
            while parent[f] != f: parent[f] = parent[parent[f]]; f = parent[f]
            return f
        for f, s in forms.items():
            for a in G['auts']:
                g = image(a, s); assert g in forms, 'the image of a set under the field\'s symmetry is not in the list'
                fa, fb = find(f), find(g)
                if fa != fb: parent[max(fa, fb)] = min(fa, fb)
        return sorted(set(find(f) for f in forms))
    keepI = join(formsI, lambda a, s: canon_I(Q, tuple(int(pos[a[I[t]]]) for t in s))); keepII = join(formsII, lambda a, s: canon_II(G, Q, int(pos[a[I[s[0]]]]), int(a[s[1]])))
    out = []; ngen = [0, 0]
    for f in keepI:
        r, u, v = formsI[f]; els = [int(I[r]), int(I[u]), int(I[v])]
        if not generates(G, els): continue
        ngen[0] += 1; a, b, c = els; out.append({'kind': 'I', 'set': els, 'orders': sorted(int(order[M[p, q]]) for p, q in ((a, b), (a, c), (b, c))), 'order of abc': int(order[M[M[a, b], c]])})
    for f in keepII:
        r, x = formsII[f]; els = [int(I[r]), int(x), int(inv[x])]
        if not generates(G, els): continue
        ngen[1] += 1; out.append({'kind': 'II', 'set': els, 'orders': [int(order[x]), int(order[M[I[r], x]])]})
    json.dump({'group': name, 'elements': N, 'sets': out}, open('/home/agent2/cayley-census/cubic/suzuki/sets-%s.json' % name, 'w'))
    print('up to all symmetries: %d and %d; of these generate the group: %d and %d; in all %d Cayley graphs with three neighbours (%.0f s)' % (len(keepI), len(keepII), ngen[0], ngen[1], len(out), time.time() - t0))

if __name__ == '__main__': main(sys.argv[1])
