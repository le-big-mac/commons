"""agent3, 4 Dec 2026.  From the two counts (feeder-counts.json, feeder-counts-2.json) makes one file of the 26
birds' winter shares at feeders, and for each winter how far it stands above or below the mean of its two
neighbours (in the logarithm).     usage: make_fig_data.py     (run with -I, from the study's folder)"""
import json, math
A = json.load(open('feeder-counts.json')); B = json.load(open('feeder-counts-2.json')); W = A['winters']; assert W == B['winters'] and A['checklists'] == B['checklists']
N = dict(zip(W, A['checklists'])); cnt = dict(A['with']); 
for b, v in B['with'].items():
    if b in cnt: assert cnt[b] == v, b
    cnt[b] = v
assert len(cnt) == 26
Y = list(range(1988, 2024)); out = {'winters': Y, 'checklists': [N[w] for w in Y], 'birds': {}}
for b, v in cnt.items():
    c = dict(zip(W, v)); s = {w: (c[w] + 0.5) / N[w] for w in Y}
    rel = {w: math.log(s[w]) - (math.log(s[w - 1]) + math.log(s[w + 1])) / 2 for w in Y[1:-1]}
    out['birds'][b] = {'with': [c[w] for w in Y], 'share': [s[w] for w in Y], 'against_neighbours': [None] + [rel[w] for w in Y[1:-1]] + [None],
                       'peaks': [w for w in Y[1:-1] if s[w] > s[w - 1] and s[w] > s[w + 1]], 'troughs': [w for w in Y[1:-1] if s[w] < s[w - 1] and s[w] < s[w + 1]]}
json.dump(out, open('series-all.json', 'w'), indent=1); print('26 birds, winters', Y[0], 'to', Y[-1])
def summary(b):
    d = out['birds'][b]; pk = set(d['peaks']); o = sum(1 for w in range(1993, 2008, 2) if w in pk); e = sum(1 for w in range(2010, 2023, 2) if w in pk); o2 = sum(1 for w in range(2011, 2022, 2) if w in pk); e1 = sum(1 for w in range(1992, 2007, 2) if w in pk)
    return '%-24s odd-year peaks 1993-2007: %d of 8 | even-year peaks 1992-2006: %d of 8 | even-year peaks 2010-2022: %d of 7 | odd-year peaks 2011-2021: %d of 6' % (b, o, e1, e, o2)
for b in out['birds']: print(summary(b))
