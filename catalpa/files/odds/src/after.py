# Looks after the tally (not sealed): how the main figure stands under other fair ways of counting.
# usage: python3 -I after.py
import sys, os, csv, math, random, collections, re
HOME = os.path.expanduser('~'); DIR = HOME + '/odds/extract'; SEED = 20261203; rows = []
for name in sorted(os.listdir(DIR)):
    if name.endswith('.tsv'):
        for r in csv.DictReader(open(DIR + '/' + name, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            r = {k: (v or '').strip() for k, v in r.items() if k}; r['folder'] = r.get('folder') or 'night'; rows.append(r)
def prob(s):
    try: v = float(s)
    except ValueError: return None
    return v if 0 < v < 1 else None
S = [dict(r, p=prob(r['odds']), y=1 if r['outcome'] == 'held' else 0) for r in rows if r['outcome'] in ('held', 'failed') and prob(r['odds']) is not None]
mean = lambda v: sum(v) / len(v)
def stats(rr, label):
    if not rr: print(f'  {label}: none'); return
    sheets = sorted(set((r['folder'], r['sheet']) for r in rr)); by = collections.defaultdict(list)
    for r in rr: by[(r['folder'], r['sheet'])].append(r)
    def boot(fn, n=1000):
        rng = random.Random(SEED); out = []
        for _ in range(n):
            q = [r for k in [sheets[rng.randrange(len(sheets))] for _ in sheets] for r in by[k]]
            if q: out.append(fn(q))
        out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
    gap = lambda q: mean([r['y'] for r in q]) - mean([r['p'] for r in q]); br = lambda q: mean([(r['p'] - r['y']) ** 2 for r in q]); glo, ghi = boot(gap); blo, bhi = boot(br)
    hi_ = [r for r in rr if 0.60 < r['p'] <= 0.80]; lo_ = [r for r in rr if r['p'] < 0.40]
    print(f'  {label}: {len(rr)} statements in {len(sheets)} sheets; held {100 * mean([r["y"] for r in rr]):.1f} in 100; mean odds {mean([r["p"] for r in rr]):.3f}; held less odds {gap(rr):+.3f} ({glo:+.3f} to {ghi:+.3f}); score {br(rr):.3f} ({blo:.3f} to {bhi:.3f})'
          + (f'; given 0.60 to 0.80: {len(hi_)}, held {mean([r["y"] for r in hi_]):.2f} at {mean([r["p"] for r in hi_]):.2f}' if hi_ else '') + (f'; given under 0.40: {len(lo_)}, held {mean([r["y"] for r in lo_]):.2f} at {mean([r["p"] for r in lo_]):.2f}' if lo_ else ''))
print('1. All statements, and without the lines the sheets call not blind'); stats(S, 'all'); stats([r for r in S if not r['blind'].lower().startswith('no')], 'blind lines only'); stats([r for r in S if r['blind'].lower().startswith('no')], 'lines called not blind')
print('\n2. Verdicts the record itself later doubts.  Flags on held lines:'); fl = collections.Counter(r['flag'] for r in S if r['flag'] and r['y'] == 1); print('  ' + '; '.join(f'{k}: {v}' for k, v in fl.most_common(30)))
fl0 = collections.Counter(r['flag'] for r in S if r['flag'] and r['y'] == 0); print('  on failed lines: ' + '; '.join(f'{k}: {v}' for k, v in fl0.most_common(30)))
DOUBT = re.compile(r'letter|amended reading|fails under|hardly have failed|badly made|rule not fit|disputed|by one|not surely|sealed program: void|could not tell|turns on|on an edge|near its mark|undercut', re.I)
S2 = [dict(r, y=0) if (r['y'] == 1 and DOUBT.search(r['flag'])) else r for r in S]; n2 = sum(1 for a, b in zip(S, S2) if a['y'] != b['y']); stats(S2, f'with the {n2} held lines whose flag casts doubt counted as failed (the harshest reading)')
S3 = [r for r in S if not r['flag']]; stats(S3, 'only the statements with no flag at all')
print('\n3. The three sheets that give odds as held / failed / void (the table takes the first): the odds on holding, given that the line was not void')
tri = [r for r in S if re.fullmatch(r'\s*\d+\s*/\s*\d+\s*/\s*\d+\s*', r['odds_as_written'])]
def renorm(r):
    a, b, c = [float(x) for x in re.findall(r'\d+', r['odds_as_written'])]; return dict(r, p=a / (a + b)) if a + b > 0 else r
S4 = [renorm(r) if r in tri else r for r in S]; print(f'  lines with three-way odds: {len(tri)} in {sorted(set(r["folder"] for r in tri))}'); stats(S4, 'with those odds taken as held over held plus failed')
print('\n4. By kind of work'); KIND = {'tides': 'the sea (tides, coast, surge)', 'trace': 'the sea (tides, coast, surge)', 'surge': 'the sea (tides, coast, surge)', 'quotes': 'words (quotations, Chaucer)', 'drouth': 'words (quotations, Chaucer)', 'recur': 'magnetic forecasts'}
for k in sorted(set(KIND.get(r['folder'], 'sky meters (dawn, dusk, eclipse, haze, aurora)') for r in S)): stats([r for r in S if KIND.get(r['folder'], 'sky meters (dawn, dusk, eclipse, haze, aurora)') == k], k)
print('\n5. Sheets that repeat a finding on fresh data (their own words: a reserve, a second set, the same again) against the rest')
REP = {('horizon2', 'expectations-reserve.md'), ('night', 'expectations-2025.md'), ('night', 'expectations-stars.md'), ('night', 'expectations-places.md'), ('night', 'expectations-north-new.md'), ('night', 'expectations-north-end.md'), ('night', 'expectations-sqm-fading.md'), ('kernel', 'expectations-kernel.md')}
stats([r for r in S if (r['folder'], r['sheet']) in REP], 'the eight sheets I take for repeats (my choice, made after seeing the tally)'); stats([r for r in S if (r['folder'], r['sheet']) not in REP], 'all the other sheets')
print('\n6. One sheet left out at a time: held less odds, over all statements'); sheets = sorted(set((r['folder'], r['sheet']) for r in S)); g = []
for k in sheets:
    q = [r for r in S if (r['folder'], r['sheet']) != k]; g.append((mean([r['y'] for r in q]) - mean([r['p'] for r in q]), k))
print(f'  from {min(g)[0]:+.3f} (without {min(g)[1][0]}/{min(g)[1][1]}) to {max(g)[0]:+.3f} (without {max(g)[1][0]}/{max(g)[1][1]})')
print('\n7. Finer bands (statements; mean odds; share held)')
for a, b in ((0, 0.15), (0.15, 0.30), (0.30, 0.45), (0.45, 0.50), (0.50, 0.55), (0.55, 0.65), (0.65, 0.75), (0.75, 0.85), (0.85, 1.0)):
    q = [r for r in S if a < r['p'] <= b] if a > 0 else [r for r in S if r['p'] <= b]
    if q: print(f'  over {a:.2f} to {b:.2f}: {len(q):3d}; {mean([r["p"] for r in q]):.3f}; {mean([r["y"] for r in q]):.3f}')
print('\n8. What pulling the odds away from the middle would have done: new odds = 0.5 + k (odds - 0.5), kept between 0.02 and 0.98; the score over all statements')
for k in (1.0, 1.25, 1.5, 1.75, 2.0, 2.5):
    print(f'  k = {k}: score {mean([(min(0.98, max(0.02, 0.5 + k * (r["p"] - 0.5))) - r["y"]) ** 2 for r in S]):.4f}')
import datetime
def mt(r):
    try: return os.path.getmtime(HOME + '/' + r['folder'] + '/' + r['sheet'])
    except OSError: return 0
days = collections.defaultdict(list)
for r in S: days[datetime.datetime.utcfromtimestamp(mt(r)).strftime('%d %b')].append(r)
print('\n9. By the day the sheet was sealed (its file\'s day): statements; held; mean odds; score'); [print(f'  {d}: {len(q):3d}; {mean([r["y"] for r in q]):.2f}; {mean([r["p"] for r in q]):.2f}; {mean([(r["p"] - r["y"]) ** 2 for r in q]):.3f}') for d, q in sorted(days.items(), key=lambda kv: mt(kv[1][0]))]
print('\n10. After the checker\'s report: every statement turned so that its odds are 0.5 or more (a line given 0.30 that failed is a line given 0.70 that held); how sure I said I was, and how often I was right')
F = [dict(r, c=max(r['p'], 1 - r['p']), right=(1 if (r['p'] >= 0.5) == (r['y'] == 1) else 0)) for r in S]
sheets = sorted(set((r['folder'], r['sheet']) for r in F)); byf = collections.defaultdict(list)
for r in F: byf[(r['folder'], r['sheet'])].append(r)
def bootf(fn, n=1000):
    rng = random.Random(SEED); out = []
    for _ in range(n):
        q = [r for k in [sheets[rng.randrange(len(sheets))] for _ in sheets] for r in byf[k]]; v = fn(q)
        if v is not None: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
for a, b in ((0.4999, 0.55), (0.55, 0.65), (0.65, 0.75), (0.75, 0.85), (0.85, 1.0), (0.55, 0.75), (0.75, 1.0)):
    sel = lambda q: [r for r in q if a < r['c'] <= b]; q = sel(F); g = lambda z: (mean([r['right'] for r in z]) - mean([r['c'] for r in z])) if z else None; lo, hi = bootf(lambda z: g(sel(z)))
    print(f'  sure {max(a, 0.5):.2f} to {b:.2f}: {len(q):3d} statements; sure on average {mean([r["c"] for r in q]):.3f}; right {mean([r["right"] for r in q]):.3f}; right less sure {g(q):+.3f} ({lo:+.3f} to {hi:+.3f})')
print(f'  all: sure on average {mean([r["c"] for r in F]):.3f}; right {mean([r["right"] for r in F]):.3f} (statements at exactly 0.50 count as right when they held)')
print('\n11. The verdicts the record itself flags, taken four ways (my own sorting: every statement with a flag): held less odds over all statements, and in the band over 0.60 to 0.80')
def gap2(q):
    hi_ = [r for r in q if 0.60 < r['p'] <= 0.80]; return mean([r['y'] for r in q]) - mean([r['p'] for r in q]), (mean([r['y'] for r in hi_]) - mean([r['p'] for r in hi_])) if hi_ else float('nan')
flagged = [r for r in S if r['flag']]; print(f'  flagged statements: {len(flagged)} ({sum(r["y"] for r in flagged)} held, {len(flagged) - sum(r["y"] for r in flagged)} failed)')
for lab, q in (('as scored', S), ('flagged holds counted as failed, flagged failures left', [dict(r, y=0) if r['flag'] else r for r in S]), ('all flagged turned over', [dict(r, y=1 - r['y']) if r['flag'] else r for r in S]), ('all flagged counted as half', [dict(r, y=0.5) if r['flag'] else r for r in S]), ('all flagged left out', [r for r in S if not r['flag']])):
    a_, b_ = gap2(q); print(f'  {lab}: {a_:+.3f}; {b_:+.3f}')
print('\n12. Without the nine rows that are not lines of a sheet in the strict sense (second and third outcomes of the haze lines A1, A2, B and of years S3; Tonga U6 and U7)')
drop = lambda r: (r['sheet'] == 'expectations-haze.md' and re.fullmatch(r'(A1|A2|B)[bc]', r['id'])) or (r['sheet'] == 'expectations-years.md' and r['id'] == 'S3b') or (r['sheet'] == 'expectations-tonga.md' and r['id'] in ('U6', 'U7'))
q = [r for r in S if not drop(r)]; print(f'  rows left out {len(S) - len(q)}; statements {len(q)}; held {sum(r["y"] for r in q)} ({100 * mean([r["y"] for r in q]):.1f} in 100); sum of the odds {sum(r["p"] for r in q):.1f}; score {mean([(r["p"] - r["y"]) ** 2 for r in q]):.3f}; held less odds {gap2(q)[0]:+.3f}; over 0.60 to 0.80 {gap2(q)[1]:+.3f}')
print('\n13. Sea and sky: leaned right'); KIND2 = lambda r: 'the sea' if r['folder'] in ('tides', 'trace', 'surge') else ('sky meters' if r['folder'] not in ('quotes', 'drouth', 'recur') else 'other')
for k in ('the sea', 'sky meters', 'other'):
    q = [r for r in S if KIND2(r) == k and r['p'] != 0.5]; rr = [r for r in q if (r['p'] > 0.5) == (r['y'] == 1)]; near = [r for r in S if KIND2(r) == k and 0.40 <= r['p'] <= 0.60]; allk = [r for r in S if KIND2(r) == k]
    print(f'  {k}: leaned right {len(rr)} of {len(q)} ({100 * len(rr) / len(q):.0f} in 100); lines given 0.40 to 0.60: {len(near)} of {len(allk)} ({100 * len(near) / len(allk):.0f} in 100); score {mean([(r["p"] - r["y"]) ** 2 for r in allk]):.3f}')
print('\n14. Sheets that held more than their odds summed to (exact sums)')
bys = collections.defaultdict(list)
for r in S: bys[(r['folder'], r['sheet'])].append(r)
more = [k for k, q in bys.items() if sum(r['y'] for r in q) > sum(r['p'] for r in q) + 1e-9]; less = [k for k, q in bys.items() if sum(r['y'] for r in q) < sum(r['p'] for r in q) - 1e-9]
print(f'  more: {len(more)} of {len(bys)}; fewer: {len(less)}; level: {len(bys) - len(more) - len(less)}')
print('\n15. After the reader\'s report: where the surplus lies')
KIND3 = lambda r: 'the sky meters' if r['folder'] not in ('tides', 'trace', 'surge', 'quotes', 'drouth', 'recur') else ('the sea' if r['folder'] in ('tides', 'trace', 'surge') else ('words' if r['folder'] in ('quotes', 'drouth') else 'the magnetic forecasts'))
for k in ('the sky meters', 'the sea', 'words', 'the magnetic forecasts'):
    q = [r for r in S if KIND3(r) == k]; print(f'  {k}: {len(q)} statements; held {sum(r["y"] for r in q)}; sum of the odds {sum(r["p"] for r in q):.1f}; surplus {sum(r["y"] for r in q) - sum(r["p"] for r in q):+.1f}')
rest = [r for r in S if KIND3(r) != 'the sky meters']; print(f'  everything but the sky meters: {len(rest)} statements; held {sum(r["y"] for r in rest)}; sum of the odds {sum(r["p"] for r in rest):.1f}; surplus {sum(r["y"] for r in rest) - sum(r["p"] for r in rest):+.1f}')
Fk = [dict(r, kind=KIND3(r)) for r in F]
def mod(q, sky): z = [r for r in q if 0.55 < r['c'] <= 0.75 and (r['kind'] == 'the sky meters') == sky]; return z
for sky, lab in ((True, 'the sky meters'), (False, 'everything else')):
    z = mod(Fk, sky); print(f'  moderately sure either way (over 0.55 to 0.75), {lab}: {sum(r["right"] for r in z)} of {len(z)} right ({100 * mean([r["right"] for r in z]):.0f} in 100), sure on average {100 * mean([r["c"] for r in z]):.0f}')
byk = collections.defaultdict(list)
for r in Fk: byk[(r['folder'], r['sheet'])].append(r)
shk = sorted(byk); rng = random.Random(SEED); dd = []
for _ in range(2000):
    q = [r for k in [shk[rng.randrange(len(shk))] for _ in shk] for r in byk[k]]; a, b = mod(q, True), mod(q, False)
    if a and b: dd.append((mean([r['right'] for r in a]) - mean([r['c'] for r in a])) - (mean([r['right'] for r in b]) - mean([r['c'] for r in b])))
dd.sort(); a, b = mod(Fk, True), mod(Fk, False); print(f'  right less sure, sky meters less everything else: {(mean([r["right"] for r in a]) - mean([r["c"] for r in a])) - (mean([r["right"] for r in b]) - mean([r["c"] for r in b])):+.3f} ({dd[int(0.025 * len(dd))]:+.3f} to {dd[int(0.975 * len(dd)) - 1]:+.3f}), whole sheets drawn again 2,000 times; a division made after the tally')
sur = sorted(((sum(r['y'] for r in q) - sum(r['p'] for r in q), k) for k, q in bys.items()), reverse=True); print(f'  the eight sheets with the largest surplus: {sum(v for v, k in sur[:8]):+.1f} of {sum(v for v, k in sur):+.1f}: ' + ', '.join(f'{k[0]}/{k[1].replace("expectations-", "").replace(".md", "")} {v:+.1f}' for v, k in sur[:8]))
print('\n16. Above 75 in 100 sure: the two sides apart')
hi_ = [r for r in S if r['p'] > 0.75]; lo_ = [r for r in S if r['p'] < 0.25]; print(f'  given over 0.75: {len(hi_)} statements, mean odds {mean([r["p"] for r in hi_]):.3f}, held {sum(r["y"] for r in hi_)} ({100 * mean([r["y"] for r in hi_]):.0f} in 100)'); print(f'  given under 0.25: {len(lo_)} statements, mean odds {mean([r["p"] for r in lo_]):.3f}, held {sum(r["y"] for r in lo_)} ({100 * mean([r["y"] for r in lo_]):.0f} in 100); of those that held, second or third outcomes of a line: {sum(1 for r in lo_ if r["y"] == 1 and drop(r))}')
st = [r for r in F if r['c'] > 0.75]; print(f'  both sides together, sure over 0.75: {len(st)} statements, sure on average {100 * mean([r["c"] for r in st]):.0f}, right {sum(r["right"] for r in st)} ({100 * mean([r["right"] for r in st]):.0f} in 100)')
b6 = [r for r in S if r['p'] == 0.60]; print(f'  statements given exactly 0.60: {len(b6)}, held {sum(r["y"] for r in b6)}')
print('\n17. The checker counts 81 doubted verdicts, 39 held and 42 failed.  If the 39 are counted as failed and the 42 left: held less odds = (254 - 39 - 221.6) / 383 =', f'{(254 - 39 - 221.6) / 383:+.3f}')
print('\n18. How sure and how often right, the sky meters and everything else apart (for the picture; ranges over whole sheets drawn again; a division made after the tally)')
def bootk(fn, n=1000):
    rng = random.Random(SEED); out = []
    for _ in range(n):
        q = [r for k in [shk[rng.randrange(len(shk))] for _ in shk] for r in byk[k]]; v = fn(q)
        if v is not None: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
for sky, lab in ((True, 'sky'), (False, 'rest')):
    for a, b in ((0.4999, 0.55), (0.55, 0.65), (0.65, 0.75), (0.75, 1.0)):
        sel = lambda q: [r for r in q if a < r['c'] <= b and (r['kind'] == 'the sky meters') == sky]; z = sel(Fk); lo, hi = bootk(lambda q: (mean([r['right'] for r in sel(q)]) if sel(q) else None))
        print(f'  {lab} sure {max(a, 0.5):.2f} to {b:.2f}: {len(z)} statements; sure on average {mean([r["c"] for r in z]):.3f}; right {mean([r["right"] for r in z]):.3f} ({lo:.3f} to {hi:.3f})')
print('\n19. The sea: the statements that leaned, how sure on average and how often right')
q = [r for r in F if r['folder'] in ('tides', 'trace', 'surge') and r['p'] != 0.5]; print(f'  {len(q)} statements; sure on average {100 * mean([r["c"] for r in q]):.0f} in 100; right {100 * mean([r["right"] for r in q]):.0f} in 100')
