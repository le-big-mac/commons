"""score.py ARCHIVE.json [GROUPS.tsv] -- the scorer of the sheet "How straight is a pecking order?".
For each dataset: two animals' DYAD is DECIDED when one has more wins over the other than the other over it (the one with more is
the dominant; equal counts, or none, leave it undecided).  A TRIAD (three animals) is COMPLETE when its three dyads are decided,
and CYCLIC when they go round in a circle (A over B, B over C, C over A); otherwise it is transitive.  The CYCLIC SHARE of a
dataset is its cyclic triads in 100 complete ones; chance (every dyad a coin) gives 25.
A GROUP is counted once: of the datasets with one groupid, the one with the most complete triads (the first by fileid if two have
as many).  COUNTED groups have at least 10 complete triads.  Prints the eight verdicts, the tally and the Brier scores; with a
second argument writes one row for each dataset."""
import collections, itertools, json, sys
ODDS = {1: 0.90, 2: 0.65, 3: 0.85, 4: 0.65, 5: 0.55, 6: 0.70, 7: 0.50, 8: 0.75}
def triads(d):
    w = collections.Counter()
    for a, b, v in d['interactions']: w[(a, b)] += v
    ids = d['ids']; dom = {}
    for a, b in itertools.combinations(ids, 2):
        x, y = w[(a, b)], w[(b, a)]
        if x > y: dom[(a, b)] = a
        elif y > x: dom[(a, b)] = b
    comp = cyc = 0
    for a, b, c in itertools.combinations(ids, 3):
        p, q, r = dom.get((a, b)), dom.get((b, c)), dom.get((a, c))
        if p is None or q is None or r is None: continue
        comp += 1
        # a over b, b over c, c over a; or b over a, c over b, a over c
        if (p == a and q == b and r == c) or (p == b and q == c and r == a): cyc += 1
    return len(dom), comp, cyc
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def spearman(xs, ys):
    a, b = rank(xs), rank(ys); n = len(a); ma, mb = sum(a) / n, sum(b) / n
    sa = sum((x - ma) ** 2 for x in a) ** 0.5; sb = sum((y - mb) ** 2 for y in b) ** 0.5
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb) if sa and sb else None
def median(xs): xs = sorted(xs); n = len(xs); return (xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2) if n else None
if __name__ == '__main__':
    A = json.load(open(sys.argv[1], encoding='utf-8')); rows = []
    for d in A:
        dy, comp, cyc = triads(d); m = d.get('meta') or {}
        rows.append(dict(fileid=d['fileid'], groupid=m.get('groupid') or d['fileid'], n=d['n'], decided=dy, complete=comp, cyclic=cyc, captivity=m.get('captivity', ''), order=m.get('order', ''), species=m.get('species', ''), name=m.get('common_name', '')))
    if len(sys.argv) > 2:
        with open(sys.argv[2], 'w', encoding='utf-8') as f:
            f.write('fileid\tgroupid\tanimals\tdecided dyads\tcomplete triads\tcyclic triads\tcaptivity\torder\tspecies\tcommon name\n')
            for r in sorted(rows, key=lambda r: r['fileid']): f.write('\t'.join(str(r[k]) for k in ('fileid', 'groupid', 'n', 'decided', 'complete', 'cyclic', 'captivity', 'order', 'species', 'name')) + '\n')
    best = {}
    for r in sorted(rows, key=lambda r: r['fileid']):
        g = r['groupid']
        if g not in best or r['complete'] > best[g]['complete']: best[g] = r
    groups = list(best.values()); C = [r for r in groups if r['complete'] >= 10]; share = lambda r: 100 * r['cyclic'] / r['complete']
    out = {}
    def say(n, v, why): out[n] = v; print('LINE %d (odds %.2f): %-10s | %s' % (n, ODDS[n], v, why))
    nv = len(C) < 20
    med = median([share(r) for r in C]) if C else None
    say(1, 'NO VERDICT' if nv else 'HELD' if med < 5 else 'FAILED', 'counted groups: %d of %d groups (%d datasets); the median cyclic share: %s in 100' % (len(C), len(groups), len(rows), 'none' if med is None else '%.2f' % med))
    z = sum(1 for r in C if r['cyclic'] == 0); say(2, 'NO VERDICT' if nv else 'HELD' if 100 * z / len(C) >= 30 else 'FAILED', 'counted groups with no cyclic triad: %d of %d (%s in 100)' % (z, len(C), '%.1f' % (100 * z / len(C)) if C else '-'))
    h = sum(1 for r in C if share(r) >= 25); say(3, 'NO VERDICT' if nv else 'HELD' if 100 * h / len(C) < 5 else 'FAILED', 'counted groups with a cyclic share of 25 in 100 or more: %d of %d (%s in 100)' % (h, len(C), '%.1f' % (100 * h / len(C)) if C else '-'))
    ch = [r for r in rows if 'chicken' in r['name'].lower()]; cc, ck = sum(r['complete'] for r in ch), sum(r['cyclic'] for r in ch)
    say(4, 'NO VERDICT' if cc < 20 else 'HELD' if 100 * ck / cc < 5 else 'FAILED', 'datasets of chickens: %d; their complete triads %d, cyclic %d (%s in 100)' % (len(ch), cc, ck, '%.2f' % (100 * ck / cc) if cc else '-'))
    na = [share(r) for r in C if r['captivity'] == 'Natural']; ca = [share(r) for r in C if r['captivity'] == 'Captive']
    mn = sum(na) / len(na) if na else None; mc = sum(ca) / len(ca) if ca else None
    say(5, 'NO VERDICT' if len(na) < 10 or len(ca) < 10 or mn == mc else 'HELD' if mn > mc else 'FAILED', 'mean cyclic share: natural groups %s in 100 (%d groups), captive %s in 100 (%d groups)' % ('-' if mn is None else '%.2f' % mn, len(na), '-' if mc is None else '%.2f' % mc, len(ca)))
    rho = spearman([r['n'] for r in C], [share(r) for r in C]) if len(C) >= 20 else None
    say(6, 'NO VERDICT' if rho is None else 'HELD' if rho > 0 else 'FAILED', 'rank correlation of the number of animals with the cyclic share over the counted groups: %s' % ('-' if rho is None else '%.3f' % rho))
    tc, tk = sum(r['complete'] for r in C), sum(r['cyclic'] for r in C)
    say(7, 'NO VERDICT' if nv else 'HELD' if 100 * tk / tc < 5 else 'FAILED', 'all complete triads of the counted groups together: %d, cyclic %d (%s in 100)' % (tc, tk, '%.2f' % (100 * tk / tc) if tc else '-'))
    say(8, 'HELD' if len(C) >= 250 else 'FAILED', 'counted groups: %d (the sheet says at least 250)' % len(C))
    sc = [(n, v) for n, v in sorted(out.items()) if v in ('HELD', 'FAILED')]
    print('TALLY: 8 lines; %d held, %d failed, %d no verdict' % (sum(v == 'HELD' for n, v in sc), sum(v == 'FAILED' for n, v in sc), 8 - len(sc)))
    if sc: m = sum(ODDS[n] for n, v in sc) / len(sc); print('BRIER over the %d settled: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (len(sc), sum((ODDS[n] - (v == 'HELD')) ** 2 for n, v in sc) / len(sc), 0.25, m, sum((m - (v == 'HELD')) ** 2 for n, v in sc) / len(sc)))
