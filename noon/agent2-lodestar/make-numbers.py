"""make-numbers.py -- numbers.json: every figure and table that the write-up and the page print, taken from the print-outs (score.out,
score-corrected.out, score-2.out, sheet2-again.out, looks.out, count-only.out), from books.tsv, the corpus and the page's data; nothing
typed.  It also holds every quoted run of words in the write-up and the page against the saved texts and the readers' reports (white
space made single; a run from a book must stand in ONE block of its text), and checks the words that lean on figures."""
import csv, json, math, os, re, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, U)
import corpus, finder
rd = lambda f: open(U + f, encoding='utf-8').read()
N, T = {}, {}
# a figure to the whole minute, a half counted up, its sign kept: the page's rule, so that what is shown adds up
whole = lambda m: (-1 if float(m) < 0 else 1) * int(math.floor(abs(float(m)) + 0.5))
dm = lambda m: '%d° %02d′' % (abs(whole(m)) // 60, abs(whole(m)) % 60)
pm = lambda d: '%+d' % d if d else '0'
L = rd('looks.out')
for k, v in re.findall(r'(?m)^FIG (\S+) (.+)$', L): N[k.upper()] = v
# ---- the corpus, the finder, the books
B = corpus.books(); N['CORPUS'] = str(len(B)); yrs = [int(re.search(r'\d{4}', b['date']).group(0)) for b in B]; N['CORPUS_FIRST'], N['CORPUS_LAST'] = str(min(yrs)), str(max(yrs)); N['CORPUS_AFTER_1700'] = str(sum(1 for y in yrs if y > 1700))
m = re.search(r'FINDER: (\d+) texts read; (\d+) blocks; (\d+) with a star word; (\d+) hits; (\d+) near hits', rd('count-only.out')); assert m and m.group(1) == N['CORPUS']
N['BLOCKS'], N['STAR_BLOCKS'], N['HITS'], N['NEAR'] = '{:,}'.format(int(m.group(2))), m.group(3), m.group(4), m.group(5); N['MARKED'] = str(int(m.group(4)) + int(m.group(5)))
lr = re.search(r'LONGREAD: (\d+) blocks of more than 300 words; (\d+) stretches shown', rd('longread.txt')); N['LONG_BLOCKS'], N['LONG_STRETCHES'] = lr.group(1), lr.group(2)
rows = [l.split('\t') for l in rd('books.tsv').strip().split('\n')][1:]; rows0 = [l.split('\t') for l in rd('books-as-scored.tsv').strip().split('\n')][1:]
N['TEXTS_MARKED'] = str(len(rows)); withfig = [r for r in rows if r[4] != '-']; N['BOOKS'] = str(len(withfig)); N['NO_FIGURE'] = str(len(rows) - len(withfig)); N['BOOKS_FIRST_SCORED'] = str(sum(1 for r in rows0 if r[4] != '-'))
bk = [l.split(' | ')[1:] for l in re.findall(r'(?m)^BOOK \| .+$', L)]; assert len(bk) == len(withfig) == 18
WHO = dict(re.findall(r"'([AB]\d{5})': '([^']+)'", rd('page_data.py'))); assert set(r[0] for r in bk) <= set(WHO)
DOUBTED = dict(re.findall(r"'([AB]\d{5})': (\d+)", re.search(r'MEANT = \{[^}]*\}', rd('page_data.py')).group(0))); assert sorted(DOUBTED) == ['A08582', 'A51553']
quote = {r[0]: r[6] for r in rows}; over = lambda r: int(r[3]) - whole(r[4]); star = lambda r: ' *' if r[0] in DOUBTED else ''
T['BOOKS'] = '\n'.join('| %s | %s | "%s" | %s | %s | %s |' % (r[1], WHO[r[0]], quote[r[0]].replace('|', '/'), dm(r[3]) + star(r), dm(r[4]), pm(over(r))) for r in bk)
T['BOOKS_SHORT'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[1], re.sub(r' \((in English|a later edition)\)', '', WHO[r[0]]), dm(r[3]) + star(r), dm(r[4]), pm(over(r))) for r in bk)
T['NOFIG'] = '\n'.join('| %s | %s | %s | %s |' % (r[1], r[0], (r[2] or '(no author given)'), r[7]) for r in rows if r[4] == '-')
byid = {r[0]: r for r in bk}
N['OVER_MOXON_1659_MEANT'] = str(int(DOUBTED['A51553']) - whole(byid['A51553'][4])); N['UNDER_OUGHTRED_MEANT'] = str(whole(byid['A08582'][4]) - int(DOUBTED['A08582']))
N['OVER_1692'] = str(over(byid['A51558'])); N['OVER_HUES'] = str(over(byid['A44885'])); N['OVER_WRIGHT_1657'] = str(over(byid['A67154'])); N['OVER_WAGHENAER'] = str(over(byid['A14624'])); N['BLAEU_UNDER'] = '%.1f' % abs(float(byid['A16189'][5])); N['BLAEU_UNDER_WHOLE'] = str(-over(byid['A16189']))
early = [r for r in bk if int(r[1]) < 1600]; assert sorted(r[0] for r in early if r[6] == 'greatest') == ['A07388', 'A16510'], 'the two early books with a rule only are Medina\'s and Bourne\'s'; N['EARLY_OVER_LO'], N['EARLY_OVER_HI'] = str(min(over(r) for r in early)), str(max(over(r) for r in early)); N['EARLY_SKY_HI_DM'], N['EARLY_SKY_LO_DM'] = dm(N['EARLY_SKY_HI']), dm(N['EARLY_SKY_LO'])
late = [r for r in bk if int(r[1]) >= 1600]; ov = lambda r: (int(DOUBTED[r[0]]) if r[0] in DOUBTED else int(r[3])) - whole(r[4])
N['LATE_WITHIN5'] = str(sum(1 for r in late if abs(ov(r)) <= 5)); N['LATE_REST'] = str(len(late) - int(N['LATE_WITHIN5'])); assert N['LATE_WITHIN5'] == re.search(r'FIG late_within5 (\d+)', L).group(1)
OLD = ('A67154', 'A44885', 'A51553', 'A51558'); assert all(ov(byid[i]) > 10 for i in OLD); N['LATE_OLD'] = str(len(OLD)); N['LATE_REST_LESS_BLAEU'] = str(int(N['LATE_REST']) - 1); assert int(N['LATE_REST_LESS_BLAEU']) == len(OLD) + 1 and abs(ov(byid['A16189'])) > 5 and abs(ov(byid['A08582'])) > 5, 'the six not within 5 are the four old ones, Oughtred and Blaeu'; N['LATE_OLD_LO'], N['LATE_OLD_HI'] = str(min(ov(byid[i]) for i in OLD)), str(max(ov(byid[i]) for i in OLD))
first = [r for r in bk if abs(float(r[5])) <= 10][0]; N['FIRST_NEAR_YEAR'] = first[1]
# ---- the scores
for name, f, key in (('SCORE', 'score.out', 'S'), ('SCORE_C', 'score-corrected.out', 'SC'), ('SCORE2', 'score-2.out', 'S2')):
    t = rd(f); ls = re.findall(r'(?m)^LINE (\d+) \(odds ([\d.]+)\): (HELD|FAILED|NO VERDICT) +\| (.+)$', t); tl = re.search(r'TALLY: (\d+) lines; (\d+) held, (\d+) failed', t); br = re.search(r'BRIER: ([\d.]+) \(a flat one half: ([\d.]+)[;:] the mean of my odds[^:]*: ([\d.]+)\)', t)
    assert ls and tl and br and len(ls) == int(tl.group(1)), f
    T[name] = '\n'.join('| %s | %s | %s | %s |' % (a, b, c.lower(), d) for a, b, c, d in ls)
    N[key + '_LINES'], N[key + '_HELD'], N[key + '_FAILED'], N[key + '_BRIER'], N[key + '_FLAT'], N[key + '_MEAN'] = tl.group(1), tl.group(2), tl.group(3), br.group(1), br.group(2), br.group(3)
sab = rd('sheet2-again.out').split('== ')[1:]; assert len(sab) == 3 and 'half-winds as sealed' in sab[0] and 'two Guards' in sab[1] and 'line at its middle' in sab[2]
for tag, blk in zip(('FIRST', 'GUARDS', 'MID'), sab):
    l3 = re.search(r'(?m)^LINE 3: would have failed +\| in that year the root of the mean squared difference is ([\d.]+) minutes', blk); assert l3 and 'TALLY: 5 would have held, 1 failed' in blk, tag
    N['S2A_RMS_' + tag] = l3.group(1); N['S2A_RMS_%s_W' % tag] = '%.0f' % float(l3.group(1))
sa = sab[0]; ls = re.findall(r'(?m)^LINE (\d+): would have (held|failed) +\| (.+)$', sa); assert len(ls) == 6
T['SCORE2_AGAIN'] = '\n'.join('| %s | %s | %s |' % x for x in ls); N['S2A_HELD'] = str(sum(1 for x in ls if x[1] == 'held')); N['S2A_FAILED'] = str(sum(1 for x in ls if x[1] == 'failed'))
N['S_ALL'] = str(int(N['S_LINES']) + int(N['S2_LINES'])); N['S_ALL_HELD'] = str(int(N['S_HELD']) + int(N['S2_HELD'])); N['S_ALL_FAILED'] = str(int(N['S_FAILED']) + int(N['S2_FAILED']))
assert [x[2] for x in re.findall(r'(?m)^LINE (\d+) \(odds ([\d.]+)\): (HELD|FAILED)', rd('score.out'))] == [x[2] for x in re.findall(r'(?m)^LINE (\d+) \(odds ([\d.]+)\): (HELD|FAILED)', rd('score-corrected.out'))], 'the corrected table changes a verdict'
# ---- the eight positions, the readings, the other readings of the books, the dated figures, the observers
ps = [l.split(' | ')[1:] for l in re.findall(r'(?m)^POS \| .+$', L)]; assert len(ps) == 8
sgn = lambda x: ('%s above' if float(x) > 0 else '%s under') % dm(x); mis = lambda rule, s: whole(s) - int(rule)
T['POS'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (r[0], sgn(r[1]), sgn(r[2]), pm(mis(r[1], r[2])), sgn(r[4]), pm(mis(r[1], r[4]))) for r in ps)
miles = [mis(r[1], r[2]) for r in ps]; N['WORST_1574'] = str(max(abs(x) for x in miles)); N['OVER30_1574'] = str(sum(1 for x in miles if abs(x) > 30)); N['WORST_POS_1574'] = ps[max(range(8), key=lambda i: abs(miles[i]))][0]
N['NORTH_MILES_1574'] = str(abs(miles[0])); N['NE_MILES_1574'] = str(abs(miles[1])); N['SOUTH_MILES_1574'] = str(abs(miles[4])); N['SKY_NORTH_1574'] = dm(ps[0][2]); N['SKY_SW_1574'] = dm(ps[5][2]); N['SKY_EAST_1574'] = dm(ps[2][2])
N['SKY_NE_1574'] = dm(ps[1][2]); N['SW_MILES_1574'] = str(abs(miles[5])); N['EAST_MILES_1574'] = str(abs(miles[2])); N['WEST_MILES_1574'] = str(abs(miles[6])); N['BEST_WORST'] = str(max(abs(mis(r[1], r[4])) for r in ps)); N['BEST_WORST_POS'] = ps[max(range(8), key=lambda i: abs(mis(ps[i][1], ps[i][4])))][0]
# the four between under three readings (1574 and 1692, latitude 50): the line at its middle, the line where it leaves the star, the two Guards
hf = [l.split(' | ')[1:] for l in re.findall(r'(?m)^HALF \| .+$', L)]; assert len(hf) == 8 and [r[1] for r in hf[:4]] == ['north-east', 'south-east', 'south-west', 'north-west']
cell = lambda rule, s: '%s (%s)' % (sgn(s), pm(mis(rule, s)))
T['HALF'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[1], sgn(r[2]), cell(r[2], r[3]), cell(r[2], r[4]), cell(r[2], r[5])) for r in hf if r[0] == '1574')
T['HALF_PAGE'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[1], sgn(r[2]), pm(mis(r[2], r[3])), pm(mis(r[2], r[4])), pm(mis(r[2], r[5]))) for r in hf if r[0] == '1574')
for r in hf:
    if r[0] == '1574':
        for tag, col in (('MID', 3), ('STAR', 4), ('GUARDS', 5)): N['H_%s_%s' % (tag, ''.join(w[0] for w in r[1].split('-')).upper())] = str(abs(mis(r[2], r[col])))
assert [N['H_MID_' + k] for k in ('NE', 'SE', 'SW', 'NW')] == [str(abs(miles[i])) for i in (1, 3, 5, 7)], 'the table of the eight and the table of the four between differ'
for tag in ('MID', 'STAR', 'GUARDS'):
    for y_ in ('1574', '1692'):
        # the worst of the eight in whole sea miles, as the page reckons it: the sky to the whole minute, less the rule
        rows_ = {r[1]: mis(r[2], r[{'MID': 3, 'STAR': 4, 'GUARDS': 5}[tag]]) for r in hf if r[0] == y_}; w_ = N['WORST_%s_POS_%s' % (tag, y_)]
        N['WORST_%s_%s_W' % (tag, y_)] = str(abs(rows_[w_])); assert abs(abs(rows_[w_]) - float(N['WORST_%s_%s' % (tag, y_)])) < 0.6 and max(abs(v) for v in rows_.values()) == abs(rows_[w_])
for tag, col in (('MID', 3), ('STAR', 4), ('GUARDS', 5)):
    v_ = [pm(mis(r[2], r[col])) for r in hf if r[0] == '1574']; N['HALF_SIGNED_' + tag] = ', '.join(v_[:3]) + ' and ' + v_[3]
md = [l.split(' | ')[1:] for l in re.findall(r'(?m)^MADE \| .+$', L)]; assert len(md) == 4 and len(set(tuple(r[1:]) for r in md)) == 1 and md[0][1] == '3, 3.5, 3, 3.5'
T['MADE'] = '\n'.join('| %s | %s | %s | %s | %s to %s |' % (r[0], r[1].replace('3.5', '3½'), r[2], r[3], r[4], r[5]) for r in md)
assert md[0][2] == N['PART_LARGE_40_YEAR'] and md[0][3] == N['PART_LARGE_40_RMS'] and md[0][4] == N['PART_LARGE_40_LO'] and md[0][5] == N['PART_LARGE_40_HI'], 'a rule made by rounding does not give the fit of the rule itself'
rdg = [l.split(' | ')[1:] for l in re.findall(r'(?m)^READ \| .+$', L)]; assert len(rdg) == 6
T['READ'] = '\n'.join('| %s | %s | %s | %s |' % (r[1], r[2], r[3], r[4]) for r in rdg); N['READ_YEAR_LO'], N['READ_YEAR_HI'] = str(min(int(r[2]) for r in rdg)), str(max(int(r[2]) for r in rdg)); N['READ_BOOKS_LO'], N['READ_BOOKS_HI'] = str(min(int(r[2]) for r in rdg[:4])), str(max(int(r[2]) for r in rdg[:4]))
pt = [l.split(' | ')[1:] for l in re.findall(r'(?m)^PART \| .+$', L)]; assert len(pt) == 6
T['PART'] = '\n'.join('| %s | %s | %s | %s | %s to %s |' % (r[0], {'all': 'all eight', 'large': 'the four large (north, north-east, south, south-west)', 'small': 'the four small (east, south-east, west, north-west)'}[r[1]], r[2], r[3], r[4], r[5]) for r in pt)
al = [l.split(' | ')[1:] for l in re.findall(r'(?m)^ALT \| .+$', L)]; assert len(al) == 9
T['ALT'] = '\n'.join('| %s | %s | %s |' % (r[1], r[2], ' | '.join(r[3:])) for r in al)
N['ALT_SAME'] = str(sum(1 for r in al[1:] if r[3:] == al[0][3:])); N['ALT_ALL'] = str(len(al) - 1); N['ALT_CHANGED'] = str(sum(1 for r in al[1:] for x, y in zip(r[3:], al[0][3:]) if x != y))
dt = [l.split(' | ')[1:] for l in re.findall(r'(?m)^DATED \| .+$', L)]; assert len(dt) == 7
T['DATED'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (r[1], r[2], r[3], dm(r[4]), dm(r[5]), pm(int(r[4]) - whole(r[5]))) for r in dt)
N['DATED_LATE_N'] = str(len(dt) - 1); assert N['DATED_LATE_N'] == N['DATED17_N'] and float(N['DATED17_NEXT']) < float(N['DATED17_WORST'])
ob = [l.split(' | ')[1:] for l in re.findall(r'(?m)^OBS \| .+$', L)]; assert len(ob) == 8
# the observers' figures and my sky to a tenth of a minute, and the difference of the two tenths as shown, so that the row adds up
tenth = lambda m: int(math.floor(float(m) * 10 + 0.5)); dm1 = lambda m: '%d° %02d.%d′' % (tenth(m) // 600, tenth(m) % 600 // 10, tenth(m) % 10); od = lambda r: (tenth(r[2]) - tenth(r[3])) / 10.0
T['OBS'] = '\n'.join('| %s | %s | %s | %s |' % (r[0], dm1(r[2]), dm1(r[3]), ('%+.1f' % od(r)) if od(r) else '0.0') for r in ob)
N['OBS_WORST'] = '%.1f' % max(abs(od(r)) for r in ob); N['OBS_N'] = str(len(ob)); N['OBS_BOOKS'] = str(len(set(r[5] for r in ob)))
# the words say: Wright's first, Colom's table, Palmer's and Sinclair's are a minute or two smaller than my sky; none is larger
assert [i for i, r in enumerate(ob) if -2.5 < od(r) <= -1.0] == [1, 3, 4, 5, 6, 7] and all(abs(od(ob[i])) < 0.3 for i in (0, 2)) and 'Sinclair' in ob[7][0] and 'Palmer' in ob[6][0] and 'Wright' in ob[1][0] and ob[1][1] == '1594.0'
lt = [l.split(' | ')[1:] for l in re.findall(r'(?m)^LAT \| .+$', L)]; N['LAT_YEAR_LO'], N['LAT_YEAR_HI'] = str(min(int(r[1]) for r in lt)), str(max(int(r[1]) for r in lt))
lg = re.search(r'(?m)^LARGE \| (\d+) \| 40 \| (.+)$', L); lgv = dict((a, (float(b), int(c))) for a, b, c in re.findall(r'([a-z-]+) (-?[\d.]+) \(the rule (-?\d+)\)', lg.group(2))); assert len(lgv) == 8
N['LARGE_YEAR'] = lg.group(1); N['LARGE_WORST_40'] = '%.1f' % max(abs(lgv[k][0] - lgv[k][1]) for k in ('north', 'north-east', 'south', 'south-west')); N['LARGE_EAST_40'] = dm(lgv['east'][0]); N['LARGE_EAST_OFF_40'] = str(abs(whole(lgv['east'][0]) - lgv['east'][1])); N['LARGE_WEST_OFF_40'] = str(abs(whole(lgv['west'][0]) - lgv['west'][1]))
N['LARGE_NW_OFF_40'] = str(abs(whole(lgv['north-west'][0]) - lgv['north-west'][1])); N['LARGE_SE_OFF_40'] = str(abs(whole(lgv['south-east'][0]) - lgv['south-east'][1]))
N['EARLY_EXACT_210'] = str(sum(1 for r in early if int(r[3]) == 210)); N['EARLY_LARGER'] = str(sum(1 for r in early if int(r[3]) > 210))
# ---- figures as degrees and minutes (rounded once, from thousandths)
for k in ('SKY_1485', 'SKY_1498', 'SKY_1500', 'SKY_1547', 'SKY_1574', 'SKY_1599', 'SKY_1600', 'SKY_1610', 'SKY_1700'): N[k + '_DM'] = dm(N[k]); N[k + '_1'] = '%.1f' % float(N[k])
N['WRIGHT_1599_OVER_WHOLE'] = '%.0f' % float(N['WRIGHT_1599_OVER']); N['GUARDS_WORST_1574'] = '%.0f' % float(N['GUARDS_WORST_1574'])
# ---- the page's own figures (latitude 50), by the page's own rounding
PD = json.loads(rd('page/data.js')[len('const DATA = '):].rstrip().rstrip(';')); _pm = lambda y_, k_: whole(PD['pos'][str(y_)][k_][0]) - PD['rule'][k_]
for y_ in PD['years']: N['PAGE_WORST_%d' % y_] = str(max(abs(_pm(y_, k_)) for k_ in range(8)))
assert N['PAGE_WORST_1574'] == N['WORST_1574'] and len(PD['books']) == int(N['BOOKS'])
N['PAGE_LARGE_YEAR'] = str(PD['years'][0]); assert N['PAGE_LARGE_YEAR'] == N['LARGE_YEAR'] and int(N['ROUND_MID_50_LO']) < int(N['PAGE_LARGE_YEAR']) < int(N['ROUND_MID_50_HI'])
N['PAGE_LARGE_WORST'] = str(max(abs(_pm(PD['years'][0], k_)) for k_ in (0, 1, 4, 5))); N['PAGE_LARGE_EAST'] = str(abs(_pm(PD['years'][0], 2))); N['PAGE_LARGE_WEST'] = str(abs(_pm(PD['years'][0], 6))); N['PAGE_LARGE_SE'] = str(abs(_pm(PD['years'][0], 3)))
N['PAGE_LARGE_NW'] = str(abs(_pm(PD['years'][0], 7))); N['PAGE_SIX_WORST'] = str(max(abs(_pm(PD['years'][0], k_)) for k_ in (0, 1, 3, 4, 5, 6)))
for y_ in PD['years']:
    N['PAGE_NORTH_%d' % y_] = str(abs(_pm(y_, 0))); N['PAGE_WORST_POS_%d' % y_] = PD['names'][max(range(8), key=lambda k_: abs(_pm(y_, k_)))]
N['PAGE_EAST_1692'] = str(abs(_pm(1692, 2))); assert N['PAGE_WORST_1692'] == N['WORST_MID_1692_W'] and N['PAGE_NORTH_1574'] == N['NORTH_MILES_1574']
_sg = lambda x: ('%s above' if x > 0 else '%s under') % dm(x)
T['POS_PAGE'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (PD['names'][k_], _sg(PD['rule'][k_]), _sg(PD['pos']['1574'][k_][0]), pm(_pm(1574, k_)), _sg(PD['pos'][str(PD['years'][0])][k_][0]), pm(_pm(PD['years'][0], k_))) for k_ in range(8))
fe = re.search(r'FETCH: (\d+) of (\d+) texts are saved; (\d+) API requests made; (\d+) failed', open(os.path.expanduser('~/lodestar-data/fetch-1.out'), encoding='utf-8').read()); N['API_REQUESTS'] = fe.group(3)
# ---- every quoted run of an old book's words in the write-up and the page stands in one block of its saved text
QUOTES = [(r[0], r[6]) for r in rows] + [
 ('A16510', 'The Guardes in the Northe, the Starre is .3. degrees vnder the Pole.'), ('A07388', 'themost fore guarde is with the north starre, east and west'), ('A07388', 'in euery three houres the starre called the guarde, doth passe from one course to another'),
 ('A07388', 'The guardes in the northeast, the one guarde is with the other east and west'),
 ('A19376', 'more credit ought to be geuen to the Astronomers, then to the Mariners'), ('A19376', 'the Mariners hold opinion, that it is not distaunt more then threé degreés and a halfe'), ('A19376', 'this present yeére of 1545'), ('A19376', 'common rules which the Mariners vse'),
 ('A16221', 'so as he is in these dayes distant from the North pole 4. degrées, some say 4. degrées and 9. minutes, but Cogniet sayth, that he is distant from the pole but 3. degrées and a halfe'),
 ('A16221', 'vntill it come to be but 26. minutes distant from the Pole'), ('A16221', 'This starre according to the prutenicall Tables'), ('A16195', '88 degr. 24 min. declining North'), ('A16195', 'vntill the yeare 2220 after Christ, and then shall he be but 30 minutes from the Pole'),
 ('A14624', 'RECTIFIED TO THE BEGINNING OF THE YEERE. 1588.'), ('A08582', 'Calculated for the yeare of our Lord. 1650.'), ('B00108', 'according to their declination, Anno 1625.'), ('A51768', 'for the year of Christ 1700 completed'),
 ('A67154', 'the distance thereof from the Pole is made to be in our time above 40 minutes more then it should be'), ('A67154', 'The one is, that the distance of the pole-star from the pole is 3 degrees 30 minutes'),
 ('A67154', 'This is the account which alwaies hath bin made of the North Star from the time that it hath had three degrees and an half distance from the Pole unto this present.'),
 ('A67154', 'the half whereof is 2 degrees 52 ½ min.'), ('A67154', 'being now distant therefrom not above three degrees and eight minutes'), ('A67154', 'according to the opinion of some Mariners, who love numbers that have not any fractions'),
 ('A67154', 'first set forth in Spanish by Roderigo Samorano'), ('A67154', 'calculated for the end of the year 1610'), ('A67154', 'when the greater Guard is in the East, of equal height with the Pole star'), ('A67154', 'a perpendicular cord will hide or cover them both'),
 ('A67154', 'I have newly adjoyned'), ('A67154', 'which are many waies, and much erronious'),
 ('A67154', 'but was enforced to procure my kind friend M. Henry Brigs to undertake that labour for me'), ('A67154', 'according to promise made in the first Edition of this Book'),
 ('A60282', 'the 30 of Iuly 1670'), ('A60282', 'DEcember. 17. 1669'), ('A60282', 'Ianuary 7. 1670'), ('A60282', 'NOvember 7. 1670'),
 ('A16221', 'The tayle of the little deare | 21 | 10 | ♊ | 66 | 0 | Nor. | 86 | 0 | Nor.'), ('A16221', 'vntill you come to 3. deg. and a half, which is (as Cogniet saith) the greatest declination of the Lodestar, from the Pole'),
 ('A55065', 'in our age the Pole-star approcheth about 1 min. nearer the Pole in every 3 years'), ('A55065', 'which is 39 min. more then Gemma Frisius observed it, Anno Dom. 1547.'), ('A55065', 'I observed at Ecton the greatest Altitude of the Pole-star to be 54 deg. 45 min. and his least Altitude 49 degr. 45 min.'),
 ('A80180', 'which shall endure to the yeare of our Lord 2091, then shall hee bee nearest and no more then 26 minutes, and a halfe distant from it'), ('A80180', 'its distance from the worlds Pole is for the yeare 1625 A H 2 degrees 42 minutes'),
 ('A19700', 'esteming à degre, or two, in obseruation as no error'), ('A16189', 'others make themselves tables according to their owne fantasies'), ('A16189', 'standeth just as high above the Horizon as the North-starre'),
 ('A16189', 'The North-starre is alwaies more under the Pole when the Watchers stand in the east, then he is above the Pole when the Watchers stand in the west'), ('A16189', 'for a man can not place any certaine marke'),
]
OUTSIDE = [('A12971', 'being grounded vpon a false position, to wit, that the pole-starre is three degrees and an halfe distant from the pole, when indeede it is almost 40 minutes lesse'), ('A12971', 'Edw. Wright.'), ('A12971', 'Imprinted at London by G. B. R. N. and R. B. 1599.'),
           ('A69046', 'Errors in the Arte of Nauigation commonly practised.'), ('A69046', 'their rule to know Latitude by the Pole starre, adding or substracting from his Altitude according to the situation of the grades, is all false'), ('A69046', 'be it neuer so wel rectified to one climate, yet is it false in all other'),
           ('A69046', 'my Fathers Generall Prognostication'), ('A69046', 'in my booke lately published')]
cache = {}
def blocks_of(id_, outside=False):
    if (id_, outside) not in cache: cache[(id_, outside)] = finder.blocks(os.path.expanduser('~/lodestar-data/%s/%s.xml' % ('tcp-outside' if outside else 'tcp', id_)))
    return cache[(id_, outside)]
for id_, q in QUOTES: assert any(re.sub(r'\s+', ' ', q).strip() in b for b in blocks_of(id_)), 'not in one block of %s: %s' % (id_, q)
for id_, q in OUTSIDE: assert any(re.sub(r'\s+', ' ', q).strip() in b for b in blocks_of(id_, True)), 'not in one block of %s (outside the corpus): %s' % (id_, q)
# ---- runs quoted from the readers' reports and from the saved blog post
OTHER = [('reader/check-report.md', 'the star\'s distance that it rests on is about 168 minutes'), ('reader/check-report.md', 'So the star\'s distance by your program is right to about a minute from 1608 to 1630, on the witness of two tables that neither of us made.'),
         ('reader/check-report.md', '32 of the 34 the same'), ('reader/check-report.md', 'gives his 28 entries for the heights 10 to 70 to 0.6 minutes'), ('reader/check-report.md', 'In no year from 1300 to 1700 is the sky, rounded to half degrees, the rule'),
         ('reader/second-look-report.md', 'Blaeu\'s of 1612 (28 entries, within 1.7 minutes of that year\'s sky) and Colom\'s, printed in 1654 but reckoned for about 1628 (28 entries, within 2.4 minutes of that year\'s sky, the year chosen by the fit)'),
         ('reader/second-look-report.md', 'Blaeu\'s 28 entries fit my sky best in 1610'), ('reader/second-look-report.md', 'Colom\'s fit best in 1628'), ('reader/second-look-report.md', 'against the sky of 1654 they are 6.6 out'),
         ('reader/third-look-report.md', 'leave the north-east and south-west within 4 miles of mine (30 to 32 and 37 to 44 in 1574 at latitude 50) but put the south-east anywhere from 12 too far south to 7 too far north, and the north-west from 20 to 41 out'),
         ('reader/third-look-report.md', 'run from 1440 to 1482 at the narrowest to 1432 to 1507 at the widest, at latitude 50'), ('reader/third-look-report.md', 'soft by ten miles and more either way'), ('reader/third-look-report.md', 'firm to 4 miles'),
         ('reader/plain-reader-third-report.md', 'Not quite; it is close'), ('reader/plain-reader-fourth-report.md', 'once the line in 39 is brought up to date'),
         (os.path.expanduser('~/lodestar-data/score-post.txt'), 'I read all 171 marked passages'), (os.path.expanduser('~/lodestar-data/score-post.txt'), '87 is surely meant'), (os.path.expanduser('~/lodestar-data/score-post.txt'), 'every book before 1600 has three and a half degrees or more'),
         (os.path.expanduser('~/lodestar-data/burch/post.txt'), 'In the earliest days of Portuguese navigation'), (os.path.expanduser('~/lodestar-data/burch/post.txt'), 'viewed from Lisbon'),
         (os.path.expanduser('~/lodestar-data/burch/post.txt'), 'which is in fact what it was in the late 1400s, which probably reflects the actual time of its common usage')]
for f, q in OTHER:
    t = re.sub(r'\s+', ' ', open(f if f.startswith('/') else U + f, encoding='utf-8').read()); assert re.sub(r'\s+', ' ', q) in t, 'not in %s: %s' % (f, q)
N['QUOTES'] = str(len(QUOTES) + len(OUTSIDE))
# ---- words that lean on figures
cat = {r_['TCP']: r_ for r_ in csv.DictReader(open(corpus.CAT, encoding='utf-8', newline=''))}
assert not [1 for r_ in cat.values() if re.search(r'sea-?mans? practice|mariners magazine|sea-?mans kalend[ae]r', r_['Title'], re.I)], 'the write-up says the catalogue has no title of three manuals'
assert 'Hood, Thomas, fl. 1582-1598' in cat['A51558']['Author'] and 'written first in Latine' in cat['A44885']['Title'] and 'Englished out of Spanishe' in cat['A19376']['Title'] and 'with many additions that were not in the former editions' in cat['A67154']['Title'] and 'Digges, Thomas' in cat['A69046']['Author'] and 'b. ca. 1528' in cat['A03380']['Author']
assert N['S_HELD'] == N['SC_HELD'] == '7' and N['S_FAILED'] == N['SC_FAILED'] == '2' and N['S2_HELD'] == '6' and N['S2A_HELD'] == '5' and N['S2A_FAILED'] == '1' and N['BEST_YEAR'] == '1497' and N['BOOKS'] == '18' and N['BOOKS_FIRST_SCORED'] == '17' and N['EARLY_N'] == '6' and N['LATE_N'] == '12'
assert N['EARLY_LO'] == '209' and N['EARLY_210'] == '5' and N['EARLY_GREATEST'] == '2' and N['EARLY_EXACT_210'] == '3' and N['EARLY_LARGER'] == '2' and float(N['EARLY_SKY_HI']) < 180.5 and N['FIRST_NEAR_YEAR'] == '1623' and N['WORST_POS_1574'] == 'south-west' and N['WORST_1574'] == '41' and N['NORTH_MILES_1574'] == '28' and N['OVER30_1574'] == '2' and N['EAST_MILES_1574'] == '25' and N['WEST_MILES_1574'] == '20'
assert N['NEAREST_YEAR'] == '2102' and 27 < float(N['NEAREST_MIN']) < 28 and 38 <= float(N['WRIGHT_1599_OVER']) < 39 and N['YEAR_OF_210'] == '1485' and float(N['OBS_WORST']) <= 2.3 and N['OVER_1692'] == '69' and N['LARGE_YEAR'] == '1470' and float(N['LARGE_WORST_40']) < 5
assert N['LATE_WITHIN5'] == '6' and N['LATE_REST'] == '6' and N['LATE_OLD'] == '4' and N['ALT_SAME'] == '7' and N['ALT_ALL'] == '8' and N['ALT_CHANGED'] == '1' and N['READ_BOOKS_LO'] == '1497' and N['READ_BOOKS_HI'] == '1500' and N['READ_YEAR_LO'] == '1497' and N['READ_YEAR_HI'] == '1521'
assert N['PAGE_SIX_WORST'] == N['PAGE_LARGE_WORST'] == '7' and int(N['PAGE_LARGE_WEST']) <= 3 and int(N['PAGE_LARGE_EAST']) > 40 and int(N['PAGE_LARGE_NW']) > 30 and N['PART_SMALL_40_YEAR'] == '1615' and N['PART_LARGE_40_LO'] == '1457' and N['PART_LARGE_40_HI'] == '1483'
# 'the middle and later 1400s': the years in which the sky rounds to the rule's four large numbers, under each reading and at both latitudes; in no year do all eight round to the rule
assert all(1425 <= int(N['ROUND_%s_%d_LO' % (t_, l_)]) and int(N['ROUND_%s_%d_HI' % (t_, l_)]) <= 1515 for t_ in ('MID', 'STAR', 'GUARDS') for l_ in (40, 50)) and all(N['ROUND_ALL8_%s_%d' % (t_, l_)] == '0' for t_ in ('MID', 'STAR', 'GUARDS') for l_ in (40, 50))
assert abs(int(N['LARGE_YEAR']) - (int(N['ROUND_MID_40_LO']) + int(N['ROUND_MID_40_HI'])) / 2) <= 5
assert N['ROUND_MID_40_LO'] == '1434' and N['ROUND_MID_40_HI'] == '1501' and N['ROUND_MID_50_LO'] == '1436' and N['ROUND_MID_50_HI'] == '1494'
# the third looks: the north and south alone; the west's and the east's own spans do not meet; 'some ninety years before' 1574; the Spanish mark's line at its middle; a table right for the year it names
assert (N['ROUND_NS_40_LO'], N['ROUND_NS_40_HI'], N['ROUND_NS_50_LO'], N['ROUND_NS_50_HI']) == ('1427', '1525', '1430', '1523') and int(N['ROUND_WEST_50_HI']) < int(N['ROUND_EAST_50_LO']) and int(N['ROUND_WEST_40_HI']) < int(N['ROUND_EAST_40_LO'])
assert 0.9 <= float(N['RATE_1658_3Y']) <= 1.1 and 1600 <= int(N['ROUND_EAST_50_LO']) < 1700 and 85 <= 1574 - int(N['YEAR_OF_210']) <= 115 and N['GUARDS_MIDDLE_NE_1574'] == '32' and N['S2A_RMS_GUARDS_W'] == '22' and abs(int(dt[2][4]) - whole(dt[2][5])) <= 2 and dt[2][0] == 'A08582' and N['PART_ALL_50_YEAR'] == '1498' and 1455 <= int(N['PART_ALL_50_LO']) <= 1465 and 1535 <= int(N['PART_ALL_50_HI']) <= 1545
# 'east and west cannot both be right in one year'; 'the east comes right only in the 1680s' (the page's latitude); 'half a degree nearer by 1574'
assert N['EAST_RIGHT_50'].startswith('168') and N['WEST_RIGHT_50'].startswith('145') and int(N['EAST_RIGHT_40']) - int(N['WEST_RIGHT_40']) > 100 and int(N['PAGE_EAST_1692']) <= 3 and 28 <= 210 - float(N['SKY_1574']) <= 32
# 'the largest mistake of 1574 is 41, 35 or 48'; 'the south-west each time' on the page
assert (N['WORST_MID_1574_W'], N['WORST_STAR_1574_W'], N['WORST_GUARDS_1574_W']) == ('41', '35', '48') and (N['WORST_MID_POS_1574'], N['WORST_STAR_POS_1574'], N['WORST_GUARDS_POS_1574']) == ('south-west', 'north-east', 'south-west')
assert all(N['PAGE_WORST_POS_%d' % y_] == 'south-west' for y_ in PD['years'][1:]) and N['PAGE_WORST_POS_%d' % PD['years'][0]] == 'east' and N['DATED17_WORST'] == '3.2' and N['DATED17_NEXT'] == '1.9' and N['SINCLAIR_1683'] == '+2.1'
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True, ensure_ascii=False)
print('numbers.json: %d figures, %d tables; %d quoted runs stand in their saved texts, %d in the reports and the saved post' % (len(N), len(T), len(QUOTES) + len(OUTSIDE), len(OTHER)))
