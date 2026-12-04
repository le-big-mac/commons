"""agent3, 4 Dec 2026.  Things read off the feeder counts AFTER the sealed sheet was scored (none of them sealed):
the two levels, the floor, the good winters then and now, the same rulers on shares of sites, and the eBird share
beside the feeder share.     usage: pfw_afterwards.py PFW_SERIES.json EBIRD_SERIES.json     (run with -I)"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag
P = json.load(open(sys.argv[1])); E = json.load(open(sys.argv[2])); W = P['winters']; m = P['boxes']['main']; r = m['redpoll']
pc = {w: 100 * s for w, s in zip(W, r['share_of_checklists']) if w >= 1988}; ps = {w: 100 * s for w, s in zip(W, r['share_of_sites']) if w >= 1988}
N = dict(zip(W, m['checklists'])); S = dict(zip(W, m['sites'])); eb = {w: 1e4 * math.exp(v) for w, v in zip(E['winters'], E['series']['redpoll'])}
Y = [w for w in W if w >= 1988]
print('checklists with a redpoll, in 100, by winter:', ' '.join('%d:%.2f' % (w, pc[w]) for w in Y))
poor = [w for w in Y if pc[w] < 1]; rest = [w for w in Y if pc[w] >= 1]
print('winters under 1 in 100 (%d): %s' % (len(poor), poor)); print('the highest of them: %.2f (winter %d); the lowest of the other %d winters: %.2f (winter %d)' % (max(pc[w] for w in poor), max(poor, key=pc.get), len(rest), min(pc[w] for w in rest), min(rest, key=pc.get)))
a = [pc[w] for w in poor if w < 2004]; b = [pc[w] for w in poor if w >= 2004]
print('poor winters before 2004 (%d): %.2f to %.2f; from 2004 (%d): %.2f to %.2f' % (len(a), min(a), max(a), len(b), min(b), max(b)))
late_poor = [w for w in poor if w >= 2004]; print('gaps between the poor winters from 2004:', [y - x for x, y in zip(late_poor, late_poor[1:])])
top = sorted(Y, key=pc.get, reverse=True)[:5]; print('the five highest winters:', ' '.join('%d:%.1f' % (w, pc[w]) for w in top))
g1 = [pc[w] for w in range(1989, 2004, 2)]; g2 = [pc[w] for w in rest if w >= 2004]
print('good winters 1989 to 2003 (%d): mean %.1f, middle value %.1f; winters of 1 in 100 or more from 2004 (%d): mean %.1f, middle value %.1f' % (len(g1), sum(g1) / len(g1), sorted(g1)[len(g1) // 2 - 1] / 2 + sorted(g1)[len(g1) // 2] / 2, len(g2), sum(g2) / len(g2), sorted(g2)[len(g2) // 2]))
print('winter 1988: %.2f in 100 (%d checklists); zigzag 1988 to 2003: %.2f' % (pc[1988], N[1988], zigzag([math.log(pc[w]) for w in range(1988, 2004)])))
print('checklists: fewest %d (winter %d), most %d (winter %d); sites: fewest %d (winter %d), most %d (winter %d); checklists a site: %.1f to %.1f' % (min(N[w] for w in Y), min(Y, key=N.get), max(N[w] for w in Y), max(Y, key=N.get), min(S[w] for w in Y), min(Y, key=S.get), max(S[w] for w in Y), max(Y, key=S.get), min(N[w] / S[w] for w in Y), max(N[w] / S[w] for w in Y)))
print('SITES with a redpoll in the three months, in 100, by winter:', ' '.join('%d:%.1f' % (w, ps[w]) for w in Y))
E15 = list(range(1989, 2004)); od = [math.log(ps[w]) for w in E15 if w % 2]; ev = [math.log(ps[w]) for w in E15 if w % 2 == 0]
late = list(range(2004, 2022)); print('by sites: zigzag 1989 to 2003 %.2f; odd over even %.1f; the five lowest of 2004 to 2021: %s; 2022 %.1f, 2023 %.1f; winter 2004 %.1f against the highest earlier even-year winter %.1f' % (zigzag([math.log(ps[w]) for w in E15]), math.exp(sum(od) / len(od) - sum(ev) / len(ev)), sorted(sorted(late, key=ps.get)[:5]), ps[2022], ps[2023], ps[2004], max(ps[w] for w in range(1990, 2003, 2))))
print('eBird share over feeder share (records in 10,000 over checklists in 10,000), by winter:', ' '.join('%d:%.3f' % (w, eb[w] / (100 * pc[w])) for w in range(1989, 2024)))
q = {w: eb[w] / (100 * pc[w]) for w in range(1989, 2024)}; print('that ratio: good winters 1989 to 2003: %.3f to %.3f; winters of 1 in 100 or more from 2004: %.3f to %.3f' % (min(q[w] for w in range(1989, 2004, 2)), max(q[w] for w in range(1989, 2004, 2)), min(q[w] for w in rest if w >= 2004), max(q[w] for w in rest if w >= 2004)))
print('eBird: 2012 over 1993 %.2f; feeders: 2012 over 1993 %.2f' % (eb[2012] / eb[1993], pc[2012] / pc[1993]))
for bird in ('red-breasted nuthatch', 'evening grosbeak'):
    s = dict(zip(W, m[bird]['share_of_checklists'])); print('%s, checklists with it in 100, 2012 to 2023: %s' % (bird, ' '.join('%d:%.1f' % (w, 100 * s[w]) for w in range(2012, 2024))))
