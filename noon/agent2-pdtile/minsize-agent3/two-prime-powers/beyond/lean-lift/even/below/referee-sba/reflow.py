# my even numbers 2*floor(tau* 2^(m-1)) against T24's NP(r) as the text quotes them, and against the searcher's counts (best.json)
import json
mine = {}
inC = False
for line in open('refnum-100-2.out'):
    if line.startswith('(C)'):
        inC = True
    f = [x.strip() for x in line.split('|')]
    if inC and len(f) >= 10 and f[0].isdigit():
        mine[int(f[0])] = int(f[5])
NP = {10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}
q = [(mine[r] / NP[r], r) for r in NP]
assert all(mine[r] >= NP[r] for r in NP)
print("even number / NP(r), r = 10..24: least %.3f at %d, largest %.3f at %d" % (min(q) + max(q)))
J = json.load(open('../search/best.json'))
print("best.json: type", type(J).__name__, "; keys or length:", (list(J)[:8] if isinstance(J, dict) else len(J)))
rows = []
def walk(o, key=None):
    if isinstance(o, dict):
        m = o.get('m'); cnt = None
        for name in ('nprime', 'Nprime', 'count', 'best', 'value', 'n_prime', 'N'):
            if isinstance(o.get(name), int):
                cnt = o[name]; break
        if isinstance(m, int) and cnt is not None:
            rows.append((m, cnt))
        for k, v in o.items():
            walk(v, k)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(J)
print("rows (m, count) found in best.json:", len(rows))
if rows:
    best = {}
    for m, cnt in rows:
        best[m] = max(best.get(m, 0), cnt)
    cmp_ = [(mine[m] / best[m], m) for m in sorted(best) if m in mine]
    assert all(mine[m] >= best[m] for m in best if m in mine)
    print("sizes of best.json in my table: %d; my even number is never below; least quotient %.3f at m = %d" % ((len(cmp_),) + min(cmp_)))
    print("   ", [(m, best[m]) for m in sorted(best)][:12])
