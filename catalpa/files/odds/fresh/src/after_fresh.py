# Looks made after the sealed scoring of the fresh forecasters (none of this was sealed; every figure here was chosen knowing score.out).
# usage: python3 -I after_fresh.py [BASE dir, default ~/odds/fresh]
import csv, os, sys, random, collections
HOME = os.path.expanduser('~'); BASE = sys.argv[1] if len(sys.argv) > 1 else HOME + '/odds/fresh'; SEED = 20261203
key = list(csv.DictReader(open(HOME + '/odds/fresh/key.private.tsv'), delimiter='\t')); rows = {}
for name in ('early.tsv', 'late.tsv', 'night.tsv'):
    for r in csv.DictReader(open(f'{HOME}/odds/extract/{name}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {k: (v or '').strip() for k, v in r.items() if k}; rows[(r.get('folder') or 'night', r['sheet'], r['id'])] = r
SKY = lambda f: f not in ('tides', 'trace', 'surge', 'quotes', 'drouth', 'recur')
def read(path):
    d = {}
    if not os.path.exists(path): return None
    for line in open(path, encoding='utf-8'):
        q = line.rstrip('\n').split('\t')
        if len(q) >= 2:
            try: d[q[0].strip()] = min(0.99, max(0.01, float(q[1])))
            except ValueError: pass
    return d
L = []
for k in key:
    a = [read(f'{BASE}/answers/{k["n"]}-{j}.tsv') for j in (1, 2)] + [read(f'{BASE}/answers-plain/{k["n"]}-3.tsv')]
    for i in k['ids'].split():
        r = rows[(k['folder'], k['sheet'], i)]
        try: p = float(r['odds'])
        except ValueError: continue
        if r['outcome'] not in ('held', 'failed') or not (0 < p < 1) or a[0] is None or a[1] is None or i not in a[0] or i not in a[1]: continue
        L.append(dict(n=k['n'], id=i, mine=p, y=1.0 if r['outcome'] == 'held' else 0.0, f1=a[0][i], f2=a[1][i], f3=(a[2] or {}).get(i), sky=SKY(k['folder'])))
mean = lambda v: sum(v) / len(v) if v else float('nan')
def boot(q, fn, n=1000):
    by = collections.defaultdict(list); [by[r['n']].append(r) for r in q]; sheets = sorted(by); rng = random.Random(SEED); out = []
    for _ in range(n):
        z = [r for s in [sheets[rng.randrange(len(sheets))] for _ in sheets] for r in by[s]]
        try: out.append(fn(z))
        except ZeroDivisionError: pass
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
print(f'lines: {len(L)} (sky-meter sheets {sum(1 for r in L if r["sky"])}, other {sum(1 for r in L if not r["sky"])})')

# 1. each statement counted on its likelier side: how sure, how often right
def folded(q, c):
    z = [(max(r[c], 1 - r[c]), 1.0 if (r[c] > 0.5) == (r['y'] == 1) else 0.0) for r in q if r[c] != 0.5]
    return len(z), mean([s for s, _ in z]), mean([w for _, w in z])
def gap(q, c): n, s, w = folded(q, c); return w - s
print('\n1. each statement on its likelier side (lines at 0.5 left out): lines, how sure on average, share right, right less sure (range: whole sheets drawn again)')
for nm, q in (('all', L), ('sky-meter sheets', [r for r in L if r['sky']]), ('other sheets', [r for r in L if not r['sky']])):
    for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
        n, s, w = folded(q, c); lo, hi = boot(q, lambda z: gap(z, c)); print(f'   {nm:17s} {cn:18s} {n:4d}  {s:.3f}  {w:.3f}  {w - s:+.3f} ({lo:+.3f} to {hi:+.3f})')
    d = (gap(q, 'f1') + gap(q, 'f2')) / 2 - gap(q, 'mine'); lo, hi = boot(q, lambda z: (gap(z, 'f1') + gap(z, 'f2')) / 2 - gap(z, 'mine')); print(f'   {nm:17s} their gap less mine: {d:+.3f} ({lo:+.3f} to {hi:+.3f})')
print('   by how sure (the odds on the likelier side): lines, how sure, share right')
for lo_, hi_, nm in ((0.5, 0.55, 'over 0.50 to 0.55'), (0.55, 0.75, 'over 0.55 to 0.75'), (0.75, 1.0, 'over 0.75')):
    for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
        z = [(max(r[c], 1 - r[c]), 1.0 if (r[c] > 0.5) == (r['y'] == 1) else 0.0) for r in L if r[c] != 0.5 and lo_ < max(r[c], 1 - r[c]) <= hi_]
        print(f'     {nm:18s} {cn:18s} {len(z):4d}  {mean([s for s, _ in z]):.3f}  {mean([w for _, w in z]):.3f}')
    for sk, sn in ((True, 'sky'), (False, 'other')):
        for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
            z = [(max(r[c], 1 - r[c]), 1.0 if (r[c] > 0.5) == (r['y'] == 1) else 0.0) for r in L if r['sky'] == sk and r[c] != 0.5 and lo_ < max(r[c], 1 - r[c]) <= hi_]
            print(f'       {sn:5s} {nm:18s} {cn:18s} {len(z):4d}  {mean([s for s, _ in z]):.3f}  {mean([w for _, w in z]):.3f}')

# 2. how alike are the odds
def corr(x, y):
    mx, my = mean(x), mean(y); sx = sum((a - mx) ** 2 for a in x) ** 0.5; sy = sum((b - my) ** 2 for b in y) ** 0.5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)
print('\n2. how alike the odds are, line by line')
print(f'   the two forecasters of a sheet: correlation {corr([r["f1"] for r in L], [r["f2"] for r in L]):.3f}; mean difference {mean([abs(r["f1"] - r["f2"]) for r in L]):.3f}; largest {max(abs(r["f1"] - r["f2"]) for r in L):.2f}')
print(f'   each forecaster and I: correlation {corr([r["f1"] for r in L], [r["mine"] for r in L]):.3f} and {corr([r["f2"] for r in L], [r["mine"] for r in L]):.3f}; mean difference {mean([abs(r["f1"] - r["mine"]) for r in L]):.3f} and {mean([abs(r["f2"] - r["mine"]) for r in L]):.3f}')
same_side = sum(1 for r in L for c in ('f1', 'f2') if r['mine'] != 0.5 and r[c] != 0.5 and (r['mine'] > 0.5) == (r[c] > 0.5)); n_side = sum(1 for r in L for c in ('f1', 'f2') if r['mine'] != 0.5 and r[c] != 0.5)
print(f'   on the same side of 0.5 as I: {same_side} of {n_side} (each forecaster against me, lines where neither is at 0.5)')
far = lambda c: mean([abs(r[c] - 0.5) for r in L]); print(f'   mean distance of the odds from 0.5: mine {far("mine"):.3f}; the two forecasters {far("f1"):.3f} and {far("f2"):.3f}')

# 3. where the score was won and lost
print('\n3. the score, line by line: the sum of (my squared miss less theirs), the mean of the two forecasters')
d = [(r, (r['mine'] - r['y']) ** 2 - ((r['f1'] - r['y']) ** 2 + (r['f2'] - r['y']) ** 2) / 2) for r in L]
won = [x for x in d if x[1] > 0]; lost = [x for x in d if x[1] < 0]
print(f'   lines where they did better: {len(won)}, gaining {sum(v for _, v in won):.2f} in all; where I did better: {len(lost)}, {-sum(v for _, v in lost):.2f} in all; net {sum(v for _, v in d):+.2f} over {len(L)} lines ({sum(v for _, v in d) / len(L):+.4f} a line)')
print('   the ten lines where they lost most (sheet, id, outcome, my odds, theirs):'); [print(f'     {r["n"]} {r["id"]:4s} {"held  " if r["y"] else "failed"} {r["mine"]:.2f}  {r["f1"]:.2f} {r["f2"]:.2f}   {v:+.3f}') for r, v in sorted(d, key=lambda x: x[1])[:10]]
print('   the ten lines where they gained most:'); [print(f'     {r["n"]} {r["id"]:4s} {"held  " if r["y"] else "failed"} {r["mine"]:.2f}  {r["f1"]:.2f} {r["f2"]:.2f}   {v:+.3f}') for r, v in sorted(d, key=lambda x: -x[1])[:10]]
ws = [r for r in L if (r['mine'] > 0.5) != ((r['f1'] + r['f2']) / 2 > 0.5) and r['mine'] != 0.5 and (r['f1'] + r['f2']) / 2 != 0.5]
print(f'   lines where the mean of the two forecasters stood on the other side of 0.5 from me: {len(ws)}; I was right on {sum(1 for r in ws if (r["mine"] > 0.5) == (r["y"] == 1))}, they on {sum(1 for r in ws if (r["mine"] > 0.5) != (r["y"] == 1))}')

# 4. mine and theirs together
br = lambda q, get: mean([(get(r) - r['y']) ** 2 for r in q])
both = lambda r: (r['mine'] + (r['f1'] + r['f2']) / 2) / 2
lo, hi = boot(L, lambda z: br(z, both) - br(z, lambda r: r['mine']))
print(f'\n4. the mean of my odds and theirs (the mean of the two forecasters) scores {br(L, both):.3f}; mine {br(L, lambda r: r["mine"]):.3f}; the mean of the two forecasters {br(L, lambda r: (r["f1"] + r["f2"]) / 2):.3f}; together less mine {br(L, both) - br(L, lambda r: r["mine"]):+.3f} ({lo:+.3f} to {hi:+.3f})')
for nm, q in (('sky-meter sheets', [r for r in L if r['sky']]), ('other sheets', [r for r in L if not r['sky']])): print(f'   {nm}: together {br(q, both):.3f}; mine {br(q, lambda r: r["mine"]):.3f}; theirs {(br(q, lambda r: r["f1"]) + br(q, lambda r: r["f2"])) / 2:.3f}')

# 5. held less odds, with ranges, for them alone
print('\n5. held less odds (ranges: whole sheets drawn again)')
for nm, q in (('all', L), ('sky-meter sheets', [r for r in L if r['sky']]), ('other sheets', [r for r in L if not r['sky']])):
    for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
        g = lambda z: mean([r['y'] for r in z]) - mean([r[c] for r in z]); lo, hi = boot(q, g); print(f'   {nm:17s} {cn:18s} {g(q):+.3f} ({lo:+.3f} to {hi:+.3f})')

# 6. the two sides apart: lines given more than even odds, and lines given less
print('\n6. the two sides apart: lines, mean odds, share held, held less odds (range: whole sheets drawn again)')
for nm, q in (('all', L), ('sky-meter sheets', [r for r in L if r['sky']]), ('other sheets', [r for r in L if not r['sky']])):
    for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
        for side, sn in ((1, 'given over 0.5'), (-1, 'given under 0.5')):
            z = [r for r in q if (r[c] - 0.5) * side > 0]
            if not z: continue
            g = lambda w: (lambda v: mean([r['y'] for r in v]) - mean([r[c] for r in v]))([r for r in w if (r[c] - 0.5) * side > 0]); lo, hi = boot(q, g)
            print(f'   {nm:17s} {cn:18s} {sn:16s} {len(z):4d}  {mean([r[c] for r in z]):.3f}  {mean([r["y"] for r in z]):.3f}  {g(q):+.3f} ({lo:+.3f} to {hi:+.3f})')

# 7. the eight set aside (they carried my memory index), sheet by sheet
print('\n7. the eight set aside, sheet by sheet: lines; score with the index, without (mean of the two clean forecasters), mine; mean distance between its odds and the clean ones; between the two clean ones')
W = []
for k in key:
    aw = read(f'{BASE}/answers-with-index/{k["n"]}-1.tsv')
    if aw is None: continue
    for r in L:
        if r['n'] == k['n'] and r['id'] in aw: W.append(dict(r, fw=aw[r['id']]))
tot = 0
for s in sorted(set(r['n'] for r in W)):
    q = [r for r in W if r['n'] == s]; a = mean([(r['fw'] - r['y']) ** 2 for r in q]); b = mean([((r['f1'] - r['y']) ** 2 + (r['f2'] - r['y']) ** 2) / 2 for r in q]); tot += (a - b) * len(q)
    print(f'   {s}: {len(q):3d}  {a:.3f} {b:.3f} {mean([(r["mine"] - r["y"]) ** 2 for r in q]):.3f}   {mean([abs(r["fw"] - (r["f1"] + r["f2"]) / 2) for r in q]):.3f}  {mean([abs(r["f1"] - r["f2"]) for r in q]):.3f}')
print(f'   all: {len(W)} lines; the sum of (its squared miss less the clean ones\') {tot:+.2f}')
d = sorted(((r, (r['fw'] - r['y']) ** 2 - ((r['f1'] - r['y']) ** 2 + (r['f2'] - r['y']) ** 2) / 2) for r in W), key=lambda x: x[1])
print('   the six lines where the one with the index gained most (sheet, id, outcome, its odds, the clean two, mine):'); [print(f'     {r["n"]} {r["id"]:4s} {"held  " if r["y"] else "failed"} {r["fw"]:.2f}  {r["f1"]:.2f} {r["f2"]:.2f}  {r["mine"]:.2f}   {v:+.3f}') for r, v in d[:6]]
print('   the four where it lost most:'); [print(f'     {r["n"]} {r["id"]:4s} {"held  " if r["y"] else "failed"} {r["fw"]:.2f}  {r["f1"]:.2f} {r["f2"]:.2f}  {r["mine"]:.2f}   {v:+.3f}') for r, v in d[-4:]]
P3 = [r for r in L if r['f3'] is not None]
print(f'\n8. the third forecaster (brief without the sentence) against the two: mean difference from the mean of the two {mean([abs(r["f3"] - (r["f1"] + r["f2"]) / 2) for r in P3]):.3f}; correlation with it {corr([r["f3"] for r in P3], [(r["f1"] + r["f2"]) / 2 for r in P3]):.3f}; on its likelier side: sure {folded(P3, "f3")[1]:.3f}, right {folded(P3, "f3")[2]:.3f}')

# 9. two differences apart: between the kinds of sheet (for one pricer), and between pricers (on one kind of sheet); each statement on its likelier side, right less sure
print('\n9. right less sure, on the likelier side: the sky-meter sheets less the other sheets, for each pricer (range: whole sheets drawn again)')
SK = lambda z: [r for r in z if r['sky']]; OT = lambda z: [r for r in z if not r['sky']]
for c, cn in (('mine', 'mine'), ('f1', 'first forecasters'), ('f2', 'second forecasters')):
    g = lambda z: gap(SK(z), c) - gap(OT(z), c); lo, hi = boot(L, g); print(f'   {cn:18s} {g(L):+.3f} ({lo:+.3f} to {hi:+.3f})')
g = lambda z: (gap(SK(z), 'f1') + gap(SK(z), 'f2')) / 2 - (gap(OT(z), 'f1') + gap(OT(z), 'f2')) / 2 - (gap(SK(z), 'mine') - gap(OT(z), 'mine')); lo, hi = boot(L, g)
print(f'   theirs (mean of the two) less mine: {g(L):+.3f} ({lo:+.3f} to {hi:+.3f})')
print('   how sure on average, on the likelier side: the forecasters (mean of the two) less mine')
for nm, q in (('all', L), ('sky-meter sheets', SK(L)), ('other sheets', OT(L))):
    s = lambda z: (folded(z, 'f1')[1] + folded(z, 'f2')[1]) / 2 - folded(z, 'mine')[1]; lo, hi = boot(q, s); w = lambda z: (folded(z, 'f1')[2] + folded(z, 'f2')[2]) / 2 - folded(z, 'mine')[2]; wlo, whi = boot(q, w)
    print(f'   {nm:17s} sure: {s(q):+.3f} ({lo:+.3f} to {hi:+.3f});  right: {w(q):+.3f} ({wlo:+.3f} to {whi:+.3f})')

# 10. added after the two readers' reports (3 December, evening): the plain count, and "sure" on the same statements for everyone
print('\n10. the plain count: statements, held, and the sum of the odds')
print(f'   all: {len(L)} statements; held {sum(r["y"] for r in L):.0f}; my odds sum to {sum(r["mine"] for r in L):.1f}; the first forecasters\' to {sum(r["f1"] for r in L):.1f}; the second\'s to {sum(r["f2"] for r in L):.1f}')
for nm, q in (('sky-meter sheets', SK(L)), ('other sheets', OT(L))): print(f'   {nm}: {len(q)} statements; held {sum(r["y"] for r in q):.0f}; my odds sum to {sum(r["mine"] for r in q):.1f}; the first forecasters\' to {sum(r["f1"] for r in q):.1f}; the second\'s to {sum(r["f2"] for r in q):.1f}')
print('   how sure, on the same statements for everyone (a statement at exactly 0.5 counted as sure 0.5): the forecasters (mean of the two) less mine')
sure_all = lambda z, c: mean([max(r[c], 1 - r[c]) for r in z])
for nm, q in (('all', L), ('sky-meter sheets', SK(L)), ('other sheets', OT(L))):
    g = lambda z: (sure_all(z, 'f1') + sure_all(z, 'f2')) / 2 - sure_all(z, 'mine'); lo, hi = boot(q, g); print(f'   {nm:17s} mine {sure_all(q, "mine"):.3f}; theirs {sure_all(q, "f1"):.3f} and {sure_all(q, "f2"):.3f}; theirs less mine {g(q):+.3f} ({lo:+.3f} to {hi:+.3f})')
print(f'   statements at exactly 0.5: mine {sum(1 for r in L if r["mine"] == 0.5)}; the first forecasters {sum(1 for r in L if r["f1"] == 0.5)}; the second {sum(1 for r in L if r["f2"] == 0.5)}')
