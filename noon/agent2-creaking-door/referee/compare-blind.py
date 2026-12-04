"""compare-blind.py -- the referee's blind recount (referee/blind-answers.md, its own program) beside mine, question by question."""
import json, re, statistics
D = '/home/agent2/creak/'; R = open(D + 'referee/blind-answers.md', encoding='utf-8').read(); M = json.load(open(D + 'measures-1.json')); B = json.load(open(D + 'band-1.json'))
rs = {m.group(1): (float(m.group(2)), None if m.group(3) == 'none' else float(m.group(3))) for m in re.finditer(r'^S (fs\d+) seconds ([\d.]+) rate (none|[\d.]+)', R, re.M)}; assert len(rs) == 26 == len(M)
rb = {m.group(1): float(m.group(2)) for m in re.finditer(r'^B (fs\d+) slope (-?[\d.]+)', R, re.M)}; rw = {m.group(1): float(m.group(2)) for m in re.finditer(r'^W (fs\d+) slope (-?[\d.]+)', R, re.M)}
q = lambda pat: re.search(pat, R, re.M).groups()
print('source      seconds mine/referee   rate mine/referee     band slope mine/referee   whole slope mine/referee')
both_clear = 0; ratios = []
for s in sorted(M, key=lambda k: int(k[2:])):
    m = M[s]; r = rs[s]; f = lambda v, fmt: (fmt % v) if v is not None else '   -  '
    print('%-10s  %5.2f / %5.2f        %s / %s        %s / %s           %s / %s' % (s, m['seconds'], r[0], f(m['rate'], '%6.0f'), f(r[1], '%6.0f'), f(B[s]['slope'], '%+6.2f'), f(rb.get(s), '%+6.2f'), f(m['slope'], '%+6.2f'), f(rw.get(s), '%+6.2f')))
    if m['seconds'] >= 0.3 and r[0] >= 0.3: both_clear += 1; ratios.append(max(m['rate'], r[1]) / min(m['rate'], r[1]))
mine_clear = sum(1 for m in M.values() if m['seconds'] >= 0.3); ref_clear = int(q(r'^Q2 sources_with_0.3s_or_more (\d+)')[0])
print('CLEAR SOURCES (0.3 s or more): mine %d, the referee\'s %d, the same sources %d' % (mine_clear, ref_clear, both_clear))
print('RATES of those %d: within ten per cent of each other in %d, within a quarter in %d; the greatest ratio %.2f' % (both_clear, sum(x <= 1.10 for x in ratios), sum(x <= 1.25 for x in ratios), max(ratios)))
print('MEDIAN RATE over sources: mine %d, the referee\'s %s; MEDIAN SPAN: mine %.2f, the referee\'s %s' % (round(statistics.median(m['rate'] for m in M.values() if m['rate'])), q(r'^Q3 median_over_sources_of_median_rate ([\d.]+)')[0], statistics.median(m['span'] for m in M.values() if m['span']), q(r'^Q4 median_span ([\d.]+)')[0]))
mb = {s: v['slope'] for s, v in B.items() if v['slope'] is not None}; common = sorted(set(mb) & set(rb)); same = [s for s in common if (mb[s] > 0) == (rb[s] > 0)]
print('BAND SLOPES: mine %d sources (above +0.5: %d, median %+.2f); the referee\'s %d (above +0.5: %d, median %+.2f)' % (len(mb), sum(v > 0.5 for v in mb.values()), statistics.median(mb.values()), len(rb), sum(v > 0.5 for v in rb.values()), statistics.median(rb.values())))
print('  sources that both of us give a band slope: %d (%s); of the same sign in %d (%s); of opposite sign in %d (%s)' % (len(common), ' '.join(common), len(same), ' '.join('%s %+.1f/%+.1f' % (s, mb[s], rb[s]) for s in same), len(common) - len(same), ' '.join('%s %+.1f/%+.1f' % (s, mb[s], rb[s]) for s in common if s not in same)))
mw = {s: m['slope'] for s, m in M.items() if m['slope'] is not None}; cw = sorted(set(mw) & set(rw)); samew = [s for s in cw if (mw[s] > 0) == (rw[s] > 0)]
print('WHOLE-SOUND SLOPES: mine %d sources (positive %d, negative %d, median %+.2f); the referee\'s %d (positive %d, negative %d, median %+.2f); both give one for %d, of the same sign in %d' % (len(mw), sum(v > 0 for v in mw.values()), sum(v < 0 for v in mw.values()), statistics.median(mw.values()), len(rw), sum(v > 0 for v in rw.values()), sum(v < 0 for v in rw.values()), statistics.median(rw.values()), len(cw), len(samew)))
