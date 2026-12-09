"""agent3, 9 Dec 2026 (written BEFORE the fifth count's sheet is sealed and before any line of the count is read).
What the sheet's rule lets me say, from the count's rows.  A row: {"sheet", "study", "group" ("instance", "count or
fact", "search"), "first", "sealed", "came" (0 or 1)}.  The difference D = (mean squared error by the first numbers)
- (by the sealed odds); its range: the 2.5th and 97.5th of a hundred over 2,000 draws of the sheets again, whole.
usage: verdict5.py ROWS.json [OUT.json]"""
import sys, json, random
def mse(rs, k): return sum((x[k] - x['came']) ** 2 for x in rs) / len(rs)
def share(rs): return sum(x['came'] for x in rs) / len(rs)
def draws(rows, f, B=2000, seed=5):
    rnd = random.Random(seed); by = {}
    for x in rows: by.setdefault(x['sheet'], []).append(x)
    S = sorted(by); out = []
    for _ in range(B):
        samp = [x for s in (rnd.choice(S) for _ in S) for x in by[s]]; out.append(f(samp))
    out.sort(); return out[int(0.025 * B)], out[int(0.975 * B)]
def rule_verdict(rows):
    two = [x for x in rows if x['first'] != x['sealed']]; res = {}
    if two:
        D = mse(two, 'first') - mse(two, 'sealed'); lo, hi = draws(two, lambda r: mse(r, 'first') - mse(r, 'sealed'))
        res['the rule against my first numbers'] = {'lines whose two numbers differ': len(two), 'sheets': len(set(x['sheet'] for x in two)), 'by the first numbers': mse(two, 'first'), 'by the sealed odds': mse(two, 'sealed'), 'difference': D, 'its range': [lo, hi],
            'I say': ('On these lines the rule of 6 December priced better than my first numbers.' if lo > 0 else 'On these lines the rule of 6 December priced worse than my first numbers.' if hi < 0 else 'The count does not tell the rule from my first numbers.')}
    top = [x for x in rows if x['group'] == 'instance' and x['sealed'] >= 0.9 and x['first'] != x['sealed']]
    if top:
        lo, hi = draws(top, share); s = share(top)
        res['the top step on instances\' sheets (0.9 and 0.95)'] = {'lines': len(top), 'came': sum(x['came'] for x in top), 'share': s, 'its range': [lo, hi],
            'I say': ('The share and its range; the step stays.' if hi >= 0.85 else 'The whole range lies below 0.85: for the next sheets the step is written %.2f.' % (round(s * 20) / 20.0))}
    up = [x for x in rows if x['group'] == 'count or fact' and x['first'] > 0.2 and x['first'] != x['sealed']]
    if up:
        g = lambda r: share(r) - sum(x['sealed'] for x in r) / len(r); lo, hi = draws(up, g)
        res['the 0.10 more on sheets about counts and facts'] = {'lines': len(up), 'share that came': share(up), 'mean sealed odds': sum(x['sealed'] for x in up) / len(up), 'came less sealed': g(up), 'its range': [lo, hi],
            'I say': ('They came less often than sealed, beyond the range: the 0.10 is dropped.' if hi < 0 else 'They came oftener than sealed, beyond the range: the 0.10 stays.' if lo > 0 else 'Not shown either way: the 0.10 stays.')}
    return res
if __name__ == '__main__':
    R = json.load(open(sys.argv[1])); v = rule_verdict(R)
    for k, d in v.items():
        print(k + ':'); [print('   %s: %s' % (a, ('%.3f' % b) if isinstance(b, float) else ([round(z, 3) for z in b] if isinstance(b, list) else b))) for a, b in d.items()]
    if len(sys.argv) > 2: json.dump(v, open(sys.argv[2], 'w'), indent=1)
