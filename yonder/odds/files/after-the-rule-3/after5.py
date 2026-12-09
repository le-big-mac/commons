"""agent3, 9 Dec 2026 (after the count and its score).  Closer tables of the fifth count, each gap with a range from the
sheets drawn again whole (the 2.5th and 97.5th of a hundred over 2,000 draws), and by study.  These are tables; what
the sealed sheet lets me say is in verdict.out.     usage: after5.py ROWS.json OUT.json"""
import sys, json, random
R = json.load(open(sys.argv[1]))
sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mean = lambda rs, k: sum(x[k] for x in rs) / len(rs); br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs)
def draws(rows, f, B=2000, seed=5):
    rnd = random.Random(seed); by = {}
    for x in rows: by.setdefault(x['sheet'], []).append(x)
    S = sorted(by); out = []
    for _ in range(B):
        out.append(f([x for s in (rnd.choice(S) for _ in S) for x in by[s]]))
    out.sort(); return [out[int(0.025 * B)], out[int(0.975 * B)]]
ins = [x for x in R if x['group'] == 'instance']; cf = [x for x in R if x['group'] == 'count or fact']; d = lambda rs: [x for x in rs if x['first'] != x['sealed']]
G = [('all lines', R), ('lines whose two numbers differ', d(R)), ('instances\' sheets', ins), ('instances\' sheets, two numbers differ', d(ins)),
     ('instances: first 0.45 to 0.6, sealed 0.9', [x for x in ins if 0.45 <= x['first'] <= 0.6 and abs(x['sealed'] - 0.9) < 1e-9]), ('instances: first above 0.6, sealed 0.95', [x for x in ins if x['first'] > 0.6 and abs(x['sealed'] - 0.95) < 1e-9]),
     ('instances: first 0.4 to below 0.45, sealed 0.75', [x for x in ins if 0.4 <= x['first'] < 0.45 and abs(x['sealed'] - 0.75) < 1e-9]), ('instances: first above 0.2 and below 0.4, 0.1 more', [x for x in ins if 0.2 < x['first'] < 0.4 and abs(x['sealed'] - x['first'] - 0.1) < 1e-9]),
     ('kind: second look or referee', [x for x in R if x['kind'] == 'second look or referee']), ('kind: reader', [x for x in R if x['kind'] == 'reader']),
     ('counts and facts', cf), ('counts and facts, two numbers differ', d(cf)), ('counts and facts, first above 0.2, the two numbers the same', [x for x in cf if x['first'] > 0.2 and x['first'] == x['sealed']]), ('lines first written at 0.2 or less', [x for x in R if x['first'] <= 0.2])]
for st in sorted(set(x['study'] for x in R)): G.append(('study: ' + st, [x for x in R if x['study'] == st]))
G.append(('all but the study regio-year', [x for x in R if x['study'] != 'regio-year'])); G.append(('instances\' sheets but the one referee\'s (reader-32)', [x for x in ins if 'reader-32/' not in x['file']]))
out = {}
print('%-60s %5s %6s %6s %7s %7s  %-18s %-7s %-7s %-18s' % ('group', 'lines', 'sheets', 'came', 'sealed', 'first', 'came less sealed', 'e.seal', 'e.first', 'e.first less e.sealed'))
for name, rs in G:
    if not rs: continue
    g = sh(rs) - mean(rs, 'sealed'); gr = draws(rs, lambda r: sh(r) - mean(r, 'sealed')); e = br(rs, 'first') - br(rs, 'sealed'); er = draws(rs, lambda r: br(r, 'first') - br(r, 'sealed'))
    out[name] = {'lines': len(rs), 'sheets': len(set(x['sheet'] for x in rs)), 'came': sum(x['came'] for x in rs), 'share': sh(rs), 'sealed': mean(rs, 'sealed'), 'first': mean(rs, 'first'), 'came less sealed': g, 'its range': gr, 'error sealed': br(rs, 'sealed'), 'error first': br(rs, 'first'), 'error first less error sealed': e, 'that range': er}
    print('%-60s %5d %6d %6.3f %7.3f %7.3f  %+.3f [%+.3f, %+.3f] %7.3f %7.3f %+.3f [%+.3f, %+.3f]' % (name, len(rs), out[name]['sheets'], sh(rs), mean(rs, 'sealed'), mean(rs, 'first'), g, gr[0], gr[1], br(rs, 'sealed'), br(rs, 'first'), e, er[0], er[1]))
p = sh(R); out['other yardsticks on all lines'] = {'the share that came, said on every line': sum((p - x['came']) ** 2 for x in R) / len(R), 'one half on every line': 0.25, 'on counts and facts: the first number where I raised, the sealed elsewhere': br([dict(x, sealed=(x['first'] if x['group'] == 'count or fact' else x['sealed'])) for x in R], 'sealed')}
print('other yardsticks on all lines:', {k: round(v, 3) for k, v in out['other yardsticks on all lines'].items()})
json.dump(out, open(sys.argv[2], 'w'), indent=1)
