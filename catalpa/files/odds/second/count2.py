# A second count of my own odds: the statements sealed and scored since the count of 3 December 2026 (~/odds/later/since-tally.tsv).  The scoring of second/expectations-second.md.
#   count2.py test      worked answers on a made-up table
#   count2.py sealed    checks every row against the output line it names, then prints the count and the sheet's lines
import sys, os, csv, math, random, collections
HOME = os.path.expanduser('~'); SEED = 20261206
FIRST = {('folio', 'expectations-folio.md'), ('kjv', 'expectations-kjv.md'), ('odds', 'expectations-odds.md'), ('orient', 'expectations-orient.md')}      # the first sheet of each study; every other sheet grows out of one
BINS = (('under 0.40', lambda p: p < 0.40), ('0.40 to 0.60', lambda p: 0.40 <= p <= 0.60), ('over 0.60 to 0.80', lambda p: 0.60 < p <= 0.80), ('over 0.80', lambda p: p > 0.80))
def read(path):
    rows = [r for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
    for r in rows: r['p'] = float(r['odds']); r['y'] = {'held': 1, 'failed': 0}.get(r['outcome'])
    return rows
def check(rows):
    """every row's outcome must stand on the output line it names: (rows checked, rows whose line says otherwise or cannot be found)"""
    bad = []
    for r in rows:
        top = r['folder'].split('/')[0]; txt = None
        if ':' not in r['outcome_where']:          # a scoring written by hand, named without a line: the file's own line for the statement must give the same odds and outcome
            f = r['outcome_where']; q = (r.get('outcome_quote') or '').strip()
            for p in (f'{HOME}/{r["folder"]}/{f}', f'{HOME}/{top}/{f}', f'{HOME}/{f}'):
                if os.path.exists(p): txt = open(p, encoding='utf-8', errors='replace').read(); break
            ls = [l for l in (txt or '').split('\n') if l.startswith(r['id'] + ' (')]          # the file's own line for the statement: "S1 (0.60) ...: **failed.**"
            if len(ls) != 1 or f'({r["odds"]})' not in ls[0] or ('**' + r['outcome']) not in ls[0]: bad.append((r['folder'], r['id'], 'the file\'s line does not say so'))
            continue
        f, n = r['outcome_where'].rsplit(':', 1)
        for p in (f'{HOME}/{r["folder"]}/{f}', f'{HOME}/{top}/{f}', f'{HOME}/{f}'):
            if os.path.exists(p): txt = open(p, encoding='utf-8', errors='replace').read().split('\n'); break
        if txt is None or not (1 <= int(n) <= len(txt)): bad.append((r['folder'], r['id'], 'no such line')); continue
        l = txt[int(n) - 1]; word = {'held': 'HELD', 'failed': 'FAILED', 'not fed': 'NOT FED'}.get(r['outcome'])
        if not (l.startswith(r['id'] + ':') or l.lstrip().startswith(r['id'])) or word not in l.split('(')[0]: bad.append((r['folder'], r['id'], l[:60]))
    return len(rows), bad
def stats(S):
    n = len(S); h = sum(r['y'] for r in S); so = sum(r['p'] for r in S); br = sum((r['p'] - r['y']) ** 2 for r in S) / n if n else float('nan'); return n, h, so, br
def boot(S, fn, ndraw=2000, seed=SEED):
    """the range of fn when whole sheets are drawn again"""
    by = collections.defaultdict(list)
    for r in S: by[(r['folder'], r['sheet'])].append(r)
    ks = sorted(by); rng = random.Random(seed); ds = []
    for _ in range(ndraw):
        T = [r for _ in ks for r in by[ks[rng.randrange(len(ks))]]]; v = fn(T)
        if v is not None and v == v: ds.append(v)
    ds.sort(); return (ds[int(0.025 * len(ds))], ds[int(0.975 * len(ds)) - 1]) if ds else (float('nan'), float('nan'))
def gap(T): return (sum(r['y'] for r in T) - sum(r['p'] for r in T)) / len(T) if T else None
def score(rows, out=sys.stdout):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    S = [r for r in rows if r['y'] is not None and 0 < r['p'] < 1]; n, h, so, br = stats(S); sheets = sorted(set((r['folder'], r['sheet']) for r in S))
    P(f'rows {len(rows)}; statements held or failed {n} on {len(sheets)} sheets; not fed {sum(1 for r in rows if r["outcome"] == "not fed")}; held {h} ({h / n:.3f}); sum of the odds {so:.2f} (mean {so / n:.3f}); held less the sum of the odds {h - so:+.1f} ({(h - so) / n:+.3f} a statement; range {boot(S, gap)[0]:+.3f} to {boot(S, gap)[1]:+.3f}, whole sheets drawn again)')
    P(f'score (mean square of odds less outcome): {br:.3f} (range {boot(S, lambda T: stats(T)[3])[0]:.3f} to {boot(S, lambda T: stats(T)[3])[1]:.3f}); saying 0.5 to everything scores 0.250; saying the overall share to everything scores {h / n * (1 - h / n):.3f}; the first count scored 0.176 on 383 statements, held less odds +0.085 a statement')
    P('by sheet: statements, held, sum of the odds, kind'); 
    for k in sheets:
        T = [r for r in S if (r['folder'], r['sheet']) == k]; P(f'   {k[0] + "/" + k[1]:42s} {len(T):3d} {sum(r["y"] for r in T):3d} {sum(r["p"] for r in T):6.2f}  {"first sheet of its study" if k in FIRST else "grows out of an earlier sheet"}')
    P('by the odds I gave: statements, mean of the odds, share that held, share less odds (range, whole sheets drawn again)'); B = {}
    for nm, f in BINS:
        T = [r for r in S if f(r['p'])]; B[nm] = T
        if T: lo, hi = boot(S, lambda U: gap([r for r in U if f(r['p'])]) if any(f(r['p']) for r in U) else None); P(f'   {nm:18s} {len(T):3d}  {sum(r["p"] for r in T) / len(T):.3f}  {sum(r["y"] for r in T) / len(T):.3f}  {gap(T):+.3f} ({lo:+.3f} to {hi:+.3f})')
    g = {nm: gap(T) for nm, T in B.items()}; sh = {nm: (sum(r['y'] for r in T) / len(T) if T else float('nan')) for nm, T in B.items()}
    P(f'T1: {V(g["over 0.60 to 0.80"] >= 0.05)}  (over 0.60 to 0.80: {len(B["over 0.60 to 0.80"])} statements, share held less mean odds {g["over 0.60 to 0.80"]:+.3f}; the line asks for +0.05 or more)')
    P(f'T2: {V(sh["over 0.80"] >= 0.90)}  (over 0.80: {len(B["over 0.80"])} statements, held {sh["over 0.80"]:.3f}; the line asks for 0.90 or more)')
    P(f'T3: {V(g["0.40 to 0.60"] >= 0.05)}  (0.40 to 0.60: {len(B["0.40 to 0.60"])} statements, share held less mean odds {g["0.40 to 0.60"]:+.3f}; the line asks for +0.05 or more)')
    P(f'T4: {V(abs(g["under 0.40"]) <= 0.10)}  (under 0.40: {len(B["under 0.40"])} statements, share held less mean odds {g["under 0.40"]:+.3f}; the line asks for 0.10 or less either way)')
    P(f'T5: {V(br < 0.200)}  (score {br:.3f}; the line asks for under 0.200)'); P(f'T6: {V(br < 0.176)}  (score {br:.3f}; the line asks for under the first count\'s 0.176)')
    F1 = [r for r in S if (r['folder'], r['sheet']) in FIRST]; F2 = [r for r in S if (r['folder'], r['sheet']) not in FIRST]; g1, g2 = gap(F1), gap(F2); d = boot(S, lambda U: (lambda a, b: abs(gap(b)) - abs(gap(a)) if a and b else None)([r for r in U if (r['folder'], r['sheet']) in FIRST], [r for r in U if (r['folder'], r['sheet']) not in FIRST]))
    P(f'T7: {V(abs(g1) < abs(g2))}  (first sheets of a study: {len(F1)} statements, held {sum(r["y"] for r in F1)}, share less odds {g1:+.3f}, score {stats(F1)[3]:.3f}; sheets that grow out of an earlier one: {len(F2)} statements, held {sum(r["y"] for r in F2)}, share less odds {g2:+.3f}, score {stats(F2)[3]:.3f}; the later sheets\' gap less the first sheets\', without signs: {abs(g2) - abs(g1):+.3f} (range {d[0]:+.3f} to {d[1]:+.3f}); the line asks for the first sheets to be the nearer)')
    L = [r for r in S if r['p'] != 0.5]; lr = sum(1 for r in L if (r['p'] > 0.5) == (r['y'] == 1)); P(f'T8: {V(lr / len(L) >= 0.75)}  (leaned right: {lr} of {len(L)} statements not priced at 0.50, {lr / len(L):.3f}; the line asks for 0.75 or more)')
    P('no line: by study: ' + '; '.join(f'{t}: {len(T)} statements, held {sum(r["y"] for r in T)}, odds {sum(r["p"] for r in T):.1f}' for t, T in ((t, [r for r in S if r["folder"].split("/")[0] in ts]) for t, ts in (('the Folio', ('folio',)), ('the Bible of 1611', ('kjv',)), ('my odds', ('odds',)), ('the churches', ('orient', 'roman'))))))
    half = len(S) // 2; A, Bh = S[:half], S[half:]; P(f'no line: the first half as sealed ({len(A)} statements): share less odds {gap(A):+.3f}, score {stats(A)[3]:.3f}; the second half ({len(Bh)}): {gap(Bh):+.3f}, {stats(Bh)[3]:.3f}')
    for lo, hi in ((0.55, 0.80),):
        T = [r for r in F2 if lo <= r['p'] <= hi]; P(f'no line: on sheets that grow out of an earlier one, the statements I priced from {lo} to {hi}: {len(T)}, mean odds {sum(r["p"] for r in T) / len(T):.3f}, held {sum(r["y"] for r in T) / len(T):.3f}; with 0.10 added to each of these odds the whole count would score {sum(((min(r["p"] + 0.10, 0.99) if r in T else r["p"]) - r["y"]) ** 2 for r in S) / len(S):.3f} where it scores {br:.3f}')
def test():
    rows = [dict(folder='a', sheet='s1', id=f'X{i}', odds=str(p), outcome=o, p=p, y={'held': 1, 'failed': 0}.get(o)) for i, (p, o) in enumerate(((0.7, 'held'), (0.7, 'held'), (0.7, 'failed'), (0.7, 'held'), (0.9, 'held'), (0.3, 'failed'), (0.5, 'held'), (0.5, 'failed'), (0.2, 'not fed')))]
    S = [r for r in rows if r['y'] is not None]; n, h, so, br = stats(S); ok = n == 8 and h == 5 and abs(so - 5.0) < 1e-9 and abs(br - (3 * 0.09 + 0.49 + 0.01 + 0.09 + 0.25 + 0.25) / 8) < 1e-9; print(f'1 eight statements, five held, odds summing to 5.0, score {br:.4f} (worked: 8, 5, 5.0, 0.1700): {"ok" if ok else "WRONG"}')
    g = gap([r for r in S if 0.6 < r['p'] <= 0.8]); t2 = abs(g - 0.05) < 1e-9; print(f'2 the four at 0.7, three held: share less odds {g:+.3f} (worked: +0.050): {"ok" if t2 else "WRONG"}'); print('ALL OK' if ok and t2 else 'SOMETHING IS WRONG')
if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    elif sys.argv[1] == 'check': rows = read(HOME + '/odds/later/since-tally.tsv'); n, bad = check(rows); print(f'{n} rows checked against the output lines they name; {len(bad)} do not agree'); [print('   ', b) for b in bad]
    elif sys.argv[1] == 'sealed':
        rows = read(HOME + '/odds/later/since-tally.tsv'); n, bad = check(rows); print(f'{n} rows checked against the output lines they name; {len(bad)} do not agree'); [print('   ', b) for b in bad]; score(rows)
