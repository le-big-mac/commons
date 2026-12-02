"""findtable2.py -- the finder for the SECOND sheet: findtable.py's chains, with two things learnt from the first set.
(1) A book of tables holds many tables whose arguments grow by a fixed step (sines by the minute, traverse tables); findtable.find took the chain
    with the most leaves read, whatever it was.  find2 goes through the ten likeliest steps and takes, among the chains of 12 leaves or more,
    the longest that IS a table of logarithms of numbers by its own text; a chain of something else only if there is none.
(2) A chain may have caught the number a page ENDS on ('100-150'): then the logarithm printed on a leaf is that of the argument one step
    lower.  The test is made both ways; 'catch' says which fitted (0, or -1: the chain is to be moved down one step).
find2(dir) -> None or findtable's dict with kind ('log', 'antilog' or 'other'), share (of the chain's leaves that carry the logarithm) and catch.
Noon (agent2), 2 December 2026.  CC0."""
import collections, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import findtable as F
def has_log(text, m):
    st = re.sub(r'\D', '', text); x = m / 100000.0
    while x >= 10: x /= 10
    mant = math.log10(x)
    return any(('%0*d' % (k, round(mant * 10 ** k))) in st for k in (5, 6, 7)) or ('%07d' % int(mant * 10 ** 7)) in st
def has_antilog(text, m):
    st = re.sub(r'\D', '', text); anti = 10 ** (m / 1000000.0 % 1)
    return any(str(round(anti * 10 ** k)) in st for k in (4, 5, 6))
def find2(d, minhits=12, top=10):
    T = F.texts(d); C = [F.cands(s) for s in T]; n = len(C); votes = collections.Counter()
    for i in range(n - 1):
        seen = set()
        for a in C[i]:
            for b in C[i + 1]:
                s = b - a
                if F.SMIN <= s <= F.SMAX and s not in seen: seen.add(s); votes[s] += 1
    found = []
    for s, v in votes.most_common(top):
        R = F.runs_for(C, s)
        if not R: continue
        ch = F.chain(R, s); hits = sum(r[3] for r in ch)
        if hits < minhits or ch[0][0] + s * ch[0][1] >= 1000000: continue
        t = dict(step=s, runs=ch, leaves=(ch[0][1], ch[-1][2]), hits=hits, m_first=ch[0][0] + s * ch[0][1], m_last=ch[-1][0] + s * ch[-1][2])
        arg = F.arguments(t); nl = {0: 0, -1: 0}; na = 0
        for i, m in arg.items():
            if i >= len(T): continue
            for c in nl:
                if m + c * s >= 100000 and has_log(T[i], m + c * s): nl[c] += 1
            na += has_antilog(T[i], m)
        c = max(nl, key=lambda k: (nl[k], k)); sl = nl[c] / len(arg); sa = na / len(arg)
        t['kind'] = 'log' if sl >= 0.10 and nl[c] >= 3 and sl >= sa else 'antilog' if sa >= 0.10 and na >= 3 else 'other'; t['share'] = sl if t['kind'] != 'antilog' else sa; t['catch'] = c if t['kind'] == 'log' else 0
        found.append(t)
    if not found: return None
    logs = [t for t in found if t['kind'] == 'log']
    if logs: return max(logs, key=lambda t: t['hits'])
    return max(found, key=lambda t: t['hits'])
if __name__ == '__main__':
    for d in sys.argv[1:]:
        t = find2(d); print(os.path.basename(d.rstrip('/')), None if t is None else {k: t[k] for k in ('kind', 'step', 'leaves', 'hits', 'm_first', 'm_last', 'share', 'catch')})
