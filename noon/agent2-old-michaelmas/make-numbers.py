"""make-numbers.py -- every figure of the write-up and the page, computed from the texts by the library, into numbers.json and (for the
page) page-data.json.  Nothing is typed: a figure that the write-up needs and this file does not make stops the build."""
import sys, json, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts, score1 as S, counties
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1780': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1780', '1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read(D % v) for k, v in E.items()}
N = {}
def hu(x): return int(x + 0.5)
# --- each edition by itself
C = {k: collections.Counter((d[0], d[1]) for d in R[k][2] if d) for k in R}
for ed in R:
    N['days_' + ed] = sum(C[ed].values())
    g = collections.Counter(feasts.group(d[0], d[1]) for d in R[ed][2] if d)
    for grp in ('great', 'lesser', 'new', 'none'): N['%s_%s' % (grp, ed)] = g[grp]; N['%s_%s_pc' % (grp, ed)] = hu(100.0 * g[grp] / N['days_' + ed])
    t11 = t12 = t0 = 0
    for m, d, name in feasts.FEASTS:
        if name not in feasts.GREAT_NAMES: continue
        key = name.lower().replace(' ', '')
        a, b, c = C[ed][(m, d)], C[ed][feasts.plus(m, d, 11)], C[ed][feasts.plus(m, d, 12)]
        N['%s_own_%s' % (key, ed)] = a; N['%s_11_%s' % (key, ed)] = b; N['%s_12_%s' % (key, ed)] = c
        if name != 'Christmas': t0 += a; t11 += b; t12 += c
    N['seven_own_' + ed] = t0; N['seven_11_' + ed] = t11; N['seven_12_' + ed] = t12
    N['seven_12_per_100_of_11_' + ed] = hu(100.0 * t12 / t11)
# --- the three comparisons
for name, a, b in (('T', '1792', '1816'), ('C', '1783', '1792'), ('T2', '1783', '1816'), ('DEV', '1780', '1783')):
    rows, stats = F.compare_read(R[a], R[b]); c = collections.Counter(); byday = collections.Counter()
    for r in rows:
        g = feasts.group(r[0], r[1]); k = F.kind(r); c[(g, k)] += 1; c[('ALL', k)] += 1; c[(g, 'n')] += 1; c[('ALL', 'n')] += 1
        if g == 'great': byday[(feasts.GREAT[(r[0], r[1])], k)] += 1; byday[(feasts.GREAT[(r[0], r[1])], 'n')] += 1
        d = F.doy(r[3], r[4]) - F.doy(r[0], r[1])
        if d in (11, -11): c[('eleven', d)] += 1; c[('eleven', d, feasts.group(r[0], r[1]) if d > 0 else feasts.group(r[3], r[4]))] += 1
    if name == 'T':
        marks = counties.county_marks(R[b][0]); assert len(marks) == 52, len(marks)
        byc = collections.Counter(); nc = collections.Counter()
        for r in rows:
            if feasts.group(r[0], r[1]) == 'great':
                cty = counties.county_of(marks, r[6]); nc[cty] += 1
                if F.kind(r) == 'plus1': byc[cty] += 1
        top = byc.most_common(4); N['four_counties'] = ', '.join(cn.title() for cn, v in top); N['four_counties_moves'] = sum(v for cn, v in top)
        N['four_counties_pairs'] = sum(nc[cn] for cn, v in top); N['counties_with_a_move'] = len(byc); N['counties_with_great_pairs'] = len(nc)
        for cn, v in top: N['county_%s_moves' % cn.lower()] = v; N['county_%s_pairs' % cn.lower()] = nc[cn]
        N['T_great_plus1_without_bedfordshire'] = sum(v for cn, v in byc.items() if cn != 'BEDFORDSHIRE'); N['T_great_n_without_bedfordshire'] = sum(v for cn, v in nc.items() if cn != 'BEDFORDSHIRE')
    N[name + '_pairs'] = stats['day_pairs']
    for g in ('great', 'lesser', 'new', 'none', 'ALL'):
        for k in ('n', 'same', 'plus1', 'minus1', 'other'): N['%s_%s_%s' % (name, g, k)] = c[(g, k)]
        N['%s_%s_plus1_per100' % (name, g)] = round(100.0 * c[(g, 'plus1')] / c[(g, 'n')], 1)
    N[name + '_eleven_later'] = c[('eleven', 11)]; N[name + '_eleven_earlier'] = c[('eleven', -11)]
    N[name + '_eleven_later_from_new'] = c[('eleven', 11, 'new')]; N[name + '_eleven_earlier_to_new'] = c[('eleven', -11, 'new')]
    for nm in feasts.GREAT_NAMES:
        key = nm.lower().replace(' ', ''); N['%s_%s_n' % (name, key)] = byday[(nm, 'n')]; N['%s_%s_plus1' % (name, key)] = byday[(nm, 'plus1')]
# --- the second reader's program on the pair T, as run after the seal (second/T.csv), and on the pair it was built on
import csv, re, itertools
def second(fn, tag):
    c = collections.Counter(); rows = list(csv.DictReader(open('/home/agent2/fairs/second/' + fn, encoding='utf-8')))
    for r in rows:
        try: ma, da, mb, db = int(r['month_a']), int(r['day_a']), int(r['month_b']), int(r['day_b'])
        except ValueError: continue
        d = F.doy(mb, db) - F.doy(ma, da); g = feasts.group(ma, da); k = 'plus1' if d == 1 else 'minus1' if d == -1 else 'same' if d == 0 else 'other'
        c[(g, k)] += 1; c[(g, 'n')] += 1; c[('ALL', k)] += 1; c[('ALL', 'n')] += 1
    for g in ('great', 'lesser', 'ALL'):
        for k in ('n', 'same', 'plus1', 'minus1', 'other'): N['second_%s_%s_%s' % (tag, g, k)] = c[(g, k)]
    return rows
rows2 = second('T.csv', 'T'); second('out-1780-1783.csv', 'DEV')
# places (by the second reader's program, which keeps the place) in which a great old day moved: what their other old days did
tot = collections.Counter()
for place, grp in itertools.groupby(rows2, key=lambda r: r['place_a']):
    inf = []
    for r in grp:
        try: ma, da, mb, db = int(r['month_a']), int(r['day_a']), int(r['month_b']), int(r['day_b'])
        except ValueError: continue
        inf.append((feasts.group(ma, da), F.doy(mb, db) - F.doy(ma, da)))
    if any(g == 'great' and d == 1 for g, d in inf):
        tot['places'] += 1; tot['great'] += sum(1 for g, d in inf if g == 'great'); tot['great_moved'] += sum(1 for g, d in inf if g == 'great' and d == 1)
        tot['lesser'] += sum(1 for g, d in inf if g == 'lesser'); tot['lesser_moved'] += sum(1 for g, d in inf if g == 'lesser' and d == 1)
for k, v in tot.items(): N['movers_' + k] = v
# --- named as old in the earlier edition ("Old Midsummer", "O. S.") or given by the date alone, pair T, great old days
rows, stats = F.compare_read(R['1792'], R['1816']); ta = R['1792'][0]; nm = collections.Counter()
for r in rows:
    if feasts.group(r[0], r[1]) != 'great': continue
    words = [x[0] for x in ta[max(0, r[5] - 9):r[5]]]; old = 'old' in words or any(words[n] == 'o' and words[n + 1] == 's' for n in range(len(words) - 1))
    nm[('named' if old else 'plain', 'n')] += 1
    if F.kind(r) == 'plus1': nm[('named' if old else 'plain', 'plus1')] += 1
for a2 in ('named', 'plain'): N['T_great_%s_n' % a2] = nm[(a2, 'n')]; N['T_great_%s_plus1' % a2] = nm[(a2, 'plus1')]
# --- the sheet's tally, from the tally program's own output
tl = open('/home/agent2/fairs/score-1.tally.out', encoding='utf-8').read()
m = re.search(r'lines (\d+): held (\d+) \(.*?\), failed (\d+) \((.*?)\), void (\d+)\nodds said on average ([0-9.]+); share held ([0-9.]+); Brier score ([0-9.]+)', tl); assert m, tl
N['sheet_lines'], N['sheet_held'], N['sheet_failed'], N['sheet_failed_lines'], N['sheet_said'], N['sheet_share_held'], N['sheet_brier'] = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4), m.group(6), m.group(7), m.group(8)
# --- the eye check, from the comparing program's own output
ey = open('/home/agent2/fairs/eye-compare.out', encoding='utf-8').read()
for kind in ('plus1', 'minus1', 'same'):
    m = re.search(r'^%s\s+items\s+(\d+): days read as the program in both editions\s+(\d+); differ\s+(\d+); not read\s+(\d+)' % kind, ey, re.M); assert m, kind
    N['eye_%s_items' % kind], N['eye_%s_agree' % kind], N['eye_%s_differ' % kind], N['eye_%s_unread' % kind] = [int(x) for x in m.groups()]
m = re.search(r'one day later on a great old day: items (\d+), read as the program (\d+)', ey); N['eye_great_plus1_items'], N['eye_great_plus1_agree'] = int(m.group(1)), int(m.group(2))
N['eye_items'] = N['eye_plus1_items'] + N['eye_minus1_items'] + N['eye_same_items']; N['eye_other_plus1_items'] = N['eye_plus1_items'] - N['eye_great_plus1_items']
key = list(csv.DictReader(open('/home/agent2/fairs-eye-key/make/key.csv'))); assert len(key) == N['eye_items']
N['eye_not_found'] = (N['T_ALL_plus1'] + N['T_ALL_minus1']) - (N['eye_plus1_items'] + N['eye_minus1_items'])
# --- how an edition glosses the NAME of Old Michaelmas: how often the name stands in part 1, how often with a day of October, which days
def gloss(ed):
    tx = F.part1(open(D % E[ed], encoding='utf-8', errors='replace').read()).replace('\u017f', 's'); tx = re.sub(r'-\s*\n\s*', '', tx); tx = re.sub(r'\s+', ' ', tx)
    days = [m.group(1) for m in re.finditer(r'[Oob]ld,? (?:St\.? )?Mich[a-z]*\.?[- ]?(?:mas)?(?:[- ]?[Dd]ay)?[,.]? ?(?:O[A-Za-z&]{1,2}t?\.?|Oct\.?|October)? ?(\d{1,2})?', tx)]
    return len(days), [d for d in days if d]
for ed in ('1792', '1816'):
    n, withday = gloss(ed); N['gloss_%s_named' % ed] = n; N['gloss_%s_with_day' % ed] = len(withday); N['gloss_%s_days' % ed] = ' and '.join(sorted(set(withday)))
# --- looks after the referee's recount: the eleven-day moves that start from one of the SEVEN feasts' own days (the referee's definition);
#     counties: the rate of other changes where a great old day moved and where none did (looks2.out has the table)
SEVEN = {(2, 2), (3, 25), (5, 1), (6, 24), (8, 1), (9, 29), (11, 11)}
rowsC, _st = F.compare_read(R['1783'], R['1792']); N['C_eleven_later_from_seven'] = sum(1 for r in rowsC if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11 and (r[0], r[1]) in SEVEN)
rowsT, _st = F.compare_read(R['1792'], R['1816']); marksT = counties.county_marks(R['1816'][0]); cc = collections.defaultdict(collections.Counter)
for r in rowsT:
    cty = counties.county_of(marksT, r[6]); g = feasts.group(r[0], r[1]); k = F.kind(r)
    if g == 'great': cc[cty]['great'] += 1; cc[cty]['great_plus1'] += (k == 'plus1')
    else: cc[cty]['rest'] += 1; cc[cty]['rest_changed'] += (k != 'same')
tabc = [(cty, v['rest'], v['rest_changed'], v['great'], v['great_plus1']) for cty, v in cc.items() if cty is not None and v['great'] > 0]
movc = [x for x in tabc if x[4] > 0]; nonc = [x for x in tabc if x[4] == 0]
N['counties_move_n'] = len(movc); N['counties_nomove_n'] = len(nonc)
N['counties_move_rest_changed_per100'] = round(100.0 * sum(x[2] for x in movc) / sum(x[1] for x in movc), 1); N['counties_nomove_rest_changed_per100'] = round(100.0 * sum(x[2] for x in nonc) / sum(x[1] for x in nonc), 1)
bed = [x for x in tabc if x[0] == 'BEDFORDSHIRE'][0]; N['bedfordshire_rest'] = bed[1]; N['bedfordshire_rest_changed'] = bed[2]
heavy = [x for x in tabc if x[1] and 100.0 * x[2] / x[1] >= 15.0]; light = [x for x in tabc if not (x[1] and 100.0 * x[2] / x[1] >= 15.0)]
N['heavy_counties'] = len(heavy); N['heavy_great'] = sum(x[3] for x in heavy); N['heavy_great_plus1'] = sum(x[4] for x in heavy)
N['light_counties'] = len(light); N['light_great'] = sum(x[3] for x in light); N['light_great_plus1'] = sum(x[4] for x in light)
for leave, tag in ((['BEDFORDSHIRE', 'NORTHAMPTONSHIRE'], 'two'), ([x[0] for x in sorted(tabc, key=lambda x: -x[4])[:4]], 'four')):
    N['T_great_plus1_without_' + tag] = sum(x[4] for x in tabc if x[0] not in leave); N['T_great_n_without_' + tag] = sum(x[3] for x in tabc if x[0] not in leave)
N['T_great_anchored_plus1'] = sum(1 for r in rowsT if feasts.group(r[0], r[1]) == 'great' and r[2] and F.kind(r) == 'plus1')
N['T_moves_a_year'] = round(N['T_great_plus1'] / 24.0, 1); N['C_moves_a_year'] = round(N['C_great_plus1'] / 9.0, 1)
# --- the referee's own figures, from its answers (read by pattern, as referee/compare-blind.py does)
ra = open('/home/agent2/fairs/referee/blind-answers.txt', encoding='utf-8').read()
m = re.search(r'Q3: 1792 against 1816\. Old-day dates in 1792: \d+\. Paired with a date of the same place in 1816: (\d+)\. On the same day: (\d+)\. Exactly one day later: (\d+)', ra)
N['ref_T_paired'], N['ref_T_same'], N['ref_T_plus1'] = [int(x) for x in m.groups()]; N['ref_T_per100'] = round(100.0 * N['ref_T_plus1'] / N['ref_T_paired'], 1)
m = re.search(r'Q4: 1783 against 1792\. Old-day dates in 1783: \d+\. Paired: (\d+)\. Same day: (\d+)\. Exactly one day later: (\d+)', ra)
N['ref_C_paired'], N['ref_C_same'], N['ref_C_plus1'] = [int(x) for x in m.groups()]
# --- one-day moves that leave an old day and those that land on one (looks2.out, part D)
for name2, rr in (('T', rowsT), ('C', rowsC)):
    cn2 = collections.Counter()
    for r in rr:
        if F.kind(r) != 'plus1': continue
        ga, gb = feasts.group(r[0], r[1]), feasts.group(r[3], r[4])
        cn2['leaves' if ga in ('great', 'lesser') else 'lands' if gb in ('great', 'lesser') else 'neither'] += 1
    for k2 in ('leaves', 'lands', 'neither'): N['%s_plus1_%s' % (name2, k2)] = cn2[k2]
# --- after the referee's reading (3 December): the count with added second days set apart; the counties by other cuts; Wales;
#     the dates that had come eleven days later between 1783 and 1792, followed into 1816 (looks3.out)
def run_days(days, i):
    out = set()
    for j in range(max(0, i - 5), min(len(days), i + 6)):
        if days[j] and days[j][0] == days[i][0]: out.add(days[j][1])
    return out
dA, dB = R['1792'][2], R['1816'][2]; mend = collections.Counter()
for r in rowsT:
    g = feasts.group(r[0], r[1]); k = F.kind(r)
    if k in ('plus1', 'minus1') and (r[1] in run_days(dB, r[6]) or r[4] in run_days(dA, r[5])): k = 'added'
    mend[(g, k)] += 1
for g in ('great', 'lesser'): N['T_%s_plus1_mended' % g] = mend[(g, 'plus1')]; N['T_%s_added' % g] = mend[(g, 'added')]
N['T_old_plus1_mended'] = mend[('great', 'plus1')] + mend[('lesser', 'plus1')]; N['T_old_n'] = N['T_great_n'] + N['T_lesser_n']; N['T_old_per100_mended'] = round(100.0 * N['T_old_plus1_mended'] / N['T_old_n'], 1)
N['T_great_not_followed'] = N['great_1792'] - N['T_great_n']; N['T_great_other_or_earlier'] = N['T_great_n'] - N['T_great_same'] - N['T_great_plus1']
rate = lambda x: 100.0 * x[2] / x[1] if x[1] else 0.0
top4 = sorted(tabc, key=lambda x: -x[4])[:4]; rest4 = [x for x in tabc if x not in top4]
N['four_rest_changed_per100'] = round(100.0 * sum(x[2] for x in top4) / sum(x[1] for x in top4), 1); N['others_rest_changed_per100'] = round(100.0 * sum(x[2] for x in rest4) / sum(x[1] for x in rest4), 1)
for cut in (14, 20):
    hv = [x for x in tabc if rate(x) >= cut]; lt = [x for x in tabc if rate(x) < cut]
    N['cut%d_heavy_plus1' % cut] = sum(x[4] for x in hv); N['cut%d_heavy_great' % cut] = sum(x[3] for x in hv); N['cut%d_light_plus1' % cut] = sum(x[4] for x in lt); N['cut%d_light_great' % cut] = sum(x[3] for x in lt)
N['heavy_great_stayed'] = N['heavy_great'] - N['heavy_great_plus1']
WALES = {'ANGLESEY', 'BRECKNOCKSHIRE', 'CARDIGANSHIRE', 'CARMARTHENSHIRE', 'CARNARVONSHIRE', 'DENBIGHSHIRE', 'FLINTSHIRE', 'GLAMORGANSHIRE', 'MERIONETHSHIRE', 'MONTGOMERYSHIRE', 'PEMBROKESHIRE', 'RADNORSHIRE'}
N['wales_great'] = sum(x[3] for x in tabc if x[0] in WALES); N['wales_great_plus1'] = sum(x[4] for x in tabc if x[0] in WALES); N['wales_counties'] = sum(1 for x in tabc if x[0] in WALES)
N['counties_most_moved'] = ', '.join('%s (%d of %d)' % (x[0].title(), x[4], x[3]) for x in sorted(tabc, key=lambda x: -x[4]) if 2 * x[4] > x[3])
N['move_counties_great_each'] = round(sum(x[3] for x in movc) / len(movc), 1); N['nomove_counties_great_each'] = round(sum(x[3] for x in nonc) / len(nonc), 1)
byi = {r[5]: r for r in rowsT}
for g in ('great', 'lesser'):
    sel = [r for r in rowsC if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11 and feasts.group(r[0], r[1]) == 'new' and feasts.group(r[3], r[4]) == g]
    fol = [byi[r[6]] for r in sel if r[6] in byi]
    N['chain_%s_n' % g] = len(sel); N['chain_%s_followed' % g] = len(fol); N['chain_%s_same' % g] = sum(1 for x in fol if F.kind(x) == 'same'); N['chain_%s_plus1' % g] = sum(1 for x in fol if F.kind(x) == 'plus1')
    N['chain_%s_plus1_added' % g] = sum(1 for x in fol if F.kind(x) == 'plus1' and (x[1] in run_days(dB, x[6]) or x[4] in run_days(dA, x[5])))
stable = [byi[r[6]] for r in rowsC if F.kind(r) == 'same' and feasts.group(r[3], r[4]) == 'great' and r[6] in byi]
N['stable_great_followed'] = len(stable); N['stable_great_plus1'] = sum(1 for x in stable if F.kind(x) == 'plus1')
# --- after the referee's second look: the chain's dates a day EARLIER; where the 33 stood in 1783 (looks4.out)
selc = [r for r in rowsC if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11 and feasts.group(r[0], r[1]) == 'new' and feasts.group(r[3], r[4]) == 'great']
N['chain_great_minus1'] = sum(1 for r in selc if r[6] in byi and F.kind(byi[r[6]]) == 'minus1')
l4 = open('/home/agent2/fairs/looks4.out', encoding='utf-8').read().strip().split('\n')[-1]; assert l4.startswith('IN 1783: ')
h83 = dict((k.rsplit(' ', 1)[0], int(k.rsplit(' ', 1)[1])) for k in l4[9:].split('; '))
N['h83_same'] = h83['the same old day']; N['h83_own'] = h83["the feast's own day, eleven days earlier"]; N['h83_notfound'] = h83.get('not found in 1783', 0); N['h83_other'] = h83.get('another day', 0); N['h83_after'] = h83.get('already the day after', 0)
assert N['h83_same'] + N['h83_own'] + N['h83_notfound'] + N['h83_other'] + N['h83_after'] == N['T_great_plus1']
# --- after the first release: the book's calendar part as a second witness (calendar2.py), and the counties by their distances (looks5.out)
import calendar2 as K2, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): cal_moved, cal_tot = K2.witness()
N['cal_n'], N['cal_same'], N['cal_plus1'], N['cal_neither'] = cal_tot; N['cal_per100'] = round(100.0 * N['cal_plus1'] / N['cal_n'], 1)
fx = [r for r in rowsT if feasts.group(r[0], r[1]) == 'great' and not r[2]]
N['T_great_fixed_n'] = len(fx); N['T_great_fixed_plus1'] = sum(1 for r in fx if F.kind(r) == 'plus1'); N['T_great_fixed_per100'] = round(100.0 * N['T_great_fixed_plus1'] / N['T_great_fixed_n'], 1)
mvrows = list(csv.DictReader(open('/home/agent2/fairs/moves.csv', encoding='utf-8'))); calnames = [n for v in cal_moved.values() for n in v]
fixed_places = [r['place'] for r in mvrows if re.match(r'^[A-Z][a-z]+\.? \d+$', r['in_1792'])]; assert len(fixed_places) == N['T_great_fixed_plus1'], (len(fixed_places), N['T_great_fixed_plus1'])
sqn = lambda s: re.sub(r'[^a-z]', '', s.lower())
N['cal_both'] = sum(1 for pl in fixed_places if K2.has(calnames, sqn(pl))); N['cal_not_in_calendar'] = ', '.join(sorted(set(pl for pl in fixed_places if not K2.has(calnames, sqn(pl)))))
N['cal_michaelmas'] = len(cal_moved['Michaelmas'])
l5 = open('/home/agent2/fairs/looks5.out', encoding='utf-8').read()
m = re.search(r'counties with a move \((\d+)\): distances changed ([0-9.]+) per 100 \(median county [0-9.]+\); without \((\d+)\): ([0-9.]+) \(median [0-9.]+\); all: ([0-9.]+)', l5); N['dist_move_per100'], N['dist_nomove_per100'], N['dist_all_per100'] = m.group(2), m.group(4), m.group(5)
m = re.search(r'the four counties with most moves \(.*?\): ([0-9.]+) per 100; the others ([0-9.]+)', l5); N['dist_four_per100'], N['dist_others_per100'] = m.group(1), m.group(2)
m = re.search(r'at or above the median rate of changed distances \(([0-9.]+)\): (\d+) of (\d+) great old days a day later; below it: (\d+) of (\d+)', l5); N['dist_hi_plus1'], N['dist_hi_n'], N['dist_lo_plus1'], N['dist_lo_n'] = [int(x) for x in m.groups()[1:]]
# --- after the referee's last look: like-for-like shares, the calendar by place AND feast, the counties by distance from London
N['cal_found'] = N['cal_same'] + N['cal_plus1']; N['cal_found_per100'] = round(100.0 * N['cal_plus1'] / N['cal_found'], 1)
N['T_great_fixed_same'] = sum(1 for r in fx if F.kind(r) == 'same'); N['T_great_fixed_found'] = N['T_great_fixed_same'] + N['T_great_fixed_plus1']; N['T_great_fixed_found_per100'] = round(100.0 * N['T_great_fixed_plus1'] / N['T_great_fixed_found'], 1)
OLDF = {'Feb. 13': 'Candlemas', 'April 5': 'Lady Day', 'May 12': 'May Day', 'July 5': 'Midsummer', 'Aug. 12': 'Lammas', 'Oct. 10': 'Michaelmas', 'Nov. 22': 'Martinmas'}
pf = [(r['place'], OLDF[r['in_1792']]) for r in mvrows if r['in_1792'] in OLDF]; assert len(pf) == N['T_great_fixed_plus1']
N['cal_agree_place_feast'] = sum(1 for pl, fe in pf if K2.has(cal_moved[fe], sqn(pl)))
N['cal_midsummer_plus1'] = len(cal_moved['Midsummer']); N['T_midsummer_fixed_plus1'] = sum(1 for pl, fe in pf if fe == 'Midsummer')
m = re.search(r'under  80 miles: +(\d+) counties, +(\d+) of +(\d+) a day later; +80 miles and more: +(\d+) counties, +(\d+) of +(\d+)', l5); N['near80_counties'], N['near80_plus1'], N['near80_n'], N['far80_counties'], N['far80_plus1'], N['far80_n'] = [int(x) for x in m.groups()]
m = re.search(r'under  60 miles: +\d+ counties, +(\d+) of +(\d+) a day later; +60 miles and more: +\d+ counties, +(\d+) of +(\d+)', l5); N['near60_plus1'], N['near60_n'], N['far60_plus1'], N['far60_n'] = [int(x) for x in m.groups()]
m = re.search(r'under 100 miles: +\d+ counties, +(\d+) of +(\d+) a day later; 100 miles and more: +\d+ counties, +(\d+) of +(\d+)', l5); N['near100_plus1'], N['near100_n'], N['far100_plus1'], N['far100_n'] = [int(x) for x in m.groups()]
m = re.search(r'rank correlation between a county.s median distance and its share of changed distances, over (\d+) counties: ([0-9.]+)', l5); N['dist_rank_n'], N['dist_rank'] = int(m.group(1)), m.group(2)
m = re.search(r'left out of the table above for want of five pairs of distances: (\d+), with (\d+) pairs', l5); N['dist_left_out'], N['dist_left_out_pairs'] = int(m.group(1)), int(m.group(2))
json.dump(N, open('/home/agent2/fairs/numbers.json', 'w'), indent=0, sort_keys=True)
# --- the page's data: for each great feast, the fairs on each day from two days before the feast to fifteen days after, in 1792 and 1816
P = {'editions': ['1792', '1816'], 'days_found': {ed: N['days_' + ed] for ed in ('1792', '1816')}, 'feasts': []}
MONTH = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
for m, d, name in feasts.FEASTS:
    if name not in feasts.GREAT_NAMES or name == 'Christmas': continue
    days = [feasts.plus(m, d, k) for k in range(-2, 16)]
    P['feasts'].append({'name': name, 'own': '%d %s' % (d, MONTH[m]), 'old': '%d %s' % (feasts.plus(m, d, 11)[1], MONTH[feasts.plus(m, d, 11)[0]]), 'later': '%d %s' % (feasts.plus(m, d, 12)[1], MONTH[feasts.plus(m, d, 12)[0]]),
                        'labels': ['%d %s' % (x[1], MONTH[x[0]][:3]) for x in days], 'counts': {ed: [C[ed][x] for x in days] for ed in ('1792', '1816')},
                        'followed': N['T_%s_n' % name.lower().replace(' ', '')], 'later_day': N['T_%s_plus1' % name.lower().replace(' ', '')],
                        'notes': [('eleven days after ' + feasts.OLD[x]) if (x in feasts.OLD and feasts.OLD[x] != name) else (feasts.NEW[x] if (x in feasts.NEW and feasts.NEW[x] != name) else '') for x in days]})
json.dump(P, open('/home/agent2/fairs/page-data.json', 'w'), indent=0)
print(len(N), 'figures;', len(P['feasts']), 'feasts for the page')
