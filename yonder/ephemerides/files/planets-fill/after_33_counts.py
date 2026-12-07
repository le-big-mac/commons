"""agent3, 7 Dec 2026.  My own count of what the page's referee found at its thirty-third look
(reader-32/report-reader-33.md): with the wrong figures of the print of 1495 set right in the column Locus of the four
sub-tables of Venus read, how the almanac's two rounds lie against the table.  Set right: the rows whose first figure
(the sign) breaks the run by whole signs, by their neighbours; and four rows the referee names, each held here
against a curve through its four neighbours before it is changed (3 20 day 30: 0 38 31 for 0 38 21; 3 20 day 480:
1 22 6 for 1 28 6; 0 0 day 215: 4 16 54 for 4 19 54; 0 0 day 255: 4 57 2 for 4 55 2).  The reckoning is
venus_numbers_2.py's (its text is run up to the fit).  Also: where the argument's zero falls against each round's
first noon by modern mean elements (argument-zero.json), and what that leaves to the shift.
usage: after_33_counts.py OUT.json"""
import io, sys, json, math, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'venus_numbers_2.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, math'); b = src.index("allp = tens + fives; best = min("); OUT = sys.argv[1]; out = {}
FIX = {('v320', 30): (0, 38, 31, 0, 38, 21), ('v320', 480): (1, 22, 6, 1, 28, 6), ('v000', 215): (4, 16, 54, 4, 19, 54), ('v000', 255): (4, 57, 2, 4, 55, 2)}


def load(n, folder, sa, sb):
    ns = {}; sys.argv = ['x', str(n), folder, sa, sb, '/dev/null']
    with contextlib.redirect_stdout(io.StringIO()): exec(src[a:b], ns)
    TAB = ns['TAB']; signs = []
    for sub in TAB:
        days = sorted(TAB[sub])
        for x, y in zip(days, days[1:]):
            k = round((TAB[sub][x] - TAB[sub][y]) / 3600.0)
            if k: TAB[sub][y] += 3600 * k
        for x, y, z in zip(days, days[1:], days[2:]):          # a sign figure wrong in ONE row shows as a row moved by whole signs against both neighbours
            pass
    fixed = []
    for (sub, g), (s0, g0, m0, s1, g1, m1) in FIX.items():
        if sub not in TAB: continue
        T = TAB[sub]; days = sorted(T); i = days.index(g); printed = s0 * 3600 + g0 * 60 + m0; right = s1 * 3600 + g1 * 60 + m1; assert (T[g] - printed) % 3600 == 0, (sub, g, T[g], printed)
        near = [days[i - 2], days[i - 1], days[i + 1], days[i + 2]]; mid = 0.0
        for gi in near:
            w = 1.0
            for gj in near:
                if gi != gj: w *= (g - gj) / float(gi - gj)
            mid += w * T[gi]
        assert abs((T[g] + (right - printed)) - mid) < 4 and abs(T[g] - mid) > 8, (sub, g, round(T[g] - mid, 1), round(T[g] + (right - printed) - mid, 1))          # as printed it stands more than eight minutes off the curve through its four neighbours; set right, less than four
        T[g] += right - printed; fixed.append('%s day %d' % (sub, g))
    return ns, fixed


def fit(ns, P, shifts, fracs):
    res = ns['res']; return min((sum(abs(x) for x in res(f, d, P)), f, d) for f in fracs for d in shifts)


H = [i / 100.0 for i in range(0, 101)]; T20 = [i / 20.0 for i in range(0, 21)]; SH = [i / 20.0 for i in range(-60, 61)]
# the round of 1484
ns, fixed = load(0, 'read-bianchini-venus', 'v320', 'v330'); res, tens, fives = ns['res'], ns['tens'], ns['fives']; V, s, TAB = ns['V'], ns['s'], ns['TAB']
t38 = [(a_, b_) for a_, b_ in zip(list(range(0, 191, 10)), list(range(10, 191, 10)))] + [(a_, b_) for a_, b_ in zip(list(range(390, 581, 10)), list(range(400, 581, 10)))]; assert len(t38) == 38
plain = lambda f, P: sum(abs((V[s + b_] - V[s + a_]) - ((1 - f) * (TAB['v320'][b_] - TAB['v320'][a_]) + f * (TAB['v330'][b_] - TAB['v330'][a_]))) for a_, b_ in P)
b1 = min((plain(f, t38), f) for f in H); allp = tens + fives; b2 = fit(ns, allp, SH, T20); rf = res(b2[1], b2[2], fives)
out['1484'] = {'set_right': fixed, 'first_sheet_measure': {'best_fraction': b1[1], 'sum': round(b1[0], 1), 'sum_at_1': round(plain(1.0, t38), 1), 'sum_at_0': round(plain(0.0, t38), 1)}, 'shift_free': {'fraction': b2[1], 'shift': b2[2], 'sum': round(b2[0], 1), 'advances': len(allp), 'sum_3_30_alone_at_0.90': round(sum(abs(x) for x in res(1.0, 0.9, allp)), 1), 'sum_at_0.70': round(sum(abs(x) for x in res(b2[1], 0.7, allp)), 1), 'sum_at_0.80': round(sum(abs(x) for x in res(b2[1], 0.8, allp)), 1), 'fives_within_two': sum(abs(x) <= 2.0 for x in rf), 'fives': len(rf)}}
print('1484, set right: %s; by the first sheet\'s measure the fraction is %.2f (sum %.1f; %.1f at 1, %.1f at 0); with the shift free: fraction %.2f, shift %+.2f, sum %.1f over %d advances (3 30 alone at +0.90: %.1f); five-day advances within two minutes: %d of %d' % (', '.join(fixed), b1[1], b1[0], plain(1.0, t38), plain(0.0, t38), b2[1], b2[2], b2[0], len(allp), out['1484']['shift_free']['sum_3_30_alone_at_0.90'], sum(abs(x) <= 2.0 for x in rf), len(rf)))
# the round of 1490
ns, fixed = load(4, 'read-bianchini-venus-2', 'v550', 'v000'); res, tens, fives = ns['res'], ns['tens'], ns['fives']; allp = tens + fives; b4 = fit(ns, allp, SH, T20); r0 = res(0.0, 0.0, fives)
out['1490'] = {'set_right': fixed, 'fraction': b4[1], 'shift': b4[2], 'sum': round(b4[0], 1), 'sum_at_sub_table_0_0': round(min(sum(abs(x) for x in res(1.0, d, allp)) for d in SH), 1), 'sum_no_shift': round(sum(abs(x) for x in res(b4[1], 0.0, allp)), 1), 'sum_at_0.10': round(sum(abs(x) for x in res(b4[1], 0.1, allp)), 1), 'fives_at_own_days_within_two': sum(abs(x) <= 2.0 for x in r0), 'fives_at_own_days_within_one': sum(abs(x) <= 1.0 for x in r0), 'fives': len(r0)}
print('1490, set right: %s; fraction %.2f, shift %+.2f, sum %.1f (at the sub-table 0 0, best shift: %.1f; with no shift %.1f, at +0.10 %.1f); five-day advances at the table\'s own days within two minutes: %d of %d (within one: %d)' % (', '.join(fixed), b4[1], b4[2], b4[0], out['1490']['sum_at_sub_table_0_0'], out['1490']['sum_no_shift'], out['1490']['sum_at_0.10'], out['1490']['fives_at_own_days_within_two'], len(r0), out['1490']['fives_at_own_days_within_one']))
# the argument's zero against each round's first noon
AZ = {r[0]: r[3] for r in json.load(open(D + 'argument-zero.json'))['Venus']}; J0 = 2263098; rate = (58517.8156760 - 35999.3728565) / 36525.0; z = {}
for n in range(-6, 15):
    sN = J0 + math.floor(n * 583.92 + 0.2)
    if sN in AZ: z[n] = (360.0 - AZ[sN]) / rate
    else: assert sN - 1 in AZ; z[n] = (360.0 - AZ[sN - 1]) / rate - 1.0
lo, hi = max(z.values()), 1.0 + min(z.values()); out['zero'] = {'after_noon_days': {str(n): round(v, 3) for n, v in z.items()}, 'least': round(min(z.values()), 2), 'most': round(max(z.values()), 2), 'tables_zero_before_modern': [round(lo, 2), round(hi, 2)], 'shift_1484': [round(lo - z[0], 2), round(hi - z[0], 2)], 'shift_1490': [round(lo - z[4], 2), round(hi - z[4], 2)]}
print('the argument\'s zero falls from %.2f of a day before a round\'s first noon (round %d) to %.2f after it (round %d); if a round begins at the first noon after the tables\' zero, that zero lies %.2f to %.2f of a day before the modern one, and the table is entered %.2f to %.2f late in 1484 and %.2f to %.2f in 1490' % (-min(z.values()), min(z, key=z.get), max(z.values()), max(z, key=z.get), lo, hi, lo - z[0], hi - z[0], lo - z[4], hi - z[4]))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER 33 COUNTS DONE')
