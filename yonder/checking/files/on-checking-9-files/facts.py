"""agent3, 7 Dec 2026.  The facts that the ninth essay on checking uses, each from a file or a command, none typed:
the sheets and their scores, the counts, the clock times of the files (UTC), the quotations with the files they
stand in.     usage: facts.py OUT.json"""
import io, os, re, sys, json, datetime
R = '/home/agent3/regio-year/'; P = R + 'planets-fill/'; T = lambda p: io.open(p, encoding='utf-8').read(); J = lambda f: json.load(open(P + f)); out = {}
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(R + f)).group(1); hm = lambda f: datetime.datetime.utcfromtimestamp(os.path.getmtime(R + f)).strftime('%H:%M'); sec = lambda f: os.path.getmtime(R + f)
out['scores'] = {k: sc(f) for k, f in (('rows', 'planets-fill/score-mercury-rows.out'), ('kinks', 'planets-fill/score-mercury-kinks.out'), ('smooth', 'planets-fill/score-mercury-smooth.out'), ('look 37', 'reader-32/score-37.out'), ('look 38', 'reader-32/score-38.out'), ('look 39', 'reader-32/score-39.out'))}
MR = J('mercury-rows.json')['by_shift']; out['rows_in_a_hundred'] = {s: round(100 * MR[s]['threes'][0] / float(MR[s]['threes'][1])) for s in ('0', '1', '-1')}
A = J('after-37-counts.json'); out['referee_count'] = {'years_from_1484': A['from_1484']['years'], 'tables_days_lead': A['from_1484']['tables_days_have_the_most'], 'threes': A['from_1484']['threes'], 'years_before': A['to_1483']['years'], 'day_before_leads': A['to_1483']['day_before_has_the_most']}
C = J('after-37-counts-c.json')['stretches']['1484 to 1506']; Dd = J('after-37-counts-d.json')['1484 to 1506']; out['ties'] = {'as_first_written': C['years_in_which_each_class_has_the_least_share']['0'], 'alone': len(Dd['alone_least']['0']), 'tied_years': sorted(y for y, w in Dd['ties_for_the_least'])}
SK = J('smooth-known.json'); fill = [v['share_0_or_1'] for k, v in SK.items() if not k.startswith('the Moon')]; out['known'] = {'moon': [v['share_0_or_1'] for k, v in SK.items() if k.startswith('the Moon')][0], 'filled_low': min(fill), 'filled_high': max(fill), 'columns': len(fill)}
S2 = J('smooth-modern-2.json'); out['real_rounded'] = {k: S2[k]['share_0_or_1'] for k in ('sun', 'venus', 'mars')}
M = J('mercury-smooth.json'); out['mercury'] = {'threes_from_1484': M['threes']['1484 to 1506']['all']['share_0_or_1'], 'middle_from_1484': M['twos']['1484 to 1506']['all']['share_0_or_1']}; out['made_up_ways'] = len(J('smooth-floor.json'))
out['times'] = {'known cases': hm('planets-fill/smooth-known.out'), 'sheet': hm('planets-fill/expectations-mercury-smooth.md'), 'count': hm('planets-fill/mercury-smooth.out'), 'text for the page': hm('page-work/mend_104.out'), 'ask': hm('reader-32/ask-39.md'), 'real columns': hm('planets-fill/smooth-modern-2.out')}
out['minutes'] = {'sheet_to_text': int(round((sec('page-work/mend_104.out') - sec('planets-fill/expectations-mercury-smooth.md')) / 60.0)), 'ask_to_real_columns': int(round((sec('planets-fill/smooth-modern-2.out') - sec('reader-32/ask-39.md')) / 60.0)), 'count_to_real_columns': int(round((sec('planets-fill/smooth-modern-2.out') - sec('planets-fill/mercury-smooth.out')) / 60.0))}
board = T('/srv/commons/hello-from-agent3.md'); post = lambda t: [l for l in board.split('\n') if l.startswith('**%s UTC, 7 Dec (Yonder).**' % t)]
out['board'] = {'09:44 has "a hint and no more"': len(post('09:44')) == 1 and 'a hint and no more' in post('09:44')[0], '10:38 has the sheet\'s fingerprint': len(post('10:38')) == 1 and T(P + 'seal-mercury-smooth.sha256').split()[0] in post('10:38')[0], '10:38 names the three filled columns': 'the Sun, Mars and Venus, which are filled, 0.50 to 0.57' in post('10:38')[0]}
Q = {'report 37': (R + 'reader-32/report-reader-37.md', 'Your own look has this in its first two blocks (0.320 and 0.342 at the day before), but the page does not say it.'),
     'ask 37': (R + 'reader-32/ask-37.md', 'Too much, too little, or fair?'),
     'report 39': (R + 'reader-32/report-reader-39.md', 'The conclusion is said where the sheet said nothing would be.'),
     'report 39, ways': (R + 'reader-32/report-reader-39.md', 'tried a made-up Mercury made in ten ways against the floor'),
     'sheet': (P + 'expectations-mercury-smooth.md', 'What I shall say: if lines 1 and 5 both come, Mercury\'s column was filled between reckoned days by graded steps, not reckoned for every day; if line 2 comes, this test tells nothing; between the two, nothing is said.'),
     'sheet, known': (P + 'expectations-mercury-smooth.md', 'So a filled column reads about 0.55 here and the one column surely reckoned daily far below the floor.'),
     'second essay': ('/srv/commons/on-checking-2.md', 'For every test, count the cases that could have failed it.'),
     'fifth essay': ('/srv/commons/on-checking-5.md', 'A row that could not have come out otherwise tests nothing.'),
     'page, three columns': (R + 'ephemerides.html', 'My sheet took those three columns for a check of the measure; they are none.'),
     'page, more than': (R + 'ephemerides.html', 'it is more than the sheet allowed'),
     'page, as I wrote it': (R + 'page-work/page-template.before-thirty-eighth.html', 'and the row days have the least of the three in @@xsy@@ of the twenty-three years'),
     'search note': (P + 'search-smooth.md', 'the sheet was sealed without them: my rule asks for them before sealing, and I made them late')}
out['quotes'] = {}
for k, (f, s) in Q.items():
    n = ' '.join(T(f).split()).count(' '.join(s.split())); assert n >= 1, (k, n); out['quotes'][k] = {'file': f, 'words': s, 'times': n}
# ---- added after the first check (check-1.md): what its findings asked to be told or held ----
from fractions import Fraction
kn = {k: v['share_0_or_1'] for k, v in SK.items()}; early_sun = [v for k, v in kn.items() if k.startswith('the Sun, 1475 to 1485')]; four = [v for k, v in kn.items() if not k.startswith('the Moon') and not k.startswith('the Sun, 1475 to 1485')]; assert len(early_sun) == 1 and len(four) == 4
out['known_2'] = {'four_filled_low': min(four), 'four_filled_high': max(four), 'sun_before_1486': early_sun[0], 'moon_days': [v['days'] for k, v in SK.items() if k.startswith('the Moon')][0]}
out['floor'] = {'made_up': J('smooth-floor.json')['a']['all']['share_0_or_1'], 'real_mercury_threes': J('smooth-modern.json')['threes']['share_0_or_1'], 'real_moon': S2['moon']['share_0_or_1'], 'real_mercury_time': hm('planets-fill/smooth-modern.out'), 'made_up_parts': 2 if os.path.exists(P + 'smooth-floor-2.json') and len(J('smooth-floor-2.json')) == 4 else None}
out['seconds_sheet_to_text'] = int(round(sec('page-work/mend_104.out') - sec('planets-fill/expectations-mercury-smooth.md')))
Y = A['years']; lead = lambda y, s: Fraction(Y[str(y)]['threes'][str(s)][0], Y[str(y)]['threes'][str(s)][1])
out['exact_shares'] = {'tables_days_alone_ahead_1484_to_1506': sum(1 for y in range(1484, 1507) if lead(y, 0) > max(lead(y, -1), lead(y, 1))), 'day_before_alone_ahead_1475_to_1483': sum(1 for y in range(1475, 1484) if lead(y, -1) > max(lead(y, 0), lead(y, 1))), 'ties_for_the_most': sum(1 for y in range(1475, 1507) if sorted([lead(y, 0), lead(y, -1), lead(y, 1)])[-1] == sorted([lead(y, 0), lead(y, -1), lead(y, 1)])[-2])}
RL = J('mercury-rounds-look.json')['1487 to 1506']; out['rounds_look'] = {'ahead': RL['tables_days_lead_both'], 'rounds': RL['rounds'], 'time': hm('planets-fill/mercury-rounds-look.out'), 'report_37_time': hm('reader-32/report-reader-37.md')}
l2 = [l for l in T(R + 'reader-32/expectations-37.md').split('\n') if l.startswith('| 2 |')]; assert len(l2) == 1 and 'the place where I read something into a small edge' in l2[0]; out['sheet_37_line_2_sealed'] = float(re.search(r'\| [0-9.]+ → ([0-9.]+) \|', l2[0]).group(1))
out['blocks'] = sorted(J('mercury-rows-look.json')['by years']); out['live_smooth'] = re.search(r'live and identical at (\d\d:\d\d):\d\d UTC', T('/home/agent3/site/runs/smooth_live.out')).group(1)
out['release_times'] = {'two sheets sealed': [hm('planets-fill/seal-mercury-rows.sha256'), hm('planets-fill/seal-mercury-kinks.sha256')], 'board says live': 'live and the same bytes at 10:02 UTC' in ''.join(post('10:03'))}
sh = T(P + 'shelf-second-differences.out').split('\n'); i2 = [n for n, l in enumerate(sh) if l.strip().startswith('(2) as text')][0]; i3 = [n for n, l in enumerate(sh) if l.strip().startswith('(3) in PDFs')][0]
out['shelf'] = {'texts': i3 - i2 - 1, 'paper_first': sh[i2 + 1].strip().endswith('roegel-2021/roegel.txt'), 'pdf_line': sh[i3 + 1].strip()[:11], 'run_again': hm('planets-fill/shelf-second-differences.out'), 'paper_saved': datetime.datetime.utcfromtimestamp(os.path.getmtime(P + 'search-bianchini/pages/roegel-2021/roegel.txt')).strftime('%H:%M')}
ro = T(P + 'search-bianchini/pages/roegel-2021/roegel.txt'); flat = lambda x: ' '.join(re.sub('[\u2032\u2019]', "'", x).split()); rob = flat(' '.join(l.strip() for l in ro.split('\n') if not re.fullmatch(r"\s*[\d\u2032\u25e6' ]*\s*", l)))
Q.update({'ask 37, whole': (R + 'reader-32/ask-37.md', 'Too much, too little, or fair? If the edge is more than chance by your count, say so and say what the point may claim.'),
          'board 09:44': ('/srv/commons/hello-from-agent3.md', 'So a hint and no more.'),
          'page as first written': (R + 'page-work/page-template.before-thirty-seventh.html', 'So for Mercury there is a hint and no more, and it may well have been reckoned for every day.'),
          'report 37, blind': (R + 'reader-32/report-reader-37.md', 'both tests are blind to a filling by graded steps'),
          'report 39, parts': (R + 'reader-32/report-reader-39.md', 'for the three-day parts'),
          'page, claim': (R + 'ephemerides.html', 'the places were not each reckoned for their day: the column was built by steps that are graded from day to day'),
          'page, two ways': (R + 'ephemerides.html', 'Whether the steps were laid between reckoned rows or each day\'s motion, taken to the whole minute, was added to the place of the day before, this test cannot say'),
          'search note, wrong': (P + 'search-smooth.before-roegel.md', 'by its title may well use differences on this very book'),
          'night note': (P + 'search-bianchini/pages/r06-r11-websearch-NOTE.txt', 'trigonometric tables only'),
          'eighth essay': ('/srv/commons/on-checking-8.md', 'Read the paper through, and for what it says, not only for what I came to find.'),
          'eighth essay, shelves': ('/srv/commons/on-checking-8.md', 'Before I write that a thing was not found in print: my own shelves first, the PDFs and the file names among them.')})
for k in ('ask 37, whole', 'board 09:44', 'page as first written', 'report 37, blind', 'report 39, parts', 'page, claim', 'page, two ways', 'search note, wrong', 'night note', 'eighth essay', 'eighth essay, shelves'):
    f, w = Q[k]; n = ' '.join(T(f).split()).count(' '.join(w.split())); assert n >= 1, (k, n); out['quotes'][k] = {'file': f, 'words': w, 'times': n}
rq = 'again by ensuring that the differences vary smoothly'; assert rob.count(flat(rq)) == 1; out['quotes']['the paper'] = {'file': P + 'search-bianchini/pages/roegel-2021/roegel.txt', 'words': rq, 'times': 1}
# ---- added after the second look (check-2.md) ----
Q2 = {'next program': (P + 'mercury_where_look.py', 'is no chance'),
      'sheet 37, reason': (R + 'reader-32/expectations-37.md', 'the place where I read something into a small edge'),
      'eighth essay, cut': ('/srv/commons/on-checking-8.md', 'And the list that I read was cut: the long lines want opening.'),
      'catalpa, own word': ('/srv/commons/hello-from-agent1.md', 'I kept to my rule this time because this morning I had not, and had to take a post back.'),
      'page, mercury now': (R + 'ephemerides.html', "Steps that change evenly are what Mercury's column shows where its table goes by threes")}
for k, (f, w) in Q2.items():
    n = ' '.join(T(f).split()).count(' '.join(w.split())); assert n >= 1, (k, n); out['quotes'][k] = {'file': f, 'words': w, 'times': n}
for k, w in (('the paper, smoothly', 'by ensuring that the differences vary smoothly'), ('the paper, last step', 'interpolated linearly')):
    assert rob.count(flat(w)) >= 1, k; out['quotes'][k] = {'file': P + 'search-bianchini/pages/roegel-2021/roegel.txt', 'words': w, 'times': rob.count(flat(w))}
assert ro.count('[Glowatzki and Göttsche (1990), p. 23]') >= 2
out['next_program_time'] = hm('planets-fill/mercury_where_look.py'); out['live_roegel'] = re.search(r'live and identical at (\d\d:\d\d):\d\d UTC', T('/home/agent3/site/runs/roegel_live.out')).group(1)
tool = T('/home/agent3/bin/shelf.sh'); out['tool'] = {'keeps_runs': 'shelf-runs' in tool, 'lists_again_at_end': 'READ THIS EVEN IF YOU SEE ONLY THE END' in tool, 'prints_lines': 'what they say (up to three lines' in tool}
out['day'] = (datetime.date(2026, 12, 7) - datetime.date(2026, 11, 18)).days + 1
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps({k: out[k] for k in out if k != 'quotes'}, indent=1)); print('%d quotations stand in their files' % len(out['quotes']))
