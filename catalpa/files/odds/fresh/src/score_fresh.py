# Would a fresh copy have set better odds?  Score two fresh forecasters' odds on sixteen of my sheets against my own odds on the same lines.
# usage: python3 -I score_fresh.py [ANSWERS dir, default ~/odds/fresh/answers]
# "Theirs" is each forecaster's own odds: a score or a share for "them" is the mean of the two forecasters' figures; the same for the mean of their two odds is printed beside it.
import csv, os, sys, random, collections, glob
HOME = os.path.expanduser('~'); AD = sys.argv[1] if len(sys.argv) > 1 else HOME + '/odds/fresh/answers'; SEED = 20261203
key = list(csv.DictReader(open(HOME + '/odds/fresh/key.private.tsv'), delimiter='\t')); rows = {}
for name in ('early.tsv', 'late.tsv', 'night.tsv'):
    for r in csv.DictReader(open(f'{HOME}/odds/extract/{name}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {k: (v or '').strip() for k, v in r.items() if k}; rows[(r.get('folder') or 'night', r['sheet'], r['id'])] = r
SKY = lambda f: f not in ('tides', 'trace', 'surge', 'quotes', 'drouth', 'recur')
L = []; acc = []; odd = []
for k in key:
    files = sorted(glob.glob(f'{AD}/{k["n"]}-*.tsv')); ans = []
    if len(files) > 2: print(f'STOP: sheet {k["n"]} has {len(files)} answer files; two are expected'); sys.exit(1)
    for f in files:
        d = {}
        for line in open(f, encoding='utf-8'):
            q = line.rstrip('\n').split('\t')
            if len(q) >= 2:
                try: v = float(q[1].strip().rstrip('%'))
                except ValueError: continue
                if v > 1: odd.append((os.path.basename(f), q[0].strip(), q[1].strip(), 'taken as in 100')); v = v / 100
                if v <= 0: odd.append((os.path.basename(f), q[0].strip(), q[1].strip(), 'kept as 0.01')); v = 0.01
                if v >= 1: odd.append((os.path.basename(f), q[0].strip(), q[1].strip(), 'kept as 0.99')); v = 0.99
                d[q[0].strip()] = v
        ans.append(d)
    ids = k['ids'].split(); n_scored = 0; missing = []
    for i in ids:
        r = rows[(k['folder'], k['sheet'], i)]
        try: p = float(r['odds'])
        except ValueError: continue
        if r['outcome'] not in ('held', 'failed') or not (0 < p < 1): continue
        got = [a[i] for a in ans if i in a]
        if len(got) < 2: missing.append(i); continue
        L.append(dict(n=k['n'], folder=k['folder'], sheet=k['sheet'], id=i, mine=p, y=1.0 if r['outcome'] == 'held' else 0.0, f=got, fm=sum(got) / 2, sky=SKY(k['folder']))); n_scored += 1
    acc.append((k['n'], k['folder'] + '/' + k['sheet'], len(files), len(ids), n_scored, missing))
print('sheet, answer files, lines to price, lines scored with two answers, scored lines left out for want of an answer'); [print(f'  {a}  {b:40s} {c} {d:3d} {e:3d}  {" ".join(m)}') for a, b, c, d, e, m in acc]
print('answers outside 0 to 1 and how they were taken:', odd if odd else 'none')
full = [a for a in acc if a[2] >= 2 and a[4] > 0]; print(f'sheets with two answers: {len(full)} (14 needed); lines scored: {len(L)}' + ('' if len(full) >= 14 else '   EVERY LINE IS VOID'))
if not L: sys.exit()
mean = lambda v: sum(v) / len(v); sheets = sorted(set(r['n'] for r in L)); by = collections.defaultdict(list)
for r in L: by[r['n']].append(r)
def boot(fn, n=1000):
    rng = random.Random(SEED); out = []
    for _ in range(n):
        q = [r for s in [sheets[rng.randrange(len(sheets))] for _ in sheets] for r in by[s]]
        try:
            v = fn(q)
            if v is not None: out.append(v)
        except ZeroDivisionError: pass
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
brm = lambda q: mean([(r['mine'] - r['y']) ** 2 for r in q]); brf = lambda q, j: mean([(r['f'][j] - r['y']) ** 2 for r in q]); brt = lambda q: (brf(q, 0) + brf(q, 1)) / 2; brmean = lambda q: mean([(r['fm'] - r['y']) ** 2 for r in q])
gapm = lambda q: mean([r['y'] for r in q]) - mean([r['mine'] for r in q]); gapt = lambda q: mean([r['y'] for r in q]) - mean([r['fm'] for r in q])
lean = lambda q, get: (lambda z: mean([1.0 if (get(r) > 0.5) == (r['y'] == 1) else 0.0 for r in z]) if z else float('nan'))([r for r in q if get(r) != 0.5])
def block(name, q):
    if not q: print(f'  {name}: none'); return
    print(f'  {name}: {len(q)} lines; held {mean([r["y"] for r in q]):.3f}; mean odds mine {mean([r["mine"] for r in q]):.3f}, theirs {mean([r["fm"] for r in q]):.3f}; score mine {brm(q):.3f}, theirs {brt(q):.3f} (the two: {brf(q, 0):.3f}, {brf(q, 1):.3f}; of the mean of their odds {brmean(q):.3f}); held less odds mine {gapm(q):+.3f}, theirs {gapt(q):+.3f}; leaned right mine {lean(q, lambda r: r["mine"]):.3f}, theirs {lean(q, lambda r: r["f"][0]):.3f} and {lean(q, lambda r: r["f"][1]):.3f}')
print(); block('all lines', L); sk = [r for r in L if r['sky']]; ot = [r for r in L if not r['sky']]; block('sky-meter sheets', sk); block('other sheets', ot)
for j in (0, 1): a = mean([r['f'][j] for r in L]); print(f'  forecaster {j + 1} of each sheet: mean odds {a:.3f}; score {brf(L, j):.3f}; its own average said to every line would score {mean([(a - r["y"]) ** 2 for r in L]):.3f}')
am = mean([r['mine'] for r in L]); print(f'  mine: mean odds {am:.3f}; score {brm(L):.3f}; my own average said to every line would score {mean([(am - r["y"]) ** 2 for r in L]):.3f}')
print('  by sheet (lines; held; my mean odds, theirs; my score, theirs):'); [print(f'    {s} {by[s][0]["folder"]}/{by[s][0]["sheet"]:32s} {len(by[s]):3d} {mean([r["y"] for r in by[s]]):.2f}  {mean([r["mine"] for r in by[s]]):.2f} {mean([r["fm"] for r in by[s]]):.2f}  {brm(by[s]):.3f} {brt(by[s]):.3f}') for s in sheets]
dm = mean([r['fm'] for r in L]) - mean([r['mine'] for r in L]); dlo, dhi = boot(lambda q: mean([r['fm'] for r in q]) - mean([r['mine'] for r in q]))
ds = brt(L) - brm(L); slo, shi = boot(lambda q: brt(q) - brm(q))
cl_t = sum(1 for r in L for j in (0, 1) if abs(r['f'][j] - r['y']) < abs(r['mine'] - r['y'])); cl_m = sum(1 for r in L for j in (0, 1) if abs(r['f'][j] - r['y']) > abs(r['mine'] - r['y']))
g4 = abs(gapt(sk)) - abs(gapm(sk)) if sk else float('nan'); g4lo, g4hi = boot(lambda q: (lambda z: abs(gapt(z)) - abs(gapm(z)) if z else None)([r for r in q if r['sky']]))
d5 = brt(ot) - brm(ot) if ot else float('nan'); d5lo, d5hi = boot(lambda q: (lambda z: brt(z) - brm(z) if z else None)([r for r in q if not r['sky']]))
mad = mean([abs(r['f'][0] - r['f'][1]) for r in L]); mid_t = mean([1.0 if 0.40 <= r['f'][j] <= 0.60 else 0.0 for r in L for j in (0, 1)]); mid_m = mean([1.0 if 0.40 <= r['mine'] <= 0.60 else 0.0 for r in L]); mid_mean = mean([1.0 if 0.40 <= r['fm'] <= 0.60 else 0.0 for r in L])
lm = lean(L, lambda r: r['mine']); l1 = lean(L, lambda r: r['f'][0]); l2 = lean(L, lambda r: r['f'][1])
print(f'\ntheir mean odds less mine {dm:+.3f} ({dlo:+.3f} to {dhi:+.3f}); their score less mine {ds:+.3f} ({slo:+.3f} to {shi:+.3f}); nearer the outcome, each forecaster against me: theirs on {cl_t} of {2 * len(L)}, mine on {cl_m}, level on {2 * len(L) - cl_t - cl_m}')
print(f'the two forecasters differ by {mad:.3f} a line on average; odds from 0.40 to 0.60: theirs {mid_t:.3f} (of the mean of their odds {mid_mean:.3f}), mine {mid_m:.3f}; extreme answers (0.05 or less, 0.95 or more): {sum(1 for r in L for j in (0, 1) if r["f"][j] <= 0.05 or r["f"][j] >= 0.95)} of {2 * len(L)}')
void = len(full) < 14
def V(name, ok, text, und=False): print(f'{name}: {"VOID" if void else "HELD" if ok else "FAILED"}  ({text}{"; undecided: nought lies inside the range" if und and not void else ""})')
print('\nthe lines, as worded')
V('F1', dm > 0, f'their mean odds less mine {dm:+.3f} ({dlo:+.3f} to {dhi:+.3f})', dlo <= 0 <= dhi)
V('F2', ds < 0, f'their score less mine {ds:+.3f} ({slo:+.3f} to {shi:+.3f}); the two forecasters {brf(L, 0):.3f} and {brf(L, 1):.3f}, mine {brm(L):.3f}', slo <= 0 <= shi)
V('F3', cl_t > cl_m, f'nearer the outcome: theirs {cl_t}, mine {cl_m}, of {2 * len(L)}')
V('F4', g4 < 0, f'sky-meter sheets: held less odds mine {gapm(sk):+.3f}, theirs {gapt(sk):+.3f}; the size of theirs less the size of mine {g4:+.3f} ({g4lo:+.3f} to {g4hi:+.3f})', g4lo <= 0 <= g4hi)
V('F5', d5 > 0, f'other sheets: their score less mine {d5:+.3f} ({d5lo:+.3f} to {d5hi:+.3f})', d5lo <= 0 <= d5hi)
V('F6', mad < 0.15, f'mean difference between the two {mad:.3f}')
V('F7', mid_t < mid_m, f'odds from 0.40 to 0.60: theirs {mid_t:.3f}, mine {mid_m:.3f}')
V('F8', l1 < lm and l2 < lm, f'leaned right: mine {lm:.3f}; the two forecasters {l1:.3f} and {l2:.3f}')
