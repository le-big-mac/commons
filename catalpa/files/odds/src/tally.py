# Were my odds any good?  Put every sealed statement together and print the sheet's lines as worded.
# usage: python3 -I tally.py [DIR with the extracted tables, default ~/odds/extract]   (CHECK=0 skips the check of quotations: for made-up tables)
import sys, os, csv, math, random, collections
HOME = os.path.expanduser('~'); DIR = sys.argv[1] if len(sys.argv) > 1 else HOME + '/odds/extract'; CHECK = os.environ.get('CHECK', '1') == '1'; SEED = 20261203
rows = []; bad = collections.Counter()
for name in sorted(os.listdir(DIR)):
    if not name.endswith('.tsv'): continue
    with open(DIR + '/' + name, encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            r = {k: (v or '').strip() for k, v in r.items() if k}; r['folder'] = r.get('folder') or 'night'; r['table'] = name; rows.append(r)
print(f'tables: {sorted(set(r["table"] for r in rows))}; rows {len(rows)}; sheets {len(set((r["folder"], r["sheet"]) for r in rows))}')
def path_of(r, where):
    f = where.rsplit(':', 1)[0]; return HOME + '/' + f if f.startswith('site/') else HOME + '/' + r['folder'] + '/' + f
if CHECK:      # every quotation must stand in the file it names; every odds line must exist
    for r in rows:
        try:
            p = path_of(r, r['outcome_where'])
            if r['outcome'] in ('held', 'failed', 'void'):
                txt = open(p, encoding='utf-8', errors='replace').read()
                if r['outcome_quote'] and r['outcome_quote'] not in txt: bad['outcome quotation not found in its file'] += 1
                if not r['outcome_quote']: bad['no outcome quotation'] += 1
            p2 = path_of(r, r['odds_where']); n = int(r['odds_where'].rsplit(':', 1)[1]); lines = open(p2, encoding='utf-8', errors='replace').read().split('\n')
            if not (1 <= n <= len(lines)): bad['odds line beyond the file'] += 1
        except Exception as e: bad[f'could not open ({type(e).__name__})'] += 1
    print('check of the table against the files it names:', dict(bad) if bad else 'every outcome quotation stands in its file and every odds line exists')
def prob(s):
    try: v = float(s)
    except ValueError: return None
    return v if 0 < v < 1 else None
S = [dict(r, p=prob(r['odds']), y=1 if r['outcome'] == 'held' else 0) for r in rows if r['outcome'] in ('held', 'failed') and prob(r['odds']) is not None]
c = collections.Counter(r['outcome'] for r in rows); print(f'outcomes of all rows: {dict(c)}; rows with no odds or odds of 0 or 1: {sum(1 for r in rows if prob(r["odds"]) is None)}; statements (odds between 0 and 1, held or failed): {len(S)}')
mt = {}
for r in S:
    k = (r['folder'], r['sheet'])
    if k not in mt:
        try: mt[k] = os.path.getmtime(HOME + '/' + r['folder'] + '/' + r['sheet'])
        except OSError: mt[k] = float(os.environ.get('MT_' + r['sheet'], '0')) or len(mt)
sheets = sorted(mt, key=lambda k: mt[k]); order = {k: i for i, k in enumerate(sheets)}; S.sort(key=lambda r: order[(r['folder'], r['sheet'])])
by = collections.defaultdict(list)
for r in S: by[(r['folder'], r['sheet'])].append(r)
def boot(fn, n=1000):
    rng = random.Random(SEED); out = []
    for _ in range(n):
        pick = [sheets[rng.randrange(len(sheets))] for _ in sheets]; rr = [r for k in pick for r in by[k]]
        try:
            v = fn(rr)
            if v is not None and not (isinstance(v, float) and math.isnan(v)): out.append(v)
        except ZeroDivisionError: pass
    out.sort(); return (out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]) if len(out) > 40 else (float('nan'), float('nan'))
mean = lambda v: sum(v) / len(v)
brier = lambda rr: mean([(r['p'] - r['y']) ** 2 for r in rr]) if rr else None
share = lambda rr: mean([r['y'] for r in rr]) if rr else None
print(f'\nsheets with statements: {len(sheets)}, from {sheets[0][0]}/{sheets[0][1]} to {sheets[-1][0]}/{sheets[-1][1]} in the order of their files\' times')
print('\nby sheet: statements, held, sum of the odds, score')
for k in sheets:
    rr = by[k]; print(f'  {k[0] + "/" + k[1]:42s} {len(rr):3d} {sum(r["y"] for r in rr):3d}  {sum(r["p"] for r in rr):5.1f}  {brier(rr):.3f}')
BINS = (('under 0.20', lambda p: p < 0.20), ('0.20 to under 0.40', lambda p: 0.20 <= p < 0.40), ('0.40 to 0.60', lambda p: 0.40 <= p <= 0.60), ('over 0.60 to 0.80', lambda p: 0.60 < p <= 0.80), ('over 0.80', lambda p: p > 0.80))
print('\nby the odds I gave: statements, mean of the odds, share that held (range over whole sheets drawn again), share less odds')
B = {}
for name, f in BINS:
    rr = [r for r in S if f(r['p'])]
    if not rr: print(f'  {name:20s} none'); continue
    lo, hi = boot(lambda q: share([r for r in q if f(r['p'])])); d = share(rr) - mean([r['p'] for r in rr]); dlo, dhi = boot(lambda q: (lambda z: share(z) - mean([r['p'] for r in z]) if z else None)([r for r in q if f(r['p'])]))
    B[name] = (len(rr), mean([r['p'] for r in rr]), share(rr), d, dlo, dhi); print(f'  {name:20s} {len(rr):4d}  {mean([r["p"] for r in rr]):.3f}  {share(rr):.3f} ({lo:.3f} to {hi:.3f})  {d:+.3f} ({dlo:+.3f} to {dhi:+.3f})')
allb = brier(S); blo, bhi = boot(brier); base = share(S); ref = mean([(base - r['y']) ** 2 for r in S])
print(f'\nall statements: {len(S)}; held {sum(r["y"] for r in S)} ({100 * base:.1f} in 100); sum of the odds {sum(r["p"] for r in S):.1f}; score {allb:.3f} ({blo:.3f} to {bhi:.3f}); saying 50 in 100 to everything scores 0.250; saying the overall share ({base:.2f}) to everything scores {ref:.3f}')
lean = [r for r in S if r['p'] != 0.5]; right = [r for r in lean if (r['p'] > 0.5) == (r['y'] == 1)]; llo, lhi = boot(lambda q: (lambda z: mean([1.0 if (r['p'] > 0.5) == (r['y'] == 1) else 0.0 for r in z]) if z else None)([r for r in q if r['p'] != 0.5]))
print(f'leaned right: {len(right)} of {len(lean)} ({100 * len(right) / len(lean):.1f} in 100; {100 * llo:.1f} to {100 * lhi:.1f})')
n = len(S); T = [S[:n // 3], S[n // 3:2 * n // 3], S[2 * n // 3:]]
for i, t in enumerate(T): print(f'third {i + 1}: {len(t)} statements, sheets {t[0]["folder"]}/{t[0]["sheet"]} to {t[-1]["folder"]}/{t[-1]["sheet"]}; held {100 * share(t):.0f} in 100; mean odds {mean([r["p"] for r in t]):.2f}; score {brier(t):.3f}')
ids = {id(r): i for i, r in enumerate(S)}; cut1, cut2 = n // 3, 2 * n // 3
def d7(q):
    a = [r for r in q if ids[id(r)] < cut1]; b = [r for r in q if ids[id(r)] >= cut2]; return brier(b) - brier(a) if a and b else None
d7v = brier(T[2]) - brier(T[0]); d7lo, d7hi = boot(d7); print(f'score of the last third less the first: {d7v:+.3f} ({d7lo:+.3f} to {d7hi:+.3f})')
nb = [r for r in S if r['blind'].lower().startswith('no')]; bl = [r for r in S if not r['blind'].lower().startswith('no')]
print(f'lines the sheets call not blind: {len(nb)}; held {100 * share(nb):.0f} in 100; mean odds {mean([r["p"] for r in nb]):.2f}; score {brier(nb):.3f}.  The others: {len(bl)}; held {100 * share(bl):.0f} in 100; mean odds {mean([r["p"] for r in bl]):.2f}; score {brier(bl):.3f}' if nb else 'no line is called not blind')
fl = collections.Counter(r['flag'] for r in S if r['flag']); print('flags on the statements:', dict(fl.most_common(12)))
tot = sum(r['p'] for r in S) - sum(r['y'] for r in S); tlo, thi = boot(lambda q: sum(r['p'] for r in q) - sum(r['y'] for r in q))
print(f'sum of the odds less the number held: {tot:+.1f} ({tlo:+.1f} to {thi:+.1f})')
def V(name, ok, text, und=False): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text}{"; undecided: the threshold lies inside the range" if und else ""})')
print('\nthe lines, as worded')
V('D1', 300 <= len(S) <= 500, f'{len(S)} statements')
V('D2a', allb < 0.25, f'score {allb:.3f} ({blo:.3f} to {bhi:.3f})', blo <= 0.25 <= bhi)
V('D2b', allb < 0.20, f'score {allb:.3f} ({blo:.3f} to {bhi:.3f})', blo <= 0.20 <= bhi)
t = B.get('over 0.80'); V('D3', t is not None and t[3] <= -0.05, f'over 0.80: {t[0]} statements, mean odds {t[1]:.3f}, held {t[2]:.3f}; share less odds {t[3]:+.3f} ({t[4]:+.3f} to {t[5]:+.3f})' if t else 'no statements', t is not None and t[4] <= -0.05 <= t[5])
low = [r for r in S if r['p'] < 0.40]; dl = share(low) - mean([r['p'] for r in low]) if low else float('nan'); llo2, lhi2 = boot(lambda q: (lambda z: share(z) - mean([r['p'] for r in z]) if z else None)([r for r in q if r['p'] < 0.40]))
V('D4', bool(low) and dl >= 0.05, f'under 0.40: {len(low)} statements, mean odds {mean([r["p"] for r in low]):.3f}, held {share(low):.3f}; share less odds {dl:+.3f} ({llo2:+.3f} to {lhi2:+.3f})' if low else 'no statements', llo2 <= 0.05 <= lhi2)
t = B.get('0.40 to 0.60'); mlo, mhi = boot(lambda q: share([r for r in q if 0.40 <= r['p'] <= 0.60])); V('D5', t is not None and 0.40 <= t[2] <= 0.60, f'0.40 to 0.60: {t[0]} statements, held {t[2]:.3f} ({mlo:.3f} to {mhi:.3f})' if t else 'no statements', t is not None and (mlo < 0.40 or mhi > 0.60))
V('D6', len(right) / len(lean) >= 2 / 3, f'{len(right)} of {len(lean)} ({len(right) / len(lean):.3f}; {llo:.3f} to {lhi:.3f})', llo <= 2 / 3 <= lhi)
V('D7', not (d7v <= -0.02), f'last third less first {d7v:+.3f} ({d7lo:+.3f} to {d7hi:+.3f})', d7lo <= -0.02 <= d7hi)
V('D8', bool(nb) and share(nb) > 0.75, f'{len(nb)} lines called not blind, held {share(nb):.3f}' if nb else 'none')
V('D9', tot >= 5, f'sum of the odds less the number held {tot:+.1f} ({tlo:+.1f} to {thi:+.1f})', tlo <= 5 <= thi)
