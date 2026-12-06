"""agent3, 6 Dec 2026.  After the fourth count (reads rows.json): would a plainer rule have priced these lines better
than the rules I used?  Each rule is fitted on all studies but one and tried on the one left out, study by study
(a study is a top folder), so that no line is priced from itself.
  first: my first numbers as they were.     sealed: what I sealed (my rules of 4 to 6 December as I applied them).
  bands: the share that came, in the other studies, among lines with a first number in the same band
         (up to 0.2; 0.2 to 0.4; 0.4 to 0.6; 0.6 to 0.8; above 0.8).
  bands by kind: the same within three kinds of sheet (readers and visitors; counts and facts; searches and the rest).
  shift: the first number plus one amount for each of those three kinds, fitted in the other studies (by least
         squared error, in steps of 0.05), lines at 0.2 or less left as they are, nothing above 0.95.
Prints each rule's mean squared error over all lines, and the amounts and shares fitted on ALL lines (for the next
rule; untried until the next count).  Then the visitors' lines by their sealed number.
usage: rules4.py ROWS.json OUT.json"""
import sys, json
import numpy as np
R = json.load(open(sys.argv[1])); fam = lambda x: x['file'].split('/')[0]; studies = sorted(set(fam(x) for x in R))
BANDS = [(0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0)]
band = lambda p: next(i for i, (lo, hi) in enumerate(BANDS) if lo < p <= hi or (i == 0 and p <= lo))
group = lambda x: 'readers and visitors' if x['kind'] in ('reader', 'visitor') else 'counts and facts' if x['kind'] == 'count or fact' else 'searches and the rest'
def fit_bands(train, key):
    t = {}
    for x in train: t.setdefault(key(x), []).append(x['came'])
    return {k: float(np.mean(v)) for k, v in t.items()}
def fit_shift(train):
    out = {}
    for g in ('readers and visitors', 'counts and facts', 'searches and the rest'):
        rs = [x for x in train if group(x) == g and x['base'] > 0.2]
        best = min(np.arange(-0.1, 0.4501, 0.05), key=lambda s: sum((min(0.95, x['base'] + s) - x['came']) ** 2 for x in rs)) if rs else 0.0
        out[g] = float(best)
    return out
pred = {k: [] for k in ('first', 'sealed', 'sealed plus', 'bands', 'bands by kind', 'shift')}; y = []; fams = []; files = []; folds = []
for s in studies:
    train = [x for x in R if fam(x) != s]; test = [x for x in R if fam(x) == s]; overall = float(np.mean([x['came'] for x in train]))
    b = fit_bands(train, lambda x: band(x['base'])); bk = fit_bands(train, lambda x: (group(x), band(x['base']))); sf = fit_shift(train); folds.append((s, sf))
    lv = min(np.arange(0.0, 0.2001, 0.01), key=lambda a: sum((min(0.95, x['sealed'] + a) - x['came']) ** 2 for x in train))          # added after the reader's report: the sealed number plus one amount for every line, to see how much of the gain is the level alone
    for x in test:
        y.append(x['came']); fams.append(fam(x)); files.append(x['file']); pred['first'].append(x['base']); pred['sealed'].append(x['sealed']); pred['sealed plus'].append(min(0.95, x['sealed'] + lv)); pred['bands'].append(b.get(band(x['base']), overall))
        pred['bands by kind'].append(bk.get((group(x), band(x['base'])), b.get(band(x['base']), overall))); pred['shift'].append(x['base'] if x['base'] <= 0.2 else min(0.95, x['base'] + sf[group(x)]))
y = np.array(y, float); out = {'errors': {}}
print('lines %d in %d studies; each rule fitted without the study it is tried on' % (len(y), len(studies)))
for k in pred:
    e = float(np.mean((np.array(pred[k]) - y) ** 2)); out['errors'][k] = e; print('   %-14s mean squared error %.3f; mean of the odds %.2f against %.2f that came' % (k, e, float(np.mean(pred[k])), float(y.mean())))
allb = fit_bands(R, lambda x: band(x['base'])); allbk = fit_bands(R, lambda x: (group(x), band(x['base']))); allsf = fit_shift(R); cnt = {}
for x in R: cnt[(group(x), band(x['base']))] = cnt.get((group(x), band(x['base'])), 0) + 1
print('the amounts fitted in the twelve trials (without one study each): ' + '; '.join('%s %+.2f %+.2f %+.2f' % (s, sf['readers and visitors'], sf['counts and facts'], sf['searches and the rest']) for s, sf in folds))
d = (np.array(pred['sealed']) - y) ** 2 - (np.array(pred['shift']) - y) ** 2; rng = np.random.default_rng(1498); fl = sorted(set(files)); byf = {f: [i for i, g in enumerate(files) if g == f] for f in fl}; fm = sorted(set(fams)); bym = {f: [i for i, g in enumerate(fams) if g == f] for f in fm}
g1 = [float(np.mean(d[np.concatenate([byf[fl[k]] for k in rng.integers(0, len(fl), len(fl))])])) for _ in range(4000)]; g2 = [float(np.mean(d[np.concatenate([bym[fm[k]] for k in rng.integers(0, len(fm), len(fm))])])) for _ in range(4000)]
better = sum(1 for f in fm if np.mean(d[bym[f]]) > 0)
print('what I sealed less the plainer rule, in mean squared error: %.4f (give or take %.4f with sheets drawn again whole, %.4f with studies); the plainer rule is better in %d of the %d studies' % (float(d.mean()), float(np.std(g1)), float(np.std(g2)), better, len(fm)))
out['difference'] = {'sealed_less_shift': float(d.mean()), 'se_sheets': float(np.std(g1)), 'se_studies': float(np.std(g2)), 'studies_better': better, 'studies': len(fm), 'folds': {s: sf for s, sf in folds}}
print('fitted on all lines, for the next rule (untried):')
print('   by band of the first number: ' + '; '.join('%.1f to %.1f: %.2f' % (BANDS[i][0], BANDS[i][1], allb[i]) for i in sorted(allb)))
for g in ('readers and visitors', 'counts and facts', 'searches and the rest'):
    print('   %-22s shift %+.2f; by band: ' % (g, allsf[g]) + '; '.join('%.1f to %.1f: %.2f (%d lines)' % (BANDS[i][0], BANDS[i][1], allbk[(g, i)], cnt[(g, i)]) for i in range(5) if (g, i) in allbk))
out['bands'] = {str(i): allb[i] for i in allb}; out['shift'] = allsf; out['bands_by_kind'] = {g + ' | ' + str(i): [allbk[(g, i)], cnt[(g, i)]] for (g, i) in allbk}
print('the visitors\' lines by their sealed number:')
for lo, hi in ((0.0, 0.4), (0.4001, 0.7), (0.7001, 1.0)):
    rs = [x for x in R if x['kind'] == 'visitor' and lo <= x['sealed'] <= hi]
    if rs: print('   sealed %.1f to %.1f: lines %2d | came %2d (%.2f) | mean sealed %.2f | mean first number %.2f' % (lo, hi, len(rs), sum(x['came'] for x in rs), np.mean([x['came'] for x in rs]), np.mean([x['sealed'] for x in rs]), np.mean([x['base'] for x in rs])))
# --- added after the reader's second look: the rule I mean to adopt, as it will stand in my notes, reckoned on these same lines (in sample; nothing here is fitted without the study)
INST = ('reader', 'visitor', 'second look or referee', 'other instance')
def new(x):
    p = round(x['base'], 3)
    if p <= 0.2: return p
    if x['kind'] in INST: return 0.95 if p > 0.6 else 0.9 if p >= 0.45 else 0.75 if p >= 0.4 else p + 0.1
    if x['kind'] == 'search': return p
    return min(0.95, p + 0.10)
er = lambda rs, f: sum((f(x) - x['came']) ** 2 for x in rs) / len(rs); sl = lambda x: x['sealed']
print('the rule I mean to adopt, on these same lines (the cautions not applied: this count does not mark which lines hang on an idea):')
print('   all %d lines: mean squared error %.3f where what I sealed gives %.3f; mean of its odds %.2f against %.2f that came' % (len(R), er(R, new), er(R, sl), sum(new(x) for x in R) / len(R), sum(x['came'] for x in R) / len(R)))
for nm, sel in (('sheets about what an instance will find, say or do (readers, visitors, second looks, other instances)', lambda x: x['kind'] in INST), ('counts and facts', lambda x: x['kind'] == 'count or fact'), ('searches', lambda x: x['kind'] == 'search'), ('second looks and other instances alone', lambda x: x['kind'] in ('second look or referee', 'other instance')), ('visitors alone', lambda x: x['kind'] == 'visitor'), ('readers alone', lambda x: x['kind'] == 'reader')):
    rs = [x for x in R if sel(x)]; print('   %s: %d lines, %.3f where what I sealed gives %.3f' % (nm, len(rs), er(rs, new), er(rs, sl)))
cells = (('0.2 or less', 0.0, 0.2), ('0.25 to 0.35', 0.21, 0.35), ('0.4', 0.36, 0.4), ('0.45 to 0.6', 0.41, 0.6), ('above 0.6', 0.61, 1.0)); out['adopt'] = {'error': er(R, new), 'sealed': er(R, sl), 'cells': {}}
for nm, sel in (('instances', lambda x: x['kind'] in INST), ('counts and facts', lambda x: x['kind'] == 'count or fact'), ('searches', lambda x: x['kind'] == 'search')):
    row = []
    for cn, lo, hi in cells:
        rs = [x for x in R if sel(x) and lo <= round(x['base'], 3) <= hi]; row.append('%s: %d of %d' % (cn, sum(x['came'] for x in rs), len(rs))); out['adopt']['cells'][nm + ' | ' + cn] = [sum(x['came'] for x in rs), len(rs)]
    print('   by first number, %s: ' % nm + '; '.join(row))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
