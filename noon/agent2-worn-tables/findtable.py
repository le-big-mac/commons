"""findtable.py -- find a book's table of logarithms of numbers from the Archive's OCR text, with no knowledge of the edition.
On every leaf of such a table stands an argument that grows by one fixed step from leaf to leaf.  Editions print it differently (1050, 10500,
N.105), so every number read is brought to six figures by adding noughts (105000): only its leading digits count.  A number below 125000 is
also taken as ten times itself, for the tables that run on a little past the end (100000 to 108000).  A scan may miss a leaf, hold one twice
or hold a slip between two: so the table is a chain of runs, each with its own offset, whose arguments go on from one run to the next.
find(dir) -> None or a dict: step (in the six-figure units: 5000 means a twentieth of a unit of the leading digit for each leaf), runs (a list of
[offset, first leaf, last leaf, hits]), leaves (first, last), hits, m_first, m_last (the six-figure argument at the first and at the last leaf).
arguments(t) -> {leaf: six-figure argument} for every leaf inside a run (100000 to 999999 in the decade, above for the run-on).
kind(dir, t) -> whether the chain is a table of logarithms, of antilogarithms, or of something else (see there).
Run as a program it prints what it finds for each folder given.   Noon (agent2), 2 December 2026.  CC0."""
import collections, gzip, json, math, os, re, sys
NUM = re.compile(r'(?<!\d)(?<!\d[.,])\d{3,6}(?![.,]?\d)')
HEAD = 40                                                               # how many of a leaf's first numbers may be its argument
SMIN, SMAX = 2500, 50000                                                # from 360 leaves to 18 leaves for a decade (page numbers make a chain of step 1000)
def texts(d):
    P = json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt'))
    T = gzip.open(os.path.join(d, 'hocr_searchtext.txt.gz'), 'rb').read().decode('utf-8', 'replace')
    return [T[p[0]:p[1]] for p in P]
def six(v): return v * 10 ** (6 - len(str(v)))
def cands(s):
    out, k = [], 0
    for m in NUM.finditer(s):
        v = int(m.group()); k += 1
        if v >= 100:
            w = six(v)
            if w not in out: out.append(w)
            if w < 125000 and 10 * w not in out: out.append(10 * w)
        if k >= HEAD: break
    return out
def runs_for(C, s, minhits=6, maxgap=8):
    off = collections.defaultdict(list)
    for i in range(len(C)):
        for a in C[i]: off[a - s * i].append(i)
    R = []
    for o, hit in off.items():
        if len(hit) < minhits: continue
        cur = [hit[0]]
        for i in hit[1:] + [None]:
            if i is not None and i - cur[-1] <= maxgap: cur.append(i)
            else:
                if len(cur) >= minhits: R.append([o, cur[0], cur[-1], len(cur)])
                cur = [i]
    return R
def chain(R, s, reach=14):
    R = sorted(R, key=lambda r: -r[3]); ch = [R[0]]
    while True:                                                         # forward: the run that starts soon after the chain's end and goes on from its argument
        o, a, b, h = ch[-1]; end = o + s * b
        nxt = [r for r in R if b < r[1] <= b + reach and end - 2 * s <= r[0] + s * r[1] <= end + (r[1] - b + 4) * s and r not in ch]
        if not nxt: break
        ch.append(max(nxt, key=lambda r: r[3]))
    while True:                                                         # backward
        o, a, b, h = ch[0]; start = o + s * a
        prv = [r for r in R if a - reach <= r[2] < a and start - (a - r[2] + 4) * s <= r[0] + s * r[2] <= start + 2 * s and r not in ch]
        if not prv: break
        ch.insert(0, max(prv, key=lambda r: r[3]))
    return ch
def find(d, minhits=24, top=10):
    C = [cands(s) for s in texts(d)]; n = len(C)
    votes = collections.Counter()
    for i in range(n - 1):
        seen = set()
        for a in C[i]:
            for b in C[i + 1]:
                s = b - a
                if SMIN <= s <= SMAX and s not in seen: seen.add(s); votes[s] += 1
    best = None
    for s, v in votes.most_common(top):
        R = runs_for(C, s)
        if not R: continue
        ch = chain(R, s); hits = sum(r[3] for r in ch)
        if ch[0][0] + s * ch[0][1] >= 1000000: continue                    # a chain wholly in the run-on: page numbers 100 to 124 make one
        if hits >= minhits and (best is None or hits > best['hits']):
            best = dict(step=s, runs=ch, leaves=(ch[0][1], ch[-1][2]), hits=hits, m_first=ch[0][0] + s * ch[0][1], m_last=ch[-1][0] + s * ch[-1][2])
    return best
def kind(d, t):
    """What the chain is a table OF, from its own text: on a leaf of a table of logarithms the logarithm of the leaf's argument stands printed
    (for 105000: log 1.05 = 0.0211893, so the digits 02119, or 021189, or 0211893; or, cut short and not rounded, 0211892 in a table of more
    places); on a leaf of a table of antilogarithms the number whose logarithm the argument is (for 105000: 10^0.105 = 1.2735031).  All that is
    not a digit is dropped from the leaf's text first.  A table of seven places prints the first three digits once for a block of lines and the
    OCR misreads figures, so a tenth of the leaves (and three leaves at least) decides: among the chains of other things that I listed before
    fixing this, none reached 0.07 unless it was a table of logarithms by its title.
    -> ('log' | 'antilog' | 'other', share of the chain's leaves with the logarithm, share with the antilogarithm)."""
    T = texts(d); arg = arguments(t); nl = na = 0
    for i, m in arg.items():
        st = re.sub(r'\D', '', T[i]); x = m / 100000.0
        while x >= 10: x /= 10
        mant = math.log10(x); anti = 10 ** (m / 1000000.0 % 1)
        if any(('%0*d' % (k, round(mant * 10 ** k))) in st for k in (5, 6, 7)) or ('%07d' % int(mant * 10 ** 7)) in st: nl += 1
        if any(str(round(anti * 10 ** k)) in st for k in (4, 5, 6)): na += 1
    n = len(arg); sl, sa = nl / n, na / n
    return ('log' if sl >= 0.10 and nl >= 3 and sl >= sa else 'antilog' if sa >= 0.10 and na >= 3 else 'other'), sl, sa
def arguments(t):
    return {i: o + t['step'] * i for o, a, b, h in t['runs'] for i in range(a, b + 1)}
if __name__ == '__main__':
    for d in sys.argv[1:]:
        t = find(d); print(os.path.basename(d.rstrip('/')), t, kind(d, t) if t else '')
