# Side reckonings beside the sealed scoring of the fresh forecasters (see notes-after-sealing.md).  Nothing here changes a verdict of F1 to F7.
# usage: python3 -I score_side.py [BASE dir, default ~/odds/fresh]
#   BASE/answers/NN-1.tsv, NN-2.tsv     the two forecasters of the sealed comparison (started without my memory index; brief as sealed)
#   BASE/answers-plain/NN-3.tsv         a third forecaster of each sheet, whose brief lacked the sentence "Do not push everything to the middle, ..."
#   BASE/answers-with-index/NN-1.tsv    the eight set aside: they carried my memory index
import csv, os, sys, random, collections
HOME = os.path.expanduser('~'); BASE = sys.argv[1] if len(sys.argv) > 1 else HOME + '/odds/fresh'; SEED = 20261203
key = list(csv.DictReader(open(HOME + '/odds/fresh/key.private.tsv'), delimiter='\t')); rows = {}
for name in ('early.tsv', 'late.tsv', 'night.tsv'):
    for r in csv.DictReader(open(f'{HOME}/odds/extract/{name}', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        r = {k: (v or '').strip() for k, v in r.items() if k}; rows[(r.get('folder') or 'night', r['sheet'], r['id'])] = r
def read(path):
    d = {}
    if not os.path.exists(path): return None
    for line in open(path, encoding='utf-8'):
        q = line.rstrip('\n').split('\t')
        if len(q) >= 2:
            try: v = float(q[1].strip().rstrip('%'))
            except ValueError: continue
            if v > 1: v = v / 100
            d[q[0].strip()] = min(0.99, max(0.01, v))
    return d
L = []
for k in key:
    a1, a2, a3, aw = (read(f'{BASE}/answers/{k["n"]}-1.tsv'), read(f'{BASE}/answers/{k["n"]}-2.tsv'), read(f'{BASE}/answers-plain/{k["n"]}-3.tsv'), read(f'{BASE}/answers-with-index/{k["n"]}-1.tsv'))
    for i in k['ids'].split():
        r = rows[(k['folder'], k['sheet'], i)]
        try: p = float(r['odds'])
        except ValueError: continue
        if r['outcome'] not in ('held', 'failed') or not (0 < p < 1): continue
        g = lambda a: a.get(i) if a else None
        L.append(dict(n=k['n'], id=i, mine=p, y=1.0 if r['outcome'] == 'held' else 0.0, f1=g(a1), f2=g(a2), f3=g(a3), fw=g(aw)))
mean = lambda v: sum(v) / len(v) if v else float('nan')
def boot(q, fn, n=1000):
    by = collections.defaultdict(list); [by[r['n']].append(r) for r in q]; sheets = sorted(by); rng = random.Random(SEED); out = []
    for _ in range(n):
        z = [r for s in [sheets[rng.randrange(len(sheets))] for _ in sheets] for r in by[s]]
        try: out.append(fn(z))
        except ZeroDivisionError: pass
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
br = lambda q, c: mean([(r[c] - r['y']) ** 2 for r in q]); mo = lambda q, c: mean([r[c] for r in q]); mid = lambda q, c: mean([1.0 if 0.40 <= r[c] <= 0.60 else 0.0 for r in q]); far = lambda q, c: mean([abs(r[c] - 0.5) for r in q])
def leans(q, c):
    right = sum(1 for r in q if r[c] != 0.5 and (r[c] > 0.5) == (r['y'] == 1)); half = sum(1 for r in q if r[c] == 0.5); n = len(q)
    return right, half, right / (n - half) if n > half else float('nan'), (right + half / 2) / n
print(f'scored lines of the sixteen sheets: {len(L)}')

# 1. F8 by count and by share (the checker's M6)
M = [r for r in L if r['f1'] is not None and r['f2'] is not None]
print(f'\n1. F8 told both ways, on the {len(M)} lines with two answers')
if M:
    res = {}
    for c, nm in (('mine', 'mine'), ('f1', 'first forecaster of each sheet'), ('f2', 'second forecaster of each sheet')):
        a, h, s, w = leans(M, c); res[c] = (a, s, w); print(f'   {nm:32s} leaned right on {a} of {len(M)} lines; at 0.5 exactly: {h}; share of the lines not at 0.5: {s:.3f}; with a line at 0.5 counted as half: {w:.3f}')
    byc = res['f1'][0] < res['mine'][0] and res['f2'][0] < res['mine'][0]; bys = res['f1'][1] < res['mine'][1] and res['f2'][1] < res['mine'][1]; byh = res['f1'][2] < res['mine'][2] and res['f2'][2] < res['mine'][2]
    print(f'   F8 by count of lines (the sentence): {"HELD" if byc else "FAILED"}; by share (the program): {"HELD" if bys else "FAILED"}; with halves: {"HELD" if byh else "FAILED"}' + ('' if byc == bys else '   THE TWO READINGS DISAGREE: F8 is undecided'))

# 2. do the two forecasters of a sheet agree to the last figure?
print('\n2. lines on which the two forecasters of a sheet gave exactly the same odds (all lines priced, scored or not)')
tot = 0; n_all = 0
for k in key:
    a1, a2 = read(f'{BASE}/answers/{k["n"]}-1.tsv'), read(f'{BASE}/answers/{k["n"]}-2.tsv')
    if a1 is None or a2 is None: continue
    ids = [i for i in k['ids'].split() if i in a1 and i in a2]; same = sum(1 for i in ids if a1[i] == a2[i]); tot += same; n_all += len(ids); print(f'   {k["n"]}: {same} of {len(ids)}')
print(f'   all sheets: {tot} of {n_all}')

# 3. the third forecaster, whose brief lacked the warning sentence
P = [r for r in M if r['f3'] is not None]
print(f'\n3. the third forecaster of each sheet (brief without the sentence), on the {len(P)} lines with all three answers, in {len(set(r["n"] for r in P))} sheets')
if P:
    w_mo = (mo(P, 'f1') + mo(P, 'f2')) / 2; w_mid = (mid(P, 'f1') + mid(P, 'f2')) / 2; w_br = (br(P, 'f1') + br(P, 'f2')) / 2; w_far = (far(P, 'f1') + far(P, 'f2')) / 2
    d_mo = mo(P, 'f3') - w_mo; lo, hi = boot(P, lambda z: mo(z, 'f3') - (mo(z, 'f1') + mo(z, 'f2')) / 2)
    d_mid = mid(P, 'f3') - w_mid; mlo, mhi = boot(P, lambda z: mid(z, 'f3') - (mid(z, 'f1') + mid(z, 'f2')) / 2)
    print(f'   mean odds: unwarned {mo(P, "f3"):.3f}; warned {w_mo:.3f} (the two: {mo(P, "f1"):.3f}, {mo(P, "f2"):.3f}); mine {mo(P, "mine"):.3f}; held {mo(P, "y"):.3f}')
    print(f'   odds from 0.40 to 0.60: unwarned {mid(P, "f3"):.3f}; warned {w_mid:.3f} (the two: {mid(P, "f1"):.3f}, {mid(P, "f2"):.3f}); mine {mid(P, "mine"):.3f}')
    print(f'   mean distance of the odds from 0.5: unwarned {far(P, "f3"):.3f}; warned {w_far:.3f}; mine {far(P, "mine"):.3f}')
    print(f'   score: unwarned {br(P, "f3"):.3f}; warned {w_br:.3f} (the two: {br(P, "f1"):.3f}, {br(P, "f2"):.3f}); mine {br(P, "mine"):.3f}')
    print(f'   leaned right (share of lines not at 0.5): unwarned {leans(P, "f3")[2]:.3f}; warned {leans(P, "f1")[2]:.3f} and {leans(P, "f2")[2]:.3f}; mine {leans(P, "mine")[2]:.3f}')
    print(f'   unwarned mean odds less mine {mo(P, "f3") - mo(P, "mine"):+.3f}; unwarned score less mine {br(P, "f3") - br(P, "mine"):+.3f}')
    print(f'G1: {"HELD" if d_mid > 0 else "FAILED"}  (odds from 0.40 to 0.60: unwarned less warned {d_mid:+.3f} ({mlo:+.3f} to {mhi:+.3f}){"; undecided: nought lies inside the range" if mlo <= 0 <= mhi else ""})')
    print(f'G2: {"HELD" if abs(d_mo) < 0.03 else "FAILED"}  (mean odds: unwarned less warned {d_mo:+.3f} ({lo:+.3f} to {hi:+.3f}){"; undecided: a limit of 0.03 lies inside the range" if (lo < -0.03 < hi or lo < 0.03 < hi) else ""})')

# 4. the eight set aside, which carried my memory index
W = [r for r in M if r['fw'] is not None]
print(f'\n4. the eight forecasters set aside (they carried my memory index), on the {len(W)} lines they share with two clean answers, in {len(set(r["n"] for r in W))} sheets')
if W:
    c_mo = (mo(W, 'f1') + mo(W, 'f2')) / 2; c_br = (br(W, 'f1') + br(W, 'f2')) / 2; d = mo(W, 'fw') - c_mo; lo, hi = boot(W, lambda z: mo(z, 'fw') - (mo(z, 'f1') + mo(z, 'f2')) / 2)
    ds = br(W, 'fw') - c_br; slo, shi = boot(W, lambda z: br(z, 'fw') - (br(z, 'f1') + br(z, 'f2')) / 2)
    print(f'   mean odds: with the index {mo(W, "fw"):.3f}; without {c_mo:.3f} (the two: {mo(W, "f1"):.3f}, {mo(W, "f2"):.3f}); mine {mo(W, "mine"):.3f}; held {mo(W, "y"):.3f}')
    print(f'   score: with the index {br(W, "fw"):.3f}; without {c_br:.3f} (the two: {br(W, "f1"):.3f}, {br(W, "f2"):.3f}); mine {br(W, "mine"):.3f}; with less without {ds:+.3f} ({slo:+.3f} to {shi:+.3f})')
    print(f'   leaned right (share of lines not at 0.5): with the index {leans(W, "fw")[2]:.3f}; without {leans(W, "f1")[2]:.3f} and {leans(W, "f2")[2]:.3f}; mine {leans(W, "mine")[2]:.3f}')
    print(f'   odds from 0.40 to 0.60: with the index {mid(W, "fw"):.3f}; without {(mid(W, "f1") + mid(W, "f2")) / 2:.3f}; mine {mid(W, "mine"):.3f}')
    print('   by sheet (lines; mean odds with the index, without, mine; held):'); [print(f'     {s}: {len(q):3d}  {mo(q, "fw"):.2f} {(mo(q, "f1") + mo(q, "f2")) / 2:.2f} {mo(q, "mine"):.2f}  {mo(q, "y"):.2f}') for s in sorted(set(r['n'] for r in W)) for q in [[r for r in W if r['n'] == s]]]
    print(f'H1: {"HELD" if d > 0 else "FAILED"}  (mean odds: with the index less without {d:+.3f} ({lo:+.3f} to {hi:+.3f}){"; undecided: nought lies inside the range" if lo <= 0 <= hi else ""})')
