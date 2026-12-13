# Reader's own check of the tables (written from sections 2 and 3 of the note only).
# usage: python -I -B rd_tables.py FILE.json [expected weights as comma list]
# Lists every filling of the box a x b x k from the definition (a set of cells, any two at 3 or more steps),
# forms the four parts, looks the entries up by the text key, and tests (*) in whole numbers.
import json, sys

def cells_of(a, b, k):
    return [(x, y, z) for x in range(a) for y in range(b) for z in range(1, k + 1)]

def fillings(a, b, k):
    """every set of cells of the box that are pairwise 3 or more steps apart, as tuples of cells"""
    cs = cells_of(a, b, k)
    n = len(cs)
    # conf[i]: bitmask of cells j < i that are fewer than 3 steps from cell i
    conf = []
    for i, (x, y, z) in enumerate(cs):
        m = 0
        for j in range(i):
            (u, v, t) = cs[j]
            if abs(x - u) + abs(y - v) + abs(z - t) <= 2:
                m |= 1 << j
        conf.append(m)
    out = []
    # iterative depth-first: (index, mask)
    stack = [(0, 0)]
    while stack:
        i, mask = stack.pop()
        if i == n:
            out.append(mask)
            continue
        stack.append((i + 1, mask))
        if conf[i] & mask == 0:
            stack.append((i + 1, mask | (1 << i)))
    return cs, out

def brute_count(a, b, k):
    """all subsets, pair test from the definition; only for small boxes"""
    cs = cells_of(a, b, k)
    n = len(cs)
    assert n <= 20
    cnt = 0
    for mask in range(1 << n):
        sel = [cs[i] for i in range(n) if mask >> i & 1]
        ok = True
        for p in range(len(sel)):
            for q in range(p):
                if sum(abs(sel[p][t] - sel[q][t]) for t in range(3)) < 3:
                    ok = False
                    break
            if not ok:
                break
        cnt += ok
    return cnt

def key(cellset, width, height):
    """rows from the bottom (y = 0 first), columns from the left (x = 0 first), a column as the layers of its centres"""
    col = {}
    for (x, y, z) in cellset:
        assert 0 <= x < width and 0 <= y < height
        col.setdefault((x, y), []).append(z)
    rows = []
    for y in range(height):
        row = []
        for x in range(width):
            zs = sorted(col.get((x, y), []))
            row.append(''.join(str(z) for z in zs) if zs else '0')
        rows.append(','.join(row))
    return '/'.join(rows)

def main():
    path = sys.argv[1]
    d = json.load(open(path))
    k, a, b, w = d['h'], d['a'], d['b'], d['w']
    G, F = d['G'], d['F']
    print('file', path)
    print('k', k, 'window', a, 'x', b, 'w', w, 'NUM in file', d['NUM'])
    assert isinstance(k, int) and isinstance(a, int) and isinstance(b, int) and a >= 2 and b >= 2
    assert len(w) == k and all(type(t) is int and t >= 0 for t in w)
    if len(sys.argv) > 2:
        exp = [int(t) for t in sys.argv[2].split(',')]
        print('weights as in the note:', 'yes' if exp == w else 'NO', exp)
    num = a * b * sum(w)
    print('a*b*sum(w) =', num, 'equals NUM in file:', 'yes' if num == d['NUM'] else 'NO')
    bad_type = [t for t in list(G.values()) + list(F.values()) if type(t) is not int]
    print('entries that are not whole numbers:', len(bad_type))

    # the smaller boxes: every filling must have an entry, and no entry may be of something else
    csg, fg = fillings(a - 1, b, k)
    keys_g = set(key([csg[i] for i in range(len(csg)) if m >> i & 1], a - 1, b) for m in fg)
    csf, ff = fillings(a, b - 1, k)
    keys_f = set(key([csf[i] for i in range(len(csf)) if m >> i & 1], a, b - 1) for m in ff)
    print('fillings of the box (a-1) x b x k:', len(fg), 'distinct keys', len(keys_g), 'entries of G', len(G),
          'same key set:', 'yes' if keys_g == set(G) else 'NO')
    print('fillings of the box a x (b-1) x k:', len(ff), 'distinct keys', len(keys_f), 'entries of F', len(F),
          'same key set:', 'yes' if keys_f == set(F) else 'NO')
    print('largest size of an entry: G', max(abs(t) for t in G.values()), 'F', max(abs(t) for t in F.values()))

    cs, fl = fillings(a, b, k)
    n = len(cs)
    fails = 0
    eq = 0
    missing = 0
    minslack = None
    maxval = 0
    seen = set()
    for m in fl:
        c = [cs[i] for i in range(n) if m >> i & 1]
        # definition again, pair by pair (does not trust the bitmasks)
        for p in range(len(c)):
            for q in range(p):
                assert abs(c[p][0] - c[q][0]) + abs(c[p][1] - c[q][1]) + abs(c[p][2] - c[q][2]) >= 3
        seen.add(key(c, a, b))
        val = sum(w[z - 1] for (x, y, z) in c)
        left = [(x, y, z) for (x, y, z) in c if x != a - 1]
        right = [(x - 1, y, z) for (x, y, z) in c if x != 0]
        bottom = [(x, y, z) for (x, y, z) in c if y != b - 1]
        top = [(x, y - 1, z) for (x, y, z) in c if y != 0]
        kl, kr, kb, kt = key(left, a - 1, b), key(right, a - 1, b), key(bottom, a, b - 1), key(top, a, b - 1)
        if kl not in G or kr not in G or kb not in F or kt not in F:
            missing += 1
            continue
        lhs = 7 * val
        rhs = num + G[kr] - G[kl] + F[kt] - F[kb]
        slack = rhs - lhs
        if slack < 0:
            fails += 1
        if slack == 0:
            eq += 1
        if minslack is None or slack < minslack:
            minslack = slack
        maxval = max(maxval, val)
    print('fillings of the box a x b x k:', len(fl), 'distinct:', len(seen))
    print('parts with no entry:', missing)
    print('fillings that fail (*):', fails)
    print('fillings with equality in (*):', eq)
    print('least slack:', minslack, ' largest value of a filling:', maxval)
    print('RESULT', 'PASS' if (fails == 0 and missing == 0 and len(bad_type) == 0 and num == d['NUM']
                               and keys_g == set(G) and keys_f == set(F) and len(seen) == len(fl)) else 'FAIL')

if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        for (a, b, k) in [(2, 2, 3), (2, 3, 3), (3, 2, 3), (2, 2, 4), (2, 2, 5), (3, 3, 2), (2, 3, 2), (4, 4, 1), (2, 4, 2)]:
            cs, fl = fillings(a, b, k)
            print('box', a, b, k, 'fillings by search', len(fl), 'by all subsets', brute_count(a, b, k))
    else:
        main()
