"""agent3, 9 Dec 2026.  THE SUCCESSOR of after5_b.py after the reader's second report (its finding 5: my pattern lost one of its eighteen lines, so after-b.out had 17 on 14 sheets; and its findings 2 and 4: nine more lines about readers that their sheets name counts).  The two lists now stand in readers-lines.json and are held against the rows.  after5_b.py's outputs as the reader read them are kept (after-b.as-second-read.out, .json).  After the hard reader's report: the further figures that its findings ask for, on the third run's
rows (rows.json of count5_c.py), each range as in after5.py (sheets drawn again whole, 2,000 draws, the 2.5th and 97.5th
of a hundred).  The lines "about what readers will do" on sheets about counts and facts are taken from the reader's
own list (report-reader.md, finding 3) and held against the rows.  usage: after5_c.py ROWS.json COUNT.json OUT.json"""
import sys, json, random, re, io, os
HOME = '/home/agent3/'; R = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2])); rep = io.open(HOME + 'odds5/report-reader.md', encoding='utf-8').read()
sh = lambda rs: sum(x['came'] for x in rs) / len(rs); mean = lambda rs, k: sum(x[k] for x in rs) / len(rs); br = lambda rs, k: sum((x[k] - x['came']) ** 2 for x in rs) / len(rs)
def draws(rows, f, B=2000, seed=5):
    rnd = random.Random(seed); by = {}
    for x in rows: by.setdefault(x['sheet'], []).append(x)
    S = sorted(by); out = []
    for _ in range(B): out.append(f([x for s in (rnd.choice(S) for _ in S) for x in by[s]]))
    out.sort(); return [out[int(0.025 * B)], out[int(0.975 * B)]]
gap = lambda r: sh(r) - mean(r, 'sealed'); gain = lambda r: br(r, 'first') - br(r, 'sealed')
def G(rs, extra=None):
    d = {'lines': len(rs), 'sheets': len(set(x['sheet'] for x in rs)), 'came': sum(x['came'] for x in rs), 'share': sh(rs), 'sealed': mean(rs, 'sealed'), 'first': mean(rs, 'first'), 'came less sealed': gap(rs), 'its range': draws(rs, gap), 'came less first': sh(rs) - mean(rs, 'first'), 'error sealed': br(rs, 'sealed'), 'error first': br(rs, 'first'), 'error first less error sealed': gain(rs), 'that range': draws(rs, gain)}
    if extra: d.update(extra)
    return d
# the sheets' own words for each line
text = {}
for s in C['sheets']:
    for line in io.open(HOME + s['the sheet'], encoding='utf-8'):
        m = re.match(r'\|\s*(\S+)\s*\|\s*(.*?)\s*\|', line)
        if m: text[(s['file'], m.group(1))] = m.group(2)
assert all((x['file'], x['item']) in text for x in R), [(x['file'], x['item']) for x in R if (x['file'], x['item']) not in text][:5]
ins = [x for x in R if x['group'] == 'instance']; cf = [x for x in R if x['group'] == 'count or fact']; two = [x for x in R if x['first'] != x['sealed']]
out = {}
out['lines whose two numbers differ'] = G(two); out['lines whose two numbers are the same'] = G([x for x in R if x['first'] == x['sealed']])
off = [x for x in two if not x['by the rule']]; out['two numbers differ, not sealed as the rule gives for the sheet\'s kind'] = G(off); out['two numbers differ, sealed as the rule gives'] = G([x for x in two if x['by the rule']])
ioff = [x for x in ins if x['first'] != x['sealed'] and not x['by the rule']]; out['instances: written otherwise than the rule gives'] = {'lines': len(ioff), 'came': sum(x['came'] for x in ioff), 'first numbers': sorted(set(x['first'] for x in ioff)), 'sealed': sorted(set(x['sealed'] for x in ioff)), 'files': sorted(set(x['file'] for x in ioff))}
top = [x for x in ins if x['sealed'] >= 0.9 and x['first'] != x['sealed']]; ONE = re.compile(r'at least one (finding marked )?REQUIRED|[Rr]equires at least one change|at least one change is required|at least one REQUIRED', re.I)
one = [x for x in top if ONE.search(text[(x['file'], x['item'])])]; rest = [x for x in top if x not in one]
out['the top step on instances\' sheets'] = G(top); out['of them the one line "at least one change required"'] = {'lines': len(one), 'sheets': len(set(x['sheet'] for x in one)), 'came': sum(x['came'] for x in one), 'its words, as the sheets have them': sorted(set(text[(x['file'], x['item'])] for x in one))[:12]}; out['the top step without that line'] = G(rest)
c2 = [x for x in cf if x['first'] != x['sealed']]; c10 = [x for x in c2 if abs(x['sealed'] - min(0.95, x['first'] + 0.10)) < 1e-9]; cother = [x for x in c2 if x not in c10]
out['counts and facts, two numbers differ'] = G(c2); out['counts and facts, raised by 0.10'] = G(c10); out['counts and facts, raised otherwise'] = {'lines': len(cother), 'came': sum(x['came'] for x in cother), 'pairs': sorted(set((x['first'], x['sealed']) for x in cother))}
out['counts and facts, first above 0.2, the two numbers the same'] = G([x for x in cf if x['first'] > 0.2 and x['first'] == x['sealed']]); out['counts and facts, the two numbers the same (all)'] = G([x for x in cf if x['first'] == x['sealed']])
low = [x for x in R if x['first'] <= 0.2]; out['first number 0.2 or less'] = {'lines': len(low), 'came': sum(x['came'] for x in low), 'mean odds': mean(low, 'sealed'), 'on instances\' sheets': [sum(x['came'] for x in low if x['group'] == 'instance'), len([x for x in low if x['group'] == 'instance'])], 'on counts and facts': [sum(x['came'] for x in low if x['group'] == 'count or fact'), len([x for x in low if x['group'] == 'count or fact'])], 'mean odds on counts and facts': mean([x for x in low if x['group'] == 'count or fact'], 'sealed')}
ref = [x for x in ins if 'reader-32/' in x['file']]; later = [x for x in ins if re.match(r'checking\d+/score-check-\d', x['file'])]; others = [x for x in ins if x not in ref and x not in later]
out['instances: one referee\'s looks'] = G(ref); out['instances: checkers\' second to fifth looks'] = G(later, {'files': sorted(set(x['file'] for x in later))}); out['instances: first looks and the page\'s readers'] = G(others, {'files': sorted(set(x['file'] for x in others))})
out['instances\' sheets'] = G(ins); out['counts and facts'] = G(cf); out['study regio-year'] = G([x for x in R if x['study'] == 'regio-year']); out['all lines'] = G(R)
# the reader's two lists of lines about readers on sheets about counts and facts (readers-lines.json: its first report, finding 3; its second, finding 2), held against the rows
RL = json.load(open(HOME + 'odds5/readers-lines.json')); K1, K2 = sorted(RL, key=lambda k: 'second report' in k)
def lines_of(key):
    hit = [[x for x in cf if x['file'] == 'regio-year/' + f and x['item'] == i] for f, i in RL[key]]; assert all(len(h) == 1 for h in hit), key; return [h[0] for h in hit]
r1 = lines_of(K1); r2 = lines_of(K2)
for key, rs in ((K1, r1), (K2, r2)): out['lines about readers on sheets about counts and facts, ' + key] = {'lines': len(rs), 'sheets': len(set(x['file'] for x in rs)), 'came': sum(x['came'] for x in rs), 'pairs': sorted(set((x['first'], x['sealed']) for x in rs)), 'their words, as the sheets have them': sorted(set(text[(x['file'], x['item'])][:110] for x in rs))}
both = r1 + r2; in10 = [x for x in c10 if x in both]; out['of the lines raised by 0.10: lines about readers (both lists)'] = {'lines': len(in10), 'came': sum(x['came'] for x in in10), 'named so by their sheets': len([x for x in in10 if x in r1]), 'named counts': len([x for x in in10 if x in r2]), 'written 0.95': len([x for x in in10 if abs(x['sealed'] - 0.95) < 1e-9])}
out['counts and facts, raised by 0.10, without the lines about readers'] = G([x for x in c10 if x not in both])
p = sh(R); out['other yardsticks on all lines'] = {'the share that came, said on every line': sum((p - x['came']) ** 2 for x in R) / len(R), 'the first number on sheets about counts and facts, the sealed elsewhere': br([dict(x, sealed=(x['first'] if x['group'] == 'count or fact' else x['sealed'])) for x in R], 'sealed')}
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for k, v in out.items():
    if 'share' in v: print('%-74s lines %3d sheets %3d came %3d (%.3f) sealed %.3f first %.3f | came less sealed %+.3f [%+.3f, %+.3f] | gain %+.3f [%+.3f, %+.3f]' % (k, v['lines'], v['sheets'], v['came'], v['share'], v['sealed'], v['first'], v['came less sealed'], v['its range'][0], v['its range'][1], v['error first less error sealed'], v['that range'][0], v['that range'][1]))
    else: print('%-74s %s' % (k, json.dumps(v)[:420]))
