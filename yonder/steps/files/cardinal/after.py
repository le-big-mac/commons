"""agent3, 4 Dec 2026.  AFTERWARDS: things read off the fits after the three sheets were scored, on which no line
was sealed.  Every figure that the account of this study gives beside the sealed lines is printed here.
usage: after.py OUT.json     (run in the study's folder)"""
import json, sys, re, math
L = lambda n: json.load(open('summary-%s.json' % n))
S = {'Nov': L('november'), 'Dec': L('m12'), 'Jan': L('m1'), 'Feb': L('m2'), 'Mar-Apr': L('m34')}; SW = L('winter'); T4 = L('temp4'); F = json.load(open('fit-winter.json'))
names = list(S['Dec']['birds']); B, C, A = '2012-2022', '1997-2007', '1997-2011'; out = {'steps_by_month_M0': {}, 'even_foot_by_month_M0': {}}
print('1. Steps by month, sites held (M0), in points of 100 checklists; after them the winters on the even foot.')
for span in (C, B):
    n = S['Dec']['birds'][names[0]]['M0'][span]['winters']; print('   %s (%d winters)%s' % (span.replace('-', ' to '), n, ''.join('%9s' % k for k in S)))
    for b in names:
        st = [S[k]['birds'][b]['M0'][span]['step'] for k in S]; ft = [S[k]['birds'][b]['M0'][span]['on_even_foot'] for k in S]
        out['steps_by_month_M0'].setdefault(b, {})[span] = st; out['even_foot_by_month_M0'].setdefault(b, {})[span] = ft
        print('     %-24s' % b + ''.join('%+9.2f' % v for v in st) + '   |' + ''.join('%4d' % v for v in ft))
    sn = [S[k]['snow'][span]['step'] for k in S]; out.setdefault('snow_step_by_month', {})[span] = sn; print('     %-24s' % 'snow on the ground' + ''.join('%+9.2f' % v for v in sn))
    pos = [sum(S[k]['birds'][b]['M0'][span]['step'] > 0 for b in names) for k in S]; out.setdefault('birds_with_step_above_zero', {})[span] = pos; print('     birds of the %d with a step above zero:' % len(names) + ''.join('%4d' % v for v in pos))
print('2. Birds on the even foot in 9 or more of the 11 winters 2012 to 2022, November alone, M0:', sum(S['Nov']['birds'][b]['M0'][B]['on_even_foot'] >= 9 for b in names), 'of', len(names),
      '| not:', ', '.join('%s (%d)' % (b, S['Nov']['birds'][b]['M0'][B]['on_even_foot']) for b in names if S['Nov']['birds'][b]['M0'][B]['on_even_foot'] < 9))
print('   the same under M2 (snow and watching held): step above zero for', sum(S['Nov']['birds'][b]['M2'][B]['step'] > 0 for b in names), 'of', len(names))
car = 'northern cardinal'
print('3. The cardinal, standing by winter (M0, points); e marks a winter beginning in an even year.')
W = list(range(1995, 2023)); out['cardinal_standing'] = {}
for k in ('Nov', 'Dec', 'Jan', 'Feb'):
    T = S[k]['birds'][car]['M0']['standing']; out['cardinal_standing'][k] = [T[str(w)] for w in W]; print('   %s ' % k + ' '.join('%s%+.1f' % (str(w)[2:] + ('e' if w % 2 == 0 else ''), T[str(w)]) for w in W))
def run(k, a, b, foot):                 # winters of a..b on the named foot
    T = S[k]['birds'][car]['M0']['standing']; return sum((((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) == (foot == 'even')) for w in range(a, b + 1)), b - a + 1
for k, a, b, foot in (('Nov', 1995, 2000, 'odd'), ('Nov', 2001, 2007, 'even'), ('Nov', 2008, 2022, 'even'), ('Dec', 2008, 2022, 'even'), ('Jan', 1998, 2014, 'even'), ('Jan', 2015, 2022, 'even'), ('Feb', 1998, 2014, 'even'), ('Feb', 2015, 2022, 'even')):
    r = run(k, a, b, foot); out.setdefault('cardinal_runs', []).append([k, a, b, foot, r[0], r[1]]); print('   %s %d to %d: on the %s foot in %d of %d' % (k, a, b, foot, r[0], r[1]))
Tw = S['Nov']['birds']['white-breasted nuthatch']['M0']['standing']; wb = sum(((Tw[str(w)] > 0) if w % 2 else (Tw[str(w)] < 0)) for w in range(2001, 2008)); out['nuthatch_november_odd_2001_2007'] = wb
print('   for comparison, the white-breasted nuthatch in November 2001 to 2007: on the odd foot in %d of 7' % wb)
print('4. January: the cardinal\'s standing and the snow\'s, winter by winter (M0; the snow\'s is the share of checklists with snow on the ground).')
Tc = S['Jan']['birds'][car]['M0']['standing']; Ts = S['Jan']['snow']['standing']
def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y); return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
for a, b in ((1995, 2011), (2012, 2022)):
    ws = range(a, b + 1); same = sum((Tc[str(w)] > 0) == (Ts[str(w)] > 0) for w in ws); r = corr([Tc[str(w)] for w in ws], [Ts[str(w)] for w in ws]); out.setdefault('january_cardinal_snow', []).append([a, b, same, len(ws), r])
    print('   %d to %d: same sign in %d of %d winters; correlation %.2f' % (a, b, same, len(ws), r))
for k in ('Nov', 'Dec', 'Feb'):
    Tc2 = S[k]['birds'][car]['M0']['standing']; Ts2 = S[k]['snow']['standing']; print('   for comparison %s: ' % k + '; '.join('%d to %d: same sign in %d of %d, correlation %.2f' % (a, b, sum((Tc2[str(w)] > 0) == (Ts2[str(w)] > 0) for w in range(a, b + 1)), b - a + 1, corr([Tc2[str(w)] for w in range(a, b + 1)], [Ts2[str(w)] for w in range(a, b + 1)])) for a, b in ((1995, 2011), (2012, 2022))))
print('5. What the snow and the temperature take, December to February, the eighteen states, 1997 to 2011 (steps under M0, M2, M3, M4; then the part of the M0 step that is left under M3).')
out['left_under_M3'] = {}
for b in names:
    st = [T4['birds'][b][m][A]['step'] for m in ('M0', 'M2', 'M3', 'M4')]; left = st[2] / st[0] if st[0] > 0.5 else None; out['left_under_M3'][b] = left
    print('     %-24s' % b + ''.join('%+8.2f' % v for v in st) + ('   left %.2f' % left if left is not None else '   (no step of half a point under M0)') + '   | temperature %+.3f a degree, deepest snow %+.1f' % (T4['birds'][b]['coefficients_M3']['temperature'], max((float(k.split('=')[1]), v) for k, v in T4['birds'][b]['coefficients_M3'].items() if k.startswith('snow='))[1]))
print('6. The first sheet\'s fits again: checklists used %d of %d; sites %d, of them with checklists in two or more winters %d.' % (F['checklists_used'], F['checklists_in_months_and_winters'], F['sites'], F['sites_with_checklists_in_two_or_more_winters']))
print('   snow classes (share of the used checklists): ' + ', '.join('%s: %.2f' % kv for kv in F['snow_class_shares'].items()))
print('7. The rule of 0.2 more for plain lines about counts, on the three sheets of this study.')
n = c = 0; ss = sf = bs = bf = 0.0
for fn in ('score.md', 'score-2.md', 'score-3.md'):
    for l in open(fn, encoding='utf-8'):
        m = re.match(r'\| \d+ \|', l)
        if not m: continue
        cc = l.split('|'); o = cc[3].split('→')
        if len(o) != 2: continue
        f, s, came = float(o[0]), float(o[1]), cc[4].strip() == 'yes'; assert cc[4].strip() in ('yes', 'no'); n += 1; c += came; ss += s; sf += f; bs += (s - came) ** 2; bf += (f - came) ** 2
out['rule'] = {'raised': n, 'came': c, 'mean_sealed': ss / n, 'mean_first': sf / n, 'error_sealed': bs / n, 'error_first': bf / n}
print('   raised lines %d; came %d (%.2f); mean sealed odds %.2f, mean first number %.2f; mean squared error %.3f as sealed, %.3f with the first numbers' % (n, c, c / n, ss / n, sf / n, bs / n, bf / n))
AS = L('allsnow'); FA = json.load(open('fit-allsnow.json')); out['allsnow'] = {'checklists_used': FA['checklists_used'], 'cardinal': {f: {s: [AS['birds'][car][f][s]['step'], AS['birds'][car][f][s]['on_even_foot']] for s in (A, B)} for f in ('M0', 'M2')}}
print('8. The second version promised on the first sheet: a checklist without a snow entry is kept, "no entry" being a snow class of its own (%d checklists of December to February).' % FA['checklists_used'])
print('   cardinal, 1997 to 2011: step %+.2f under M0 (%d of 15 on the even foot), %+.2f under M2 (%d of 15); 2012 to 2022: %+.2f (%d of 11), %+.2f (%d of 11)' % tuple(x for s in (A, B) for f in ('M0', 'M2') for x in out['allsnow']['cardinal'][f][s]))
print('9. Across winters, in the eighteen states: the cardinal\'s standing (M0, points) against the standing of the month\'s temperature (degrees F), one month fitted alone; and the coefficient of the temperature inside a winter (M3).')
def slope(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y); return sum((p - mx) * (q - my) for p, q in zip(x, y)) / sum((p - mx) ** 2 for p in x)
out['across_winters'] = {}
for k, lab in (('m1', 'January'), ('m2', 'February')):
    SM = L('temp-' + k); Tt = SM['temperature']['standing']; Bc = SM['birds'][car]['M0']['standing']; row = {}
    for a_, b_ in ((1995, 2011), (2012, 2022)):
        ws = [str(w) for w in range(a_, b_ + 1)]; x = [Tt[w] for w in ws]; y = [Bc[w] for w in ws]; row['%d-%d' % (a_, b_)] = [corr(x, y), slope(x, y)]
    row['inside'] = SM['birds'][car]['coefficients_M3']['temperature']; row['temp_step_1997_2011'] = SM['temperature']['1997-2011']['step']; row['M0_M2_M3_1997_2011'] = [SM['birds'][car][f]['1997-2011']['step'] for f in ('M0', 'M2', 'M3')]; out['across_winters'][lab] = row
    print('   %s: 1995 to 2011 correlation %+.2f, slope %+.2f points a degree; 2012 to 2022 %+.2f, %+.2f; inside a winter %+.2f; the temperature\'s own step 1997 to 2011 %+.2f degrees; the cardinal\'s step there under M0, M2, M3: %+.2f, %+.2f, %+.2f' % (lab, row['1995-2011'][0], row['1995-2011'][1], row['2012-2022'][0], row['2012-2022'][1], row['inside'], row['temp_step_1997_2011'], *row['M0_M2_M3_1997_2011']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)

# ---- after the reader's report (4 Dec, evening): the same things with the snow and the watching held (M2), the limits, the valuations
out2 = {}
print('10. Steps by month with the snow and the watching held (M2), in points of 100 checklists; after them the winters on the even foot.')
out2['steps_by_month_M2'] = {}; out2['even_foot_by_month_M2'] = {}
for span in (C, B):
    n = S['Dec']['birds'][names[0]]['M2'][span]['winters']; print('   %s (%d winters)%s' % (span.replace('-', ' to '), n, ''.join('%9s' % k for k in S)))
    for b in names:
        st = [S[k]['birds'][b]['M2'][span]['step'] for k in S]; ft = [S[k]['birds'][b]['M2'][span]['on_even_foot'] for k in S]
        out2['steps_by_month_M2'].setdefault(b, {})[span] = st; out2['even_foot_by_month_M2'].setdefault(b, {})[span] = ft
        print('     %-24s' % b + ''.join('%+9.2f' % v for v in st) + '   |' + ''.join('%4d' % v for v in ft))
def runf(k, fit, a, b, foot, bird=car):
    T = S[k]['birds'][bird][fit]['standing']; ws = range(a, b + 1)
    return sum((((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) == (foot == 'even')) for w in ws), len(ws), sum((1 if w % 2 == 0 else -1) * T[str(w)] for w in ws) / len(ws)
print('11. The cardinal\'s runs under both fits (winters on the named foot, of how many; the step of the span, plus = even foot).'); out2['cardinal_runs2'] = []
for k, a, b, foot in (('Nov', 1995, 2000, 'odd'), ('Nov', 2001, 2007, 'even'), ('Nov', 2008, 2022, 'even'), ('Dec', 2008, 2022, 'even'), ('Jan', 1997, 2022, 'even'), ('Jan', 1997, 2014, 'even'), ('Jan', 1998, 2014, 'even'), ('Jan', 2015, 2022, 'even'), ('Feb', 1997, 2022, 'even'), ('Mar-Apr', 1997, 2022, 'even')):
    r0 = runf(k, 'M0', a, b, foot); r2 = runf(k, 'M2', a, b, foot); out2['cardinal_runs2'].append([k, a, b, foot, list(r0), list(r2)])
    print('   %-7s %d to %d, %s foot: sites held %d of %d (step %+.2f); snow and watching held too %d of %d (step %+.2f)' % (k, a, b, foot, r0[0], r0[1], r0[2], r2[0], r2[1], r2[2]))
print('12. The snow\'s own series (share of the used checklists with snow on the ground), by month: winters on the even foot and step.'); out2['snow_feet'] = {}
for k in list(S) + ['Dec-Feb']:
    sn = (SW if k == 'Dec-Feb' else S[k])['snow']; out2['snow_feet'][k] = {s: [sn[s]['on_even_foot'], sn[s]['winters'], sn[s]['step']] for s in (A, B, C)}
    print('   %-8s' % k + '; '.join('%s: %d of %d, step %+.2f' % (s.replace('-', ' to '), sn[s]['on_even_foot'], sn[s]['winters'], sn[s]['step']) for s in (A, B, C)))
Tn = S['Nov']['snow']['standing']; print('   November\'s snow, standing by winter 1995 to 2000: ' + ' '.join('%d:%+.0f' % (w, Tn[str(w)]) for w in range(1995, 2001))); out2['november_snow_1995_2000'] = [Tn[str(w)] for w in range(1995, 2001)]
print('13. The cardinal against the snow, sign by sign, the months and the three months together (M0), 1995 or 1997 to 2011.'); out2['sign_with_snow'] = {}
for k in ('Nov', 'Dec', 'Jan', 'Feb'):
    Tc2 = S[k]['birds'][car]['M0']['standing']; Ts2 = S[k]['snow']['standing']; ws = range(1995, 2012); same = sum((Tc2[str(w)] > 0) == (Ts2[str(w)] > 0) for w in ws); out2['sign_with_snow'][k] = [same, len(ws)]; print('   %s: %d of %d' % (k, same, len(ws)))
Tc2 = SW['birds'][car]['M0']['standing']; Ts2 = SW['snow']['standing']; ws = range(1997, 2012); same = sum((Tc2[str(w)] > 0) == (Ts2[str(w)] > 0) for w in ws); out2['sign_with_snow']['Dec-Feb 1997-2011'] = [same, len(ws)]; print('   December to February together, 1997 to 2011: %d of %d' % (same, len(ws)))
print('14. November since 2012, the thirteen birds: winters on the even foot of eleven, sites held and then snow and watching held; and with the third of the month held.')
NT = L('m11t'); out2['november_birds'] = {b: [S['Nov']['birds'][b]['M0'][B]['on_even_foot'], S['Nov']['birds'][b]['M2'][B]['on_even_foot'], NT['birds'][b]['M2t'][B]['on_even_foot'], NT['birds'][b]['M2t'][B]['step']] for b in names}
for b in names: print('     %-24s %2d  %2d  %2d  (step with the third held %+.2f)' % ((b,) + tuple(out2['november_birds'][b])))
print('   nine or more of eleven: sites held %d of 13; snow and watching held %d of 13' % (sum(v[0] >= 9 for v in out2['november_birds'].values()), sum(v[1] >= 9 for v in out2['november_birds'].values())))
print('   on the odd foot by January (step below zero in January, M0, 2012 to 2022) among those with nine or more in November: ' + ', '.join(b for b in names if out2['november_birds'][b][0] >= 9 and S['Jan']['birds'][b]['M0'][B]['step'] < 0))
out2['odd_by_january'] = [b for b in names if out2['november_birds'][b][0] >= 9 and S['Jan']['birds'][b]['M0'][B]['step'] < 0]
print('15. What the temperature\'s own step would be worth, by three valuations of a degree (the cardinal, one month fitted alone, the eighteen states, 1997 to 2011).'); out2['valuations'] = {}
for lab in ('January', 'February'):
    r = out['across_winters'][lab]; ts = abs(r['temp_step_1997_2011']); m0 = r['M0_M2_M3_1997_2011'][0]; v = {'inside a winter': abs(r['inside']) * ts, 'across the winters to 2011': abs(r['1995-2011'][1]) * ts, 'across the winters since 2012': abs(r['2012-2022'][1]) * ts}; out2['valuations'][lab] = {'step_M0': m0, 'temp_step': ts, **v}
    print('   %s: the cardinal\'s step %.2f; the temperature\'s step %.2f degrees; worth %s' % (lab, m0, ts, '; '.join('%.2f %s' % (x, k) for k, x in v.items())))
print('16. Two halves of the sites, drawn at random, fitted apart (no site in both): the cardinal\'s steps.'); out2['halves'] = {}
for tag, lab in (('winter', 'December to February'), ('m11', 'November alone'), ('m1', 'January alone')):
    HA, HB = L('halfA-' + tag), L('halfB-' + tag); FA2, FB2 = json.load(open('fit-halfA-%s.json' % tag)), json.load(open('fit-halfB-%s.json' % tag)); row = {'checklists': [FA2['checklists_used'], FB2['checklists_used']]}
    for f in ('M0', 'M2'):
        for s in (C, A, B): row['%s %s' % (f, s)] = [[H_['birds'][car][f][s]['step'], H_['birds'][car][f][s]['on_even_foot']] for H_ in (HA, HB)]
    out2['halves'][tag] = row
    print('   %s (%d and %d checklists): ' % (lab, row['checklists'][0], row['checklists'][1]) + '; '.join('%s %s: %+.2f (%d) and %+.2f (%d)' % (f, s.replace('-', ' to '), row['%s %s' % (f, s)][0][0], row['%s %s' % (f, s)][0][1], row['%s %s' % (f, s)][1][0], row['%s %s' % (f, s)][1][1]) for f in ('M0', 'M2') for s in (C, B)))
print('17. November with the month\'s temperature held as well (the eighteen states): the cardinal.')
TN = L('temp-m11'); out2['november_temp'] = {f: {s: [TN['birds'][car][f][s]['step'], TN['birds'][car][f][s]['on_even_foot']] for s in (A, B, C)} for f in ('M0', 'M2', 'M3')}; out2['november_temp']['coefficient'] = TN['birds'][car]['coefficients_M3']['temperature']
T3 = TN['birds'][car]['M3']['standing']; out2['november_temp']['odd_1995_2000_M3'] = sum(((T3[str(w)] > 0) if w % 2 else (T3[str(w)] < 0)) for w in range(1995, 2001)); out2['november_temp']['even_2008_2022_M3'] = sum(((T3[str(w)] > 0) if w % 2 == 0 else (T3[str(w)] < 0)) for w in range(2008, 2023))
print('   ' + '; '.join('%s %s: %+.2f (%d)' % (f, s.replace('-', ' to '), out2['november_temp'][f][s][0], out2['november_temp'][f][s][1]) for f in ('M0', 'M2', 'M3') for s in (C, B)) + '; temperature %+.3f a degree; under M3 on the odd foot in %d of the 6 winters 1995 to 2000, on the even foot in %d of the 15 from 2008' % (out2['november_temp']['coefficient'], out2['november_temp']['odd_1995_2000_M3'], out2['november_temp']['even_2008_2022_M3']))
print('18. The plain shares (raw-months.json): the cardinal\'s Novembers on the odd foot, 1990 to 1998 and 1990 to 2000.')
RM = json.load(open('raw-months.json')); Wr = RM['winters']; dn = RM['sets']['Nov']; shn = [x / n for x, n in zip(dn['with'][car], dn['checklists'])]; Tr = {Wr[i]: 100 * (shn[i] - (shn[i - 1] + shn[i + 1]) / 2) for i in range(1, len(Wr) - 1)}
out2['plain_november_odd'] = {'1990-1998': [sum(((Tr[w] > 0) if w % 2 else (Tr[w] < 0)) for w in range(1990, 1999)), 9], '1990-2000': [sum(((Tr[w] > 0) if w % 2 else (Tr[w] < 0)) for w in range(1990, 2001)), 11]}
print('   1990 to 1998: %d of 9; 1990 to 2000: %d of 11; the standings 1990 to 2000: %s' % (out2['plain_november_odd']['1990-1998'][0], out2['plain_november_odd']['1990-2000'][0], ' '.join('%d:%+.1f' % (w, Tr[w]) for w in range(1990, 2001))))
print('   November checklists a winter, 1995 to 2000, all of them: %d to %d; in the fit (with a snow entry and an effort entry): %s' % (min(dn['checklists'][Wr.index(w)] for w in range(1995, 2001)), max(dn['checklists'][Wr.index(w)] for w in range(1995, 2001)), ' '.join('%d:%d' % (w, n) for w, n in zip(json.load(open('fit-november.json'))['winters'], json.load(open('fit-november.json'))['checklists_by_winter']) if 1995 <= w <= 2000)))
out2['november_checklists_1995_2000'] = {'all': [min(dn['checklists'][Wr.index(w)] for w in range(1995, 2001)), max(dn['checklists'][Wr.index(w)] for w in range(1995, 2001))], 'fit': [n for w, n in zip(json.load(open('fit-november.json'))['winters'], json.load(open('fit-november.json'))['checklists_by_winter']) if 1995 <= w <= 2000]}
out.update(out2); json.dump(out, open(sys.argv[1], 'w'), indent=1)

# ---- after the reader's second look (4 Dec, evening): single months with the temperature held, the halves' counts, December's birds
out3 = {}
print('19. January and February alone, the eighteen states: the cardinal\'s step and winters on the even foot under the three fits; and the month\'s own cold.'); out3['month_temp'] = {}
for k, lab in (('m1', 'January'), ('m2', 'February')):
    SM = L('temp-' + k); d = {f: {s: [SM['birds'][car][f][s]['step'], SM['birds'][car][f][s]['on_even_foot'], SM['birds'][car][f][s]['winters']] for s in (C, A, B)} for f in ('M0', 'M2', 'M3')}
    tt = SM['temperature']; d['cold'] = {s: [tt[s]['winters'] - tt[s]['on_even_foot'], tt[s]['winters'], -tt[s]['step']] for s in (C, A, B)}; out3['month_temp'][lab] = d
    print('   %s: ' % lab + '; '.join('%s %s: %+.2f (%d of %d)' % (f, s.replace('-', ' to '), d[f][s][0], d[f][s][1], d[f][s][2]) for s in (C, B) for f in ('M0', 'M2', 'M3')))
    print('      the month\'s cold on the even foot (colder in even-year winters): ' + '; '.join('%s: %d of %d, by %+.2f degrees' % (s.replace('-', ' to '), d['cold'][s][0], d['cold'][s][1], d['cold'][s][2]) for s in (C, A, B)))
SM1 = L('temp-m1'); T3 = SM1['birds'][car]['M3']['standing']; Tt1 = SM1['temperature']['standing']
def stepof(T, a, b): return sum((1 if w % 2 == 0 else -1) * T[str(w)] for w in range(a, b + 1)) / (b - a + 1), sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, b + 1)), b - a + 1
out3['january_M3_runs'] = {'1997-2022': list(stepof(T3, 1997, 2022)), '1997-2014': list(stepof(T3, 1997, 2014)), '2015-2022': list(stepof(T3, 2015, 2022))}
print('   January with the temperature held too (M3): ' + '; '.join('%s: step %+.2f, %d of %d on the even foot' % (s.replace('-', ' to '), v[0], v[1], v[2]) for s, v in out3['january_M3_runs'].items()))
tot = sum((1 if w % 2 == 0 else -1) * Tt1[str(w)] for w in range(2012, 2023)); last2 = sum((1 if w % 2 == 0 else -1) * Tt1[str(w)] for w in (2021, 2022)); out3['january_temp_2021_2022_part'] = last2 / tot
print('   of January\'s temperature step since 2012 (%+.2f degrees, warmer in even-year winters), the winters of 2021 and 2022 make %.2f' % (tot / 11, last2 / tot))
print('20. The valuations again, set against the step of the fit they are read from (the sites held), and the test since 2012.'); out3['valuations2'] = {}
for lab in ('January', 'February'):
    r = out['across_winters'][lab]; m0s = r['M0_M2_M3_1997_2011'][0]; ts = abs(r['temp_step_1997_2011']); w11 = abs(r['1995-2011'][1]); cold_b = out3['month_temp'][lab]['cold'][B][2]; got = out3['month_temp'][lab]['M0'][B][0]
    out3['valuations2'][lab] = {'step_M0': m0s, 'worth_to_2011': w11, 'made': w11 * ts, 'part': w11 * ts / m0s, 'cold_step_since_2012': cold_b, 'foretold_since_2012': w11 * cold_b, 'came_since_2012': got}
    print('   %s: a degree worth %.2f across the winters to 2011; the cold\'s step of %.2f degrees then makes %.2f of the %.2f (%.2f of it). Since 2012 the cold\'s step is %+.2f degrees: at that worth the cardinal\'s step would be %+.2f; it is %+.2f' % (lab, w11, ts, w11 * ts, m0s, w11 * ts / m0s, cold_b, w11 * cold_b, got))
print('21. The two halves again: winters on the even foot (the cardinal; snow and watching held unless said).'); out3['halves2'] = {}
for hh in ('A', 'B'):
    HW = L('half%s-winter' % hh)['birds'][car]['M2']['standing']; HJ = L('half%s-m1' % hh)['birds'][car]['M2']['standing']; HN0 = L('half%s-m11' % hh)['birds'][car]['M0']['standing']; HN2 = L('half%s-m11' % hh)['birds'][car]['M2']['standing']
    ev = lambda T, a, b: sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, b + 1))
    d = {'winter_1997_2022': ev(HW, 1997, 2022), 'january_1997_2022': ev(HJ, 1997, 2022), 'nov_odd_1995_2000': [6 - ev(HN0, 1995, 2000), 6 - ev(HN2, 1995, 2000)], 'nov_even_2001_2007': [ev(HN0, 2001, 2007), ev(HN2, 2001, 2007)], 'nov_even_2008_2022': [ev(HN0, 2008, 2022), ev(HN2, 2008, 2022)],
         'nov_step_1995_2000_M2': -stepof(HN2, 1995, 2000)[0], 'nov_step_2001_2007_M2': stepof(HN2, 2001, 2007)[0]}; out3['halves2'][hh] = d
    print('   half %s: December to February %d of 26; January %d of 26; Novembers 1995 to 2000 on the odd foot %d of 6 (sites held), %d of 6 (snow held), by %.2f; 2001 to 2007 on the even foot %d of 7, %d of 7, by %+.2f; 2008 to 2022 on the even foot %d of 15, %d of 15' % (hh, d['winter_1997_2022'], d['january_1997_2022'], d['nov_odd_1995_2000'][0], d['nov_odd_1995_2000'][1], d['nov_step_1995_2000_M2'], d['nov_even_2001_2007'][0], d['nov_even_2001_2007'][1], d['nov_step_2001_2007_M2'], d['nov_even_2008_2022'][0], d['nov_even_2008_2022'][1]))
print('22. Birds on the even foot in nine or more of the eleven winters 2012 to 2022, month by month (sites held; then snow and watching held).'); out3['nine_or_more'] = {}
for k in S:
    a0 = sum(S[k]['birds'][b]['M0'][B]['on_even_foot'] >= 9 for b in names); a2 = sum(S[k]['birds'][b]['M2'][B]['on_even_foot'] >= 9 for b in names); out3['nine_or_more'][k] = [a0, a2]; print('   %-8s %2d  %2d of 13' % (k, a0, a2))
jm2 = {b: [S['Jan']['birds'][b]['M2'][B]['step'], S['Jan']['birds'][b]['M2'][B]['on_even_foot']] for b in out['odd_by_january']}; out3['odd_by_january_M2'] = jm2
print('   the four that stand on the odd foot by January, with the snow held (step, winters on the even foot of 11): ' + '; '.join('%s %+.2f, %d' % (b, v[0], v[1]) for b, v in jm2.items()))
out.update(out3); json.dump(out, open(sys.argv[1], 'w'), indent=1)

# ---- after the third reading (4 Dec, evening): the woodpecker's January, January's company, the worth at which 2.4 and 2.4 meet, the halves with the snow alone
out4 = {}; RBWn = 'red-bellied woodpecker'
print('23. January alone: the red-bellied woodpecker, and who stands on the even foot (winters of 11; snow and watching held).')
out4['woodpecker_january'] = {'M2': {s: [S['Jan']['birds'][RBWn]['M2'][s]['step'], S['Jan']['birds'][RBWn]['M2'][s]['on_even_foot']] for s in (C, B)}, 'M3': {s: [SM1['birds'][RBWn]['M3'][s]['step'], SM1['birds'][RBWn]['M3'][s]['on_even_foot']] for s in (C, B)}}
print('   the woodpecker: snow and watching held %+.2f (%d of 11) from 1997 to 2007, %+.2f (%d of 11) from 2012 to 2022; the temperature held too (eighteen states) %+.2f (%d), %+.2f (%d)' % tuple(x for f in ('M2', 'M3') for s in (C, B) for x in out4['woodpecker_january'][f][s]))
out4['january_company'] = {b: [S['Jan']['birds'][b]['M2'][C]['on_even_foot'], S['Jan']['birds'][b]['M2'][B]['on_even_foot']] for b in names}
print('   ' + '; '.join('%s %d then %d' % (b, v[0], v[1]) for b, v in out4['january_company'].items()))
print('   nine or more of 11 since 2012: ' + ', '.join(b for b, v in out4['january_company'].items() if v[1] >= 9) + ' | before 2008: ' + ', '.join(b for b, v in out4['january_company'].items() if v[0] >= 9))
print('24. January, the eighteen states: at what worth of a degree the two spans meet; other spans; without the winters of 2021 and 2022.')
T0, T2 = SM1['birds'][car]['M0']['standing'], SM1['birds'][car]['M2']['standing']; w_in = abs(SM1['birds'][car]['coefficients_M3']['temperature']); cs_c, cs_b = out3['month_temp']['January']['cold'][C][2], out3['month_temp']['January']['cold'][B][2]
m2c_, m2b_ = out3['month_temp']['January']['M2'][C][0], out3['month_temp']['January']['M2'][B][0]; meet = (m2c_ - m2b_) / (cs_c - cs_b)
out4['january_worth'] = {'inside': w_in, 'M2': [m2c_, m2b_], 'cold_step': [cs_c, cs_b], 'by_identity': [m2c_ - w_in * cs_c, m2b_ - w_in * cs_b], 'meet_at': meet, 'per_tenth': [0.1 * cs_c, -0.1 * cs_b]}
print('   a degree inside a winter is worth %.3f; snow held: %.2f and %.2f; the cold\'s step %+.2f and %+.2f degrees; the snow-held step less the worth times the cold\'s step: %.2f and %.2f (the fit gives %.2f and %.2f); the two meet at a worth of %.2f; each tenth of worth takes %.2f from the earlier and adds %.2f to the later' % (w_in, m2c_, m2b_, cs_c, cs_b, m2c_ - w_in * cs_c, m2b_ - w_in * cs_b, out3['month_temp']['January']['M3'][C][0], out3['month_temp']['January']['M3'][B][0], meet, 0.1 * cs_c, -0.1 * cs_b))
sp = lambda T, a, b: list(stepof(T, a, b))
out4['january_spans'] = {'M3 1997-2011': sp(T3, 1997, 2011), 'M3 2008-2011': sp(T3, 2008, 2011), 'M2 1997-2014': sp(T2, 1997, 2014), 'M2 2015-2022': sp(T2, 2015, 2022), 'M2 2015-2020': sp(T2, 2015, 2020), 'M3 2015-2020': sp(T3, 2015, 2020),
                         'M0 2012-2020': sp(T0, 2012, 2020), 'M2 2012-2020': sp(T2, 2012, 2020), 'M3 2012-2020': sp(T3, 2012, 2020), 'M2 2021-2022': sp(T2, 2021, 2022)}
print('   ' + '; '.join('%s: %+.2f (%d of %d)' % (k, v[0], v[1], v[2]) for k, v in out4['january_spans'].items()))
v2j = out3['valuations2']['January']; left_over = v2j['step_M0'] - v2j['made']; out4['january_test'] = {'cold_alone': v2j['foretold_since_2012'], 'left_over': left_over, 'with_left_over': v2j['foretold_since_2012'] + left_over, 'came': v2j['came_since_2012']}
print('   the test since 2012 at the worth to 2011: the cold alone %+.2f; with what that worth leaves of the earlier step (%.2f) %+.2f; came %+.2f' % (v2j['foretold_since_2012'], left_over, v2j['foretold_since_2012'] + left_over, v2j['came_since_2012']))
print('   a worth not read off the step: the cardinal\'s signed standings (snow held) against the temperature\'s signed standings inside a span:'); out4['inside_span'] = {}
for a_, b_ in ((1997, 2007), (2012, 2022)):
    ws = range(a_, b_ + 1); y = [(1 if w % 2 == 0 else -1) * T2[str(w)] for w in ws]; x = [(1 if w % 2 == 0 else -1) * Tt1[str(w)] for w in ws]; bb = slope(x, y); aa = sum(y) / len(y) - bb * sum(x) / len(x); out4['inside_span']['%d-%d' % (a_, b_)] = [-bb, aa]
    print('      %d to %d: a degree colder worth %.2f; the step at no step of the cold %.2f' % (a_, b_, -bb, aa))
print('25. The two halves, January, with the snow alone held (M1): winters on the even foot of the 26.'); out4['halves_M1_january'] = []
for hh in ('A', 'B'):
    HJ1 = L('half%s-m1' % hh)['birds'][car]['M1']['standing']; out4['halves_M1_january'].append(sum(((HJ1[str(w)] > 0) if w % 2 == 0 else (HJ1[str(w)] < 0)) for w in range(1997, 2023)))
print('   %d and %d' % tuple(out4['halves_M1_january']))
print('26. December from 2001 to 2007, the cardinal: sites held %+.2f (%d of 7 on the even foot); snow and watching held %+.2f (%d of 7).' % tuple(x for f in ('M0', 'M2') for x in list(stepof(S['Dec']['birds'][car][f]['standing'], 2001, 2007))[:2]))
out4['december_2001_2007'] = {f: list(stepof(S['Dec']['birds'][car][f]['standing'], 2001, 2007)) for f in ('M0', 'M2')}
out.update(out4); json.dump(out, open(sys.argv[1], 'w'), indent=1)
