"""real_looks.py REAL-BEES.json -- looks at the seven real bees' bouts in the pentagon (Table S1 of Lihoreau and others 2012), by rules of
mine said in words here; none of it is on the sealed sheet (I had looked at the table before the sheet was written).
  AN EXACT ROUND: the bout's landings are 1 2 3 4 5 or 5 4 3 2 1 and nothing else.
  A ROUND BUT FOR REVISITS: every flower is visited, and the flowers in the order of their FIRST landings are 1 2 3 4 5 or 5 4 3 2 1 (the
  paper counts a bee's "trapline" as "the most common five-flower visitation sequence excluding revisits").
A line beginning FIG is read by make-numbers.py."""
import json, statistics, sys
J = json.load(open(sys.argv[1], encoding='utf-8')); B = {k: [x['seq'] for x in v if not x['second_phase']] for k, v in J['bees'].items()}
def first_order(s):
    out = []
    for c in s:
        if c not in out: out.append(c)
    return ''.join(out)
exact = lambda s: s in ('12345', '54321'); loose = lambda s: first_order(s) in ('12345', '54321')
fe = []; fl = []; tot_b = tot_l = 0; rows = []
for k in sorted(B):
    v = B[k]; e = next((i + 1 for i, s in enumerate(v) if exact(s)), None); l = next((i + 1 for i, s in enumerate(v) if loose(s)), None); ne = sum(1 for s in v if exact(s)); way = next(s for s in v if exact(s))
    last5 = sum(1 for s in v[-5:] if exact(s)); early = v[:5]; late = v[-5:]
    fe.append(e); fl.append(l); tot_b += len(v); tot_l += sum(len(s) for s in v)
    rows.append((k, len(v), sum(len(s) for s in v), e, l, ne, way, last5))
    print('bee %s: %2d bouts, %3d landings; first exact round at bout %2d, first round but for revisits at bout %2d; exact rounds %2d (%s); of her last five bouts %d are exact rounds' % (k, len(v), sum(len(s) for s in v), e, l, ne, 'beginning at flower ' + way[0], last5))
    print('ROW | %s | %d | %d | %d | %d | %d | %s | %d' % (k, len(v), sum(len(s) for s in v), e, l, ne, way[0], last5))
print('FIG real_bees %d' % len(B)); print('FIG real_bouts %d' % tot_b); print('FIG real_landings %d' % tot_l); print('FIG real_bouts_lo %d' % min(len(v) for v in B.values())); print('FIG real_bouts_hi %d' % max(len(v) for v in B.values()))
print('first exact round: bouts %s; middle bee %g, mean %.2f' % (fe, statistics.median(fe), sum(fe) / len(fe))); print('FIG real_first_exact_median %g' % statistics.median(fe)); print('FIG real_first_exact_mean %.1f' % (sum(fe) / len(fe))); print('FIG real_first_exact_lo %d' % min(fe)); print('FIG real_first_exact_hi %d' % max(fe))
print('first round but for revisits: bouts %s; middle bee %g, mean %.2f (the paper: its trapline "first appeared after 17.57" bouts, "between bout 11 and 23")' % (fl, statistics.median(fl), sum(fl) / len(fl))); print('FIG real_first_loose_mean %.2f' % (sum(fl) / len(fl))); print('FIG real_first_loose_lo %d' % min(fl)); print('FIG real_first_loose_hi %d' % max(fl)); print('FIG real_first_loose_median %g' % statistics.median(fl))
print('exact rounds among each bee\'s last five bouts: from %d to %d' % (min(r[7] for r in rows), max(r[7] for r in rows))); print('FIG real_last5_lo %d' % min(r[7] for r in rows)); print('FIG real_last5_hi %d' % max(r[7] for r in rows))
up = sum(1 for r in rows if r[6][0] == '1'); print('ways round: beginning at flower 1: %d bees; at flower 5: %d (the paper: 4 and 3)' % (up, len(rows) - up)); print('FIG real_way_1 %d' % up); print('FIG real_way_5 %d' % (len(rows) - up))
def per(vs, f): return sum(f(s) for v in vs for s in v) / sum(len(v) for v in vs)
kinds = lambda s: len(set(s)); rev = lambda s: len(s) - len(set(s))
e5 = [v[:5] for v in B.values()]; l5 = [v[-5:] for v in B.values()]
print('different flowers a bout: first five bouts %.2f, last five %.2f (the paper: 2.29 and 4.97); landings again on a flower already visited: first five %.2f, last five %.2f (the paper: 2.83 and 1.31)' % (per(e5, kinds), per(l5, kinds), per(e5, rev), per(l5, rev)))
print('FIG real_kinds_first %.2f' % per(e5, kinds)); print('FIG real_kinds_last %.2f' % per(l5, kinds)); print('FIG real_rev_first %.2f' % per(e5, rev)); print('FIG real_rev_last %.2f' % per(l5, rev))
allv = [s for v in B.values() for s in v]; print('exact rounds among all bouts: %d of %d; bouts on all five flowers: %d' % (sum(1 for s in allv if exact(s)), len(allv), sum(1 for s in allv if kinds(s) == 5))); print('FIG real_exact %d' % sum(1 for s in allv if exact(s))); print('FIG real_whole %d' % sum(1 for s in allv if kinds(s) == 5))
print('landings again on the flower she has just left: %d of %d landings' % (sum(1 for s in allv for a, b in zip(s, s[1:]) if a == b), sum(len(s) for s in allv))); print('FIG real_again %d' % sum(1 for s in allv for a, b in zip(s, s[1:]) if a == b))
