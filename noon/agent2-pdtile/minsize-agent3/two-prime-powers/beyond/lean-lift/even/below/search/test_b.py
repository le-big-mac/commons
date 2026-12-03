# Test (b): the multisets of N22 and N24 with 8206 and 30928, built from the texts' words (class sizes at 5, 7, 11, 13),
# random arrangements; counted by count() (two-prime formula + listed new signings) and by count_vec() (all vectors).
import sys, random, time
import nlib

rng = random.Random(int(sys.argv[1]))
t0 = time.time()


def marg(sizes):
    out = []
    for c, s in enumerate(sizes):
        out += [c] * s
    return out


def build(lists, moduli, pairs=False):
    """elements with the given class sizes at each prime; random arrangement (independent shuffles)"""
    cols = []
    for sizes in lists:
        mm = marg([s // 2 for s in sizes] if pairs else sizes)
        rng.shuffle(mm)
        cols.append(mm)
    els = [nlib.crt([c[t] for c in cols], moduli) for t in range(len(cols[0]))]
    if pairs:
        els = els + els
    return els


def report(name, n, els, want, vec=True):
    res, mult = nlib.to_resmult(els, n)
    val, parts = nlib.count(n, res, mult, parts=True)
    line = '%s: n=%d, %d elements, %d distinct, largest multiplicity %d: count() = %d %s' % (
        name, n, len(els), len(res), max(mult), val, 'AS THE TEXT' if val == want else 'DIFFERS from %d' % want)
    if vec:
        N = 1
        for c in mult:
            N *= c + 1
        if N <= 1 << 25:
            v2 = nlib.count_vec(n, res, mult)
            line += '; count_vec() over %d vectors = %d %s' % (N, v2, 'agrees' if v2 == val else 'DISAGREES')
    Ls, big = nlib.lstar(n, res, mult)
    line += '; L* = %d, largest class modulo L* = %d' % (Ls, big)
    print(line)
    print('    parts:', parts, ' residues:', res, 'mult:', mult, flush=True)
    return val


# N24: (6,6,4,4,4) at 5, (4,4,4,4,4,2,2) at 7, (4,2^10) at 11
L5, L7, L11 = (6, 6, 4, 4, 4), (4, 4, 4, 4, 4, 2, 2), (4,) + (2,) * 10
for t in range(3):
    els = build([L5, L7, L11], [5, 7, 11])
    report('N24 arrangement %d' % t, 385, els, 30928)
for t in range(2):
    els = build([L5, L7, L11], [5, 7, 11], pairs=True)
    report('N24 in pairs %d' % t, 385, els, 30928)
els = build([L5, L7], [5, 7])
report('N24 without 11 (text: 30920 on Z_35)', 35, els, 30920)
els = build([L5, L11], [5, 11])
report('N24 without 7 (text: 28880 on Z_55)', 55, els, 28880)
els = build([L7, L11], [7, 11])
report('N24 without 5 (text: 2056 on Z_77)', 77, els, 2056)
els = build([L5], [5])
report('N24 at 5 alone (text: 28872)', 5, els, 28872)

# N22: (6,4,4,4,4) at 5, (4,4,4,4,2,2,2) at 7, (alpha) (2^11) at 11
M5, M7, M11 = (6, 4, 4, 4, 4), (4, 4, 4, 4, 2, 2, 2), (2,) * 11
for t in range(3):
    els = build([M5, M7, M11], [5, 7, 11])
    report('N22 (alpha) arrangement %d' % t, 385, els, 8206)
els = build([M5, M7, M11], [5, 7, 11], pairs=True)
report('N22 (alpha) in pairs', 385, els, 8206)
els = build([M5, M7], [5, 7])
report('N22 without 11 (7692 + 512 = 8204)', 35, els, 8204)
# (beta): (12,1^10) at 11, (10,1^12) at 13, the class of twelve at 11 = the single elements of 13
for t in range(2):
    c5 = marg(M5)
    c7 = marg(M7)
    rng.shuffle(c5)
    rng.shuffle(c7)
    c11 = [0] * 12 + list(range(1, 11))       # twelve in class 0, ten singles
    c13 = list(range(1, 13)) + [0] * 10        # the twelve are the singles of 13, the ten singles of 11 are the class of ten
    els = [nlib.crt([c5[i], c7[i], c11[i], c13[i]], [5, 7, 11, 13]) for i in range(22)]
    report('N22 (beta) arrangement %d' % t, 5005, els, 8206, vec=(t == 0))
print('%.1f s' % (time.time() - t0))
