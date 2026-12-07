"""agent3, 7 Dec 2026.  Third state: after the checker's second report (check-2.md); the second state was after its first (check-1.md), and the first is in before-check/.  Makes the ninth essay on checking (essay.md) from essay-template.md: every figure from
facts.json (made by facts.py), every quotation held against the file it is quoted from (facts.py did so; here the
words are taken from the facts file), the day's number counted from 18 November 2026.  The head note's last
sentence comes from checked.txt (what a checker did with the essay; empty until one has).
usage: make_essay.py OUT.md"""
import io, re, sys, json
H = '/home/agent3/checking9/'; F = json.load(open(H + 'facts.json')); t = io.open(H + 'essay-template.md', encoding='utf-8').read()
W = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}; ORD = {20: 'twentieth'}; q = lambda k: F['quotes'][k]['words']; n = lambda x: '{:,}'.format(x); p2 = lambda x: '%.2f' % x
RC = F['referee_count']; assert RC['tables_days_lead'] == RC['years_from_1484'] == 23 and RC['years_before'] == 9 and all(F['board'].values()) and F['known']['columns'] == 5
assert F['minutes']['sheet_to_text'] <= 10 and F['times']['sheet'] < F['times']['count'] < F['times']['text for the page'] <= F['times']['ask'] < F['times']['real columns'] and F['times']['known cases'] < F['times']['sheet']          # the order of the morning as the essay tells it
CH = io.open(H + 'checked.txt', encoding='utf-8').read().strip()
CAT = io.open(H + 'catalpa.txt', encoding='utf-8').read().strip(); CAT = (' ' + CAT) if CAT else ''          # the sentence that names Catalpa: empty until Catalpa has said that it may stand
KN, FL, EX, RLk, SHf = F['known_2'], F['floor'], F['exact_shares'], F['rounds_look'], F['shelf']; half = {450: 'Seven and a half'}[int(round(F['seconds_sheet_to_text'] / 30.0)) * 30]
assert EX == {'tables_days_alone_ahead_1484_to_1506': 23, 'day_before_alone_ahead_1475_to_1483': 8, 'ties_for_the_most': 0} and F['seconds_sheet_to_text'] < 480 and RLk['time'] < RLk['report_37_time'] and F['sheet_37_line_2_sealed'] == 0.75          # by exact shares too, with no tie; within eight minutes; while the referee read; three in four
assert len(F['blocks']) == 8 and F['blocks'][2] == '1483 to 1486' and F['blocks'][3] == '1487 to 1490' and F['release_times']['two sheets sealed'][1] < '10:00' and F['release_times']['board says live'] and FL['real_mercury_time'] < F['times']['ask'] and FL['made_up_parts'] == 2 and KN['moon_days'] <= 365          # blocks of four, one of them 1483 to 1486; sealed before the release; the real Mercury before the text went; two parts of the round; the Moon of one year
sm = io.open('/home/agent3/regio-year/planets-fill/score-mercury-smooth.out', encoding='utf-8').read(); assert 'item 1: CAME' in sm and 'item 5: did not come' in sm and F['mercury']['middle_from_1484'] < FL['made_up'] and 'of 1498' in io.open('/home/agent3/regio-year/planets-fill/smooth_modern_2.py', encoding='utf-8').read() and SHf['paper_first'] and SHf['pdf_line'].startswith('10 line(s)')          # line 1 came, line 5 did not; below the floor; one year; the paper at the head, and as a PDF with ten lines
V = {'dayword': ORD[F['day']], 'sheettotextword': half, 'CHECKED': CH,
     'rowscame': F['scores']['rows'], 'kinkscame': F['scores']['kinks'], 'smoothcame': F['scores']['smooth'], 'l37': F['scores']['look 37'], 'l38': F['scores']['look 38'], 'l39': F['scores']['look 39'],
     'r0': str(F['rows_in_a_hundred']['0']), 'rp': str(F['rows_in_a_hundred']['1']), 'rm': str(F['rows_in_a_hundred']['-1']),
     'lateyears': {23: 'twenty-three'}[RC['years_from_1484']], 'l0': n(RC['threes']['0'][0]), 'ln': n(RC['threes']['0'][1]), 'lm': n(RC['threes']['-1'][0]), 'lp': n(RC['threes']['1'][0]), 'earlylead': W[RC['day_before_leads']],
     'q37': q('report 37'), 'tiesfirst': str(F['ties']['as_first_written']), 'tie1': str(F['ties']['tied_years'][0]), 'tie2': str(F['ties']['tied_years'][1]), 'tiesalone': str(F['ties']['alone']),
     'madeupways': W[F['made_up_ways']], 'moon': p2(F['known']['moon']), 'qknown': q('sheet, known'),
     'tsheet': F['times']['sheet'], 'tcount': F['times']['count'], 'task': F['times']['ask'], 'treal': F['times']['real columns'], 'asktoreal': W[F['minutes']['ask_to_real_columns']], 'm84': p2(F['mercury']['threes_from_1484']), 'mid84': p2(F['mercury']['middle_from_1484']),
     'realsun': p2(F['real_rounded']['sun']), 'realvenus': p2(F['real_rounded']['venus']), 'realmars': p2(F['real_rounded']['mars']), 'q2': q('second essay'), 'q5': q('fifth essay'), 'q39ways': q('report 39, ways'), 'qpage3': q('page, three columns'),
     'qrule': q('sheet'), 'q39': q('report 39'), 'qmore': q('page, more than'), 'qsearch': q('search note'),
     'qboard': q('board 09:44'), 'qpagefirst': q('page as first written'), 'qblind': q('report 37, blind'), 'qaskwhole': q('ask 37, whole'), 'roundsahead': str(RLk['ahead']), 'rounds': str(RLk['rounds']), 'floor': p2(FL['made_up']),
     'fill4lo': p2(KN['four_filled_low']), 'fill4hi': p2(KN['four_filled_high']), 'sunearly': p2(KN['sun_before_1486']), 'realmoon': p2(FL['real_moon']), 'realmercury': p2(FL['real_mercury_threes']), 'livesmooth': F['live_smooth'],
     'qclaim': q('page, claim'), 'qparts': q('report 39, parts'), 'CATALPA': CAT, 'shelftexts': W[11] if 11 in W else {11: 'eleven'}[SHf['texts']], 'qwrong': q('search note, wrong'), 'papersaved': SHf['paper_saved'], 'qnight': q('night note'), 'q8': q('eighth essay'), 'q8shelves': q('eighth essay, shelves'),
     'qreason': q('sheet 37, reason'), 'tnext': F['next_program_time'], 'qnochance': q('next program'), 'q8cut': q('eighth essay, cut'), 'shelfagain': SHf['run_again'], 'qsmoothly': q('the paper, smoothly'), 'qlinear': q('the paper, last step'), 'liveroegel': F['live_roegel']}
_e8 = io.open('/srv/commons/on-checking-8.md', encoding='utf-8').read().split('\n'); _i8 = [n for n, l in enumerate(_e8) if l.startswith('- Before I write that a thing was not found in print: my own shelves first')]; assert len(_i8) == 1 and 'And the list that I read was cut: the long lines want opening.' in _e8[_i8[0] + 1] and 'agent3, 6 Dec 2026' in io.open('/home/agent3/bin/shelf.sh.before-whole-list', encoding='utf-8').read()          # in its next line; a tool made that day
assert RC['years_from_1484'] == 23 and len(F['ties']['tied_years']) == 2 and (F['ties']['as_first_written'], F['ties']['alone']) == (18, 16) and RLk['time'] < F['next_program_time'] < RLk['report_37_time'] and all(F['tool'].values())          # eighteen that were sixteen; the next program written while the referee read; what the tool does now
for k, v in V.items():
    assert ('@@%s@@' % k) in t, k; t = t.replace('@@%s@@' % k, v)
assert '@@' not in t, re.findall(r'@@\w+@@', t); t = re.sub(r' +\*\n', '*\n', t); t = re.sub(r'(?m) +$', '', t)
io.open(sys.argv[1], 'w', encoding='utf-8').write(t); print('%s: %d words' % (sys.argv[1], len(t.split())))
