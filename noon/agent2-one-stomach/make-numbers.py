"""make-numbers.py -- every figure of the write-up, counted from the study's own files (and from the lines its programs print), into numbers.json.
Run after table_compare.py, editions_compare.py, experiments_compare.py, score1.py, rows_look.py and recount_compare.py have written their outputs."""
import json, re, subprocess, sys
U = '/home/agent2/beaumont/'; PY = ['/home/agent2/vuza/.venv/bin/python', '-I']; N = {}
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(U + p, encoding='utf-8') if not l.startswith('#')]
run = lambda *a: subprocess.run(PY + [U + a[0]] + list(a[1:]), capture_output=True, text=True, cwd=U).stdout
W = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
# the tables
E = rd('table-1838.tsv'); N['ROWS_1838'] = str(len(E)); N['STOMACH_ROWS'] = str(sum(1 for e in E if e[4] != '-')); N['VIAL_ROWS'] = str(sum(1 for e in E if e[6] != '-')); assert not any('?' in e[2:7] for e in E)
F = rd('table-1833.tsv'); N['ROWS_1833'] = str(len(F)); N['EDITION_PAIRS'] = str(len(rd('editions.tsv')))
o = run('editions_compare.py'); m = re.search(r"(\d+) rows in the first edition's table; cells on which the two readers differ: (\d+)", o); assert m and m.group(1) == N['ROWS_1833']; N['CELLS_DIFFER_1833'] = m.group(2)
m = re.search(r'(\d+) rows of 1833 have a row of 1838 with the same head word and the same two times; (\d+) have none; (\d+) rows of 1838 are left over', o); assert m and m.group(1) == N['EDITION_PAIRS']; N['ONLY_1833'], N['ONLY_1838'] = m.group(2), m.group(3)
# the experiments
o = run('experiments_compare.py')
m = re.search(r'lengths stated in words: by A (\d+) meals, by B (\d+), the same meal and the same length by both (\d+)', o); N['LEN_A'], N['LEN_B'], N['LEN_BOTH'] = m.groups()
m = re.search(r'(\d+) experiments: in both readings (\d+)', o); N['EXPERIMENTS'], N['EXP_BOTH'] = m.groups()
m = re.search(r'lines in both: (\d+); "NONE" \(no meal followed\) by A (\d+), by B (\d+), by both (\d+)', o); N['LINES'], N['NONE_BOTH'] = m.group(1), m.group(4)
m = re.search(r'meals by both: (\d+); the same time eaten (\d+); the same time empty \(or "-" by both\) (\d+)', o); N['MEALS'], N['SAME_EATEN'], N['SAME_EMPTY'] = m.groups()
m = re.search(r'meals for which either reader gives both times: (\d+); the readers agree on both times in (\d+)', o); N['EITHER_BOTH'], N['AGREE_BOTH'] = m.groups()
for w in ('mixed', 'string', 'unwell', 'exercise', 'rest'):
    m = re.search(r'flag "%s": by A (\d+), by B (\d+), by both (\d+)' % w, o); N['FLAG_%s_A' % w.upper()], N['FLAG_%s_B' % w.upper()], N['FLAG_%s' % w.upper()] = m.groups()
M = rd('meals.tsv'); meals = [m_ for m_ in M if m_[5] not in ('NONE', '') and m_[6] not in ('NONE', '')]; assert str(len(meals)) == N['MEALS']
N['WITH_DURATION'] = str(sum(1 for m_ in meals if m_[16])); N['BY_CLOCK'] = str(sum(1 for m_ in meals if m_[17] == 'clock')); N['BY_WORDS'] = str(sum(1 for m_ in meals if m_[17] == 'words')); N['NO_DURATION'] = str(len(meals) - int(N['WITH_DURATION']))
for s in (1, 2, 3, 4): N['EXP_SERIES_%d' % s] = str(len(set(m_[0] for m_ in M if m_[0].startswith('%d-' % s))))
# the score
o = open(U + 'score-1.out', encoding='utf-8').read(); assert o == run('score1.py'), 'score-1.out is not what the scorer prints now'
m = re.search(r'pairs named by matcher A (\d+), by matcher B (\d+), by both (\d+) \(both with the letter S: (\d+)\)', o); N['PAIRS_A'], N['PAIRS_B'], N['PAIRS_BOTH'], N['PAIRS_S'] = m.groups()
for name, tag in (('STRICT', 'S_'), ('LOOSE', 'L_')):
    part = o[o.index(name):]; part = part[:part.index('SCORE:') + 400]
    N[tag + 'EXACT'] = re.search(r'exact rows: (\d+) of', part).group(1); m = re.search(r'exact rows whose exact meals are all mixed: (\d+) of (\d+)', part); N[tag + 'EXACT_MIXED'] = m.group(1)
    N[tag + 'ONE'] = re.search(r'rows with exactly one bearing meal: (\d+)', part).group(1); N[tag + 'NONE'] = re.search(r'rows with no bearing meal: (\d+)', part).group(1)
    m = re.search(r'rows with three or more bearing meals with a duration: (\d+); within 15 minutes of their mean: (\d+)', part); N[tag + 'THREE'], N[tag + 'NEAR'] = m.groups()
    m = re.search(r'meals that bear on a row: (\d+); mixed: (\d+)', part); N[tag + 'BEARING'], N[tag + 'BEARING_MIXED'] = m.groups()
    m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+) \(the same odds on every line would score ([\d.]+)\)', part); N[tag + 'SCORED'], N[tag + 'HELD'], N[tag + 'FAILED'], N[tag + 'VOID'], N[tag + 'ODDS'], N[tag + 'BRIER'], N[tag + 'FLAT'] = m.groups()
assert (N['S_HELD'], N['S_FAILED']) == (N['L_HELD'], N['L_FAILED'])
# the look, for both joins (L2_: the pairs both matchers named; F_: the pairs either matcher named), counted here from the files
ns_ = {}; exec(compile(open(U + 'join.py', encoding='utf-8').read(), 'join.py', 'exec'), ns_)
hm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]); fm = lambda m: '%d:%02d' % (int(m + 0.5) // 60, int(m + 0.5) % 60)
ROWS = [(int(e[0]), e[2], e[3], hm(e[4])) for e in E if e[4] != '-']; NUM = {n[0]: (n[1], n[2]) for n in rd('meal-numbers.tsv')}
fl = lambda x: set(y.strip() for y in x.split(',') if y.strip() not in ('-', ''))
MEAL = {(m_[0], m_[1]): dict(agree=m_[15] == 'yes', min=int(m_[16]) if m_[16] else None, mixed='mixed' in fl(m_[11]) and 'mixed' in fl(m_[12])) for m_ in meals}
def look(mode, tag):
    P = ns_['pairs'](mode); st = []
    for n, art, prep, t in ROWS:
        ks = [(NUM[mm], P[(mm, r)]) for (mm, r) in P if r == n and NUM[mm] in MEAL and MEAL[NUM[mm]]['agree']]; ds = [MEAL[k]['min'] for k, s_ in ks if MEAL[k]['min'] is not None]
        ex = [k for k, s_ in ks if MEAL[k]['min'] == t]
        st.append(dict(n=n, art=art, prep=prep, t=t, meals=len(ks), timed=len(ds), mean=(sum(ds) / len(ds)) if ds else None, kind='exact' if ex else 'none' if not ks else 'untimed' if not ds else 'other', allmixed=bool(ex) and all(MEAL[k]['mixed'] for k in ex), single=any(not MEAL[k]['mixed'] for k in ex), ds=sorted(ds), sex=any(s_ == 'S' and MEAL[k]['min'] == t for k, s_ in ks)))
    c = lambda k: str(sum(1 for r in st if r['kind'] == k))
    N[tag + 'EXACT'], N[tag + 'NONE'], N[tag + 'UNTIMED'], N[tag + 'OTHER'] = c('exact'), c('none'), c('untimed'), c('other')
    N[tag + 'EXACT_MIXED'] = str(sum(1 for r in st if r['allmixed'])); N[tag + 'EXACT_SINGLE'] = str(sum(1 for r in st if r['single'])); N[tag + 'EXACT_SINGLE_LIST'] = '; '.join((r['art'] + ', ' + r['prep']).lower() for r in st if r['single'])
    N[tag + 'EXACT_S'] = str(sum(1 for r in st if r['sex']))
    one = [r for r in st if r['meals'] == 1]; N[tag + 'ONE_MEAL'] = str(len(one)); N[tag + 'ONE_EXACT'] = str(sum(r['kind'] == 'exact' for r in one)); N[tag + 'ONE_OTHER'] = str(sum(r['kind'] == 'other' for r in one)); N[tag + 'ONE_UNTIMED'] = str(sum(r['kind'] == 'untimed' for r in one))
    N[tag + 'ONE_OTHER_LIST'] = '; '.join('%s, %s (table %s, the meal %s)' % (r['art'].lower(), r['prep'].lower(), fm(r['t']), fm(r['ds'][0])) for r in one if r['kind'] == 'other')
    few = [r for r in st if 1 <= r['meals'] <= 2]; N[tag + 'FEW_MEALS'] = str(len(few)); N[tag + 'FEW_EXACT'] = str(sum(r['kind'] == 'exact' for r in few))
    many = [r for r in st if r['timed'] >= 3]; N[tag + 'MANY'] = str(len(many)); N[tag + 'MANY_BELOW'] = str(sum(1 for r in many if r['t'] < r['mean'] - 15)); N[tag + 'MANY_ABOVE'] = str(sum(1 for r in many if r['t'] > r['mean'] + 15)); N[tag + 'MANY_WITHIN'] = str(len(many) - int(N[tag + 'MANY_BELOW']) - int(N[tag + 'MANY_ABOVE']))
    N[tag + 'NONE_LIST'] = '; '.join((r['art'] + ', ' + r['prep']).lower() for r in st if r['kind'] == 'none')
    return st
SEALED = look('both', 'L2_'); FINAL = look('either', 'F_')
assert (N['L2_EXACT'], N['L2_NONE'], N['L2_ONE_MEAL'], N['L2_MANY'], N['L2_MANY_WITHIN'], N['L2_EXACT_MIXED']) == (N['L_EXACT'], N['L_NONE'], N['L_ONE'], N['L_THREE'], N['L_NEAR'], N['L_EXACT_MIXED']), 'the look of the sealed join is not the scorer\'s loose count'
for name, tag in (('rows-look-sealed.out', 'L2_'), ('rows-look.out', 'F_')):
    o = open(U + name, encoding='utf-8').read(); assert o == run(*(['rows_look.py'] + (['sealed'] if 'sealed' in name else []))), name + ' is not what the program prints now'
    m = re.search(r"rows: (\d+); exact \(some bearing meal has the row's time to the minute\) (\d+); no bearing meal (\d+); bearing meals but none timed (\d+); timed meals but none exact (\d+)", o); assert (m.group(2), m.group(3), m.group(4), m.group(5)) == (N[tag + 'EXACT'], N[tag + 'NONE'], N[tag + 'UNTIMED'], N[tag + 'OTHER']), name
PE, PB = ns_['pairs']('either'), ns_['pairs']('both'); N['PAIRS_EITHER'] = str(len(PE)); N['PAIRS_ONE_ONLY'] = str(len(PE) - len(PB))
POOLS = (('bread', (71,)), ('potatoes', (33, 34, 73)), ('pork', (46, 47, 56, 87, 90, 94)), ('boiled beef', (39, 66, 86))); POOLROWS = set(r for name, rs in POOLS for r in rs)
N['POOL_LIST'] = '; '.join('%s %d' % (name, sum(1 for (mm, r), s_ in PE.items() if s_ == 'U' and r in rs)) for name, rs in (('bread', (71,)), ('potatoes', (33, 34, 73)), ('pork', (46, 47, 56, 87, 90, 94)), ('boiled beef', (39, 66, 86))))
N['ARTICLES'] = str(len(set(e[2] for e in E if e[4] != '-')))
N['UNSURE_1838'] = str(sum(1 for e in E if 'unsure' in e[7])); N['UNSURE_1833'] = str(sum(1 for e in F if 'unsure' in e[8]))
out = [r for r in FINAL if r['timed'] >= 3 and r['n'] not in POOLROWS]; N['OUT_MANY'] = str(len(out)); N['OUT_BELOW'] = str(sum(1 for r in out if r['t'] < r['mean'] - 15)); N['OUT_ABOVE'] = str(sum(1 for r in out if r['t'] > r['mean'] + 15)); N['OUT_WITHIN'] = str(len(out) - int(N['OUT_BELOW']) - int(N['OUT_ABOVE']))
# the placebo
o = open(U + 'placebo.out', encoding='utf-8').read(); assert o == run('placebo.py'), 'placebo.out is not what the program prints now'
for tag, head in (('ALL', 'all 97 rows'), ('FEW', 'rows with one or two bearing meals'), ('ONE', 'rows with exactly one bearing meal')):
    m = re.search(re.escape(head) + r'.*?exact as printed: +(\d+); with the times dealt out at random: mean ([\d.]+), middle (\d+), 19 in 20 between (\d+) and (\d+), most (\d+); as many as printed or more in (\d+) of 10000', o)
    N['PL_%s_REAL' % tag], N['PL_%s_MEAN' % tag], N['PL_%s_MID' % tag], N['PL_%s_LO' % tag], N['PL_%s_HI' % tag], N['PL_%s_MOST' % tag], N['PL_%s_GE' % tag] = m.groups()
assert N['PL_ALL_REAL'] == N['F_EXACT'] and N['PL_FEW_REAL'] == N['F_FEW_EXACT'] and N['PL_ONE_REAL'] == N['F_ONE_EXACT']
# the look made after the plain reader's remark (meal_not_food.py)
o = open(U + 'meal-not-food.out', encoding='utf-8').read(); assert o == run('meal_not_food.py'), 'meal-not-food.out is not what the program prints now'
hmw = lambda s: '%d h %s' % (int(s.split(':')[0]), s.split(':')[1]) if s.split(':')[1] != '00' else '%d h' % int(s.split(':')[0])
for tag, head in (('ALL', 'all'), ('MIXED', 'eaten, of several things (both readers: mixed)'), ('SINGLE', 'eaten, of one article'), ('STRING', 'put in on a string or in a bag')):
    m = re.search(r'(?m)^   ' + re.escape(head) + r' +(\d+) meals; average (\d+:\d\d); the middle one (\d+:\d\d); the middle half from (\d+:\d\d) to (\d+:\d\d)', o)
    N['MNF_%s_N' % tag] = m.group(1); N['MNF_%s_MEAN' % tag], N['MNF_%s_MID' % tag], N['MNF_%s_Q1' % tag], N['MNF_%s_Q3' % tag] = [hmw(x) for x in m.groups()[1:]]
for tag, head in (('ROWS', 'rows'), ('ART', 'articles (groups of rows of one article)')):
    m = re.search(r'(?m)^   ' + re.escape(head) + r': (\d+)\n +the table\'s times for them: from (\d+:\d\d) to (\d+:\d\d); average (\d+:\d\d); standard deviation (\d+) minutes\n +their meals\' averages: +from (\d+:\d\d) to (\d+:\d\d); average (\d+:\d\d); standard deviation (\d+) minutes\n +the table below the meals\' average by more than a quarter of an hour: (\d+); above it by more: (\d+); within: (\d+)\n +rank correlation of the table\'s time with the meals\' average: ([\d.]+); as high or higher in (\d+) of (\d+) dealings', o)
    g = m.groups(); N['MNF_%s_N' % tag] = g[0]; N['MNF_%s_T_LO' % tag], N['MNF_%s_T_HI' % tag], N['MNF_%s_T_MEAN' % tag] = hmw(g[1]), hmw(g[2]), hmw(g[3]); N['MNF_%s_T_SD' % tag] = g[4]
    N['MNF_%s_M_LO' % tag], N['MNF_%s_M_HI' % tag], N['MNF_%s_M_MEAN' % tag] = hmw(g[5]), hmw(g[6]), hmw(g[7]); N['MNF_%s_M_SD' % tag] = g[8]; N['MNF_%s_BELOW' % tag], N['MNF_%s_ABOVE' % tag], N['MNF_%s_WITHIN' % tag] = g[9:12]
    N['MNF_%s_RHO' % tag], N['MNF_%s_HITS' % tag], N['MNF_DEALS'] = g[12], g[13], '{:,}'.format(int(g[14])); N['MNF_%s_ONE_IN' % tag] = str(int(round(int(g[14]) / int(g[13]) / 5.0)) * 5)
assert N['MNF_ROWS_N'] == N['F_MANY'] and N['MNF_ROWS_BELOW'] == N['F_MANY_BELOW'] and N['MNF_ROWS_ABOVE'] == N['F_MANY_ABOVE'] and N['MNF_ROWS_WITHIN'] == N['F_MANY_WITHIN'], 'the two counts of rows with three or more timed meals differ'
for nrow, tag in ((71, 'BREAD'), (90, 'PORKB'), (94, 'PORKR'), (41, 'OYST'), (33, 'POTR')):
    m = re.search(r'(?m)^ +%d .{30} .{11} +(\d+:\d\d) \| +(\d+:\d\d) \| +(\d+)$' % nrow, o); N['MNF_%s_T' % tag], N['MNF_%s_M' % tag], N['MNF_%s_K' % tag] = hmw(m.group(1)), hmw(m.group(2)), m.group(3)
# the blind recount of that look (a fresh instance's own program): its figures must be mine, and its variant without one meal is quoted from its reply
o = open(U + 'check/recount-meal-food-report.md', encoding='utf-8').read()
m = re.search(r'\| 2\. Rows with three or more \| (\d+) \| (\d+) \(row 75 drops out\) \|', o); assert m and m.group(1) == N['MNF_ROWS_N']; N['RC_ROWS_WITHOUT'] = m.group(2)
m = re.search(r'\| 3\. Spearman, rows \| ([\d.]+) \| ([\d.]+) \([\d.]+\) \|', o); assert m and m.group(1) == N['MNF_ROWS_RHO']; N['RC_RHO_WITHOUT'] = m.group(2)
m = re.search(r'\| 4\. Spearman, groups \| ([\d.]+) \| ([\d.]+) \([\d.]+\) \|', o); assert m and m.group(1) == N['MNF_ART_RHO']; N['RC_ART_RHO_WITHOUT'] = m.group(2)
m = re.search(r'\| 2\. Below / above / within \| (\d+) / (\d+) / (\d+) \|', o); assert m and m.groups() == (N['MNF_ROWS_BELOW'], N['MNF_ROWS_ABOVE'], N['MNF_ROWS_WITHIN'])
m = re.search(r'\| 4\. Below / above / within \| (\d+) / (\d+) / (\d+) \|', o); assert m and m.groups() == (N['MNF_ART_BELOW'], N['MNF_ART_ABOVE'], N['MNF_ART_WITHIN'])
assert '| All agreed, timed meals | %s | 3:30' % N['MNF_ALL_N'] in o and '| Mixed and not on a string | %s | 3:40' % N['MNF_MIXED_N'] in o and '| Not mixed and not on a string | %s | 2:21' % N['MNF_SINGLE_N'] in o and '**Groups:** %s.' % N['MNF_ART_N'] in o
assert '| 71, Bread, wheat, fresh, Baked | 3:30 | 118 | 110 | 3:41 (220.9545 min) | 90 |' in o and 'first quartile 3:00, third quartile 4:30' in o
# the sibling rows' meals (sibling_chance.py)
o = open(U + 'sibling-chance.out', encoding='utf-8').read(); assert o == run('sibling_chance.py'), 'sibling-chance.out is not what the program prints now'
m = re.search(r"as printed: (\d+) of the (\d+) rows whose own meals took other times have a sibling row's meal of exactly their time \((\d+) of the \d+ have a sibling row with timed meals of its own\)", o); N['SIB_N'], N['SIB_OTHER'], N['SIB_CAN'] = m.groups(); assert N['SIB_OTHER'] == N['F_OTHER']
m = re.search(r'with the times dealt out at random: middle (\d+), 19 in 20 between (\d+) and (\d+), most (\d+); as many as printed or more in (\d+) of 10000', o); N['SIB_MID'], N['SIB_LO'], N['SIB_HI'], N['SIB_MOST'], N['SIB_GE'] = m.groups(); N['SIB_GE_100'] = str(int(round(int(N['SIB_GE']) / 100.0)))
N['SIB_N_WORD'] = W[int(N['SIB_N'])]; N['SIB_MID_WORD'] = W[int(N['SIB_MID'])]
# what is left of the 97 rows beside those with a meal of the row's time and those with no meal (for the page's table of three counts)
for tag in ('S', 'L2', 'F'): N[tag + '_REST'] = str(int(N['STOMACH_ROWS']) - int(N[tag + '_EXACT']) - int(N[tag + '_NONE']))
assert int(N['F_REST']) == int(N['F_OTHER']) + int(N['F_UNTIMED']) and int(N['L2_REST']) == int(N['L2_OTHER']) + int(N['L2_UNTIMED']); N['F_HOLLOW'] = str(int(N['F_NONE']) + int(N['F_UNTIMED']))
assert int(N['MNF_MIXED_N']) + int(N['MNF_SINGLE_N']) + int(N['MNF_STRING_N']) == int(N['MNF_ALL_N']) == int(N['WITH_DURATION'])
# the recount
o = open(U + 'check/recount-compare.out', encoding='utf-8').read(); m = re.search(r'recount lines paired with a meal of the readings: (\d+); the same hours (\d+); differing (\d+); not comparable (\d+); not paired (\d+)', o); N['RECOUNT'], N['RECOUNT_SAME'], N['RECOUNT_DIFFER'], N['RECOUNT_CUT'], N['RECOUNT_UNPAIRED'] = m.groups(); N['RECOUNT_COMPARABLE'] = str(int(N['RECOUNT_SAME']) + int(N['RECOUNT_DIFFER']))
json.dump(N, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False); print(len(N), 'figures')
