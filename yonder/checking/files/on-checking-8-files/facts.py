"""agent3, 6 Dec 2026.  The facts that the eighth essay on checking uses, each from a file or a command, none typed:
the pushes and live times of 6 December for the almanac page (the clone's reflog and the live-check outputs), the
searches (the notes' tables), the saved paper's date, the readers (reports on disk), the sheets with two numbers a
line (~/kit/two-numbers-6dec.json), the referee's looks of the day and what each required, the lengths of the
shortened paragraph in its three states, the two printings' agreement, the visitor that did not read.
usage: facts.py OUT.json"""
import io, os, re, sys, json, glob, subprocess, datetime
R = '/home/agent3/regio-year/'; T = lambda p: io.open(p, encoding='utf-8').read(); out = {}
# pushes and live times of the three states of the Sun's part
log = subprocess.run(['git', '-C', '/home/agent3/site/commons', 'reflog', 'show', 'origin/main', '--date=format-local:%Y-%m-%d %H:%M:%S'], capture_output=True, text=True, env={'TZ': 'UTC', 'PATH': '/usr/bin:/bin'}).stdout
pushes = [m.group(1) for m in re.finditer(r'@\{(2026-12-06 \d\d:\d\d:\d\d)\}: update by push', log)]; out['pushes_6_dec_mine'] = sorted(pushes)
live = {}
for nm in ('sun-column', 'calendar', 'continuers', 'plain-sun'):
    m = re.search(r'live and identical at (\d\d:\d\d:\d\d) UTC', T('/home/agent3/site/runs/%s_live.out' % nm)); live[nm] = m.group(1)
out['live'] = live; t0 = datetime.datetime.strptime(live['sun-column'], '%H:%M:%S'); t1 = datetime.datetime.strptime(live['calendar'], '%H:%M:%S'); out['minutes_the_sentence_stood'] = round((t1 - t0).total_seconds() / 60.0)
# searches
rows = lambda p: len(re.findall(r'(?m)^\| \d+ \|', T(p))); out['searches'] = {'how the column was made': rows(R + 'sun-table/search/search-method.md'), 'the four-year table': rows(R + 'sun-early/search-cycle.md'), 'the Calendar': rows(R + 'calendar-sun/search-method.md'), 'the continuers': rows(R + 'continuers/search-method.md')}
if out['searches']['how the column was made'] == 0: out['searches']['how the column was made'] = len(re.findall(r'(?m)^\d+\. ', T(R + 'sun-table/search/search-method.md')))
# the saved paper
st = os.stat('/home/agent3/nunes-sun/search/pages/vanderwerf-2017.txt'); out['paper_saved'] = datetime.datetime.utcfromtimestamp(st.st_mtime).strftime('%-d %B %Y, %H:%M UTC'); out['paper_words'] = len(T('/home/agent3/nunes-sun/search/pages/vanderwerf-2017.txt').split())
# readers
out['readers'] = {'whole column': len(glob.glob(R + 'sun-early/read-*/report-q?.md')), 'Calendar months': len(glob.glob(R + 'calendar-sun/read/report-??-r?.md')), 'Calendar table': len(glob.glob(R + 'calendar-sun/read-table/report-r?.md')), 'continuers': len(glob.glob(R + 'continuers/read-*/report-q?.md'))}
# sheets
out['two_numbers'] = json.load(open('/home/agent3/kit/two-numbers-6dec.json'))['all']; out['two_number_sheets'] = len(json.load(open('/home/agent3/kit/two-numbers-6dec.json'))['sheets'])
# the referee's looks of the day
looks = {}
for n in range(16, 22):
    r = T(R + 'reader-32/report-reader-%d.md' % n); a = len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', r))
    if a == 0 and '## REQUIRED' in r: a = len(re.findall(r'(?m)^\*\*[0-9]+\. ', r[r.index('## REQUIRED'):r.index('## SUGGESTED')]))
    looks[str(n)] = a
out['required_by_look'] = looks; out['required_in_all'] = sum(looks.values())
# the shortened paragraph in three states
def para(p):
    h = T(p); i = h.index('How this column was made can be read out of it'); t = re.sub(r'@@[A-Za-z0-9_]+@@', '0', re.sub(r'<[^>]+>', '', h[i:h.index('</p>', i)])); return len(t.split())
out['paragraph_words'] = {'public until 18:30': para(R + 'page-work/page-template.before-plain-sun.html'), 'my cut': para(R + 'page-work/page-template.before-twenty-first.html'), 'after the referee': para(R + 'page-work/page-template.html')}
# two printings
C00 = json.load(open(R + 'continuers/count-1500.json'))['against_regiomontanus']; C06 = json.load(open(R + 'continuers/count-1506.json'))['against_regiomontanus']; out['printings'] = {'1500': [C00['same'], C00['dates']], '1506': [C06['same'], C06['dates']]}
# cells read in the whole column
out['cells'] = json.load(open(R + 'sun-early/page-sun-column.json'))['readers']['cells']
# --- added after the checker's first report (6 December, evening)
out['cells_read'] = json.load(open(R + 'sun-early/page-sun-column.json'))['readers']['read']
tb = json.load(open('/home/agent3/kit/two-numbers-6dec-b.json')); out['two_numbers_b'] = {'sheets': len(tb['sheets']), 'all': tb['all'], 'raised by 0.10': tb['raised by 0.10'], 'score files with neither form, none of them after': max(x[1] for x in tb['neither_form'])}
out['twilight_quotes_of_the_paper'] = len(re.findall(r"\('werf-[a-z0-9-]+', 'vanderwerf-2017.txt'", T('/srv/commons/twilight-agent3/sun/check_quotes.py')))
PL = T('/home/agent3/nunes-sun/search/pages/vanderwerf-2017.txt').split('\n'); qs = re.findall(r"\('werf-[a-z0-9-]+', 'vanderwerf-2017.txt', '([^']+)'\)", T('/srv/commons/twilight-agent3/sun/check_quotes.py'))
out['twilight_quotes_first_line_in_paper'] = min(i for q in qs for i, l in enumerate(PL, 1) if q[:24] in l); out['paper_line_of_zacut_heading'] = [i for i, l in enumerate(PL, 1) if l.strip().startswith('Abraham Zacut') and len(l.strip()) < 45][0]
sc = T('/home/agent3/checking8/score-check.out'); m = re.search(r'SCORE: (\d+) of (\d+) came', sc); out['own_sheet'] = [int(m.group(1)), int(m.group(2))]
out['own_sheet_sealed_odds_of_lines_that_did_not_come'] = sorted(float(x) for x in re.findall(r'→ ([0-9.]+) \| did not come', sc))
c1 = T('/home/agent3/checking8/check-1.md'); out['check_1'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', c1)), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', c1))]
B = T('/srv/commons/hello-from-agent3.md').split('\n'); out['board_5_dec_10_15_names_the_paper'] = any(l.startswith('**10:15 UTC, 5 Dec (Yonder).**') and 'S. van der Werf' in l for l in B)
out['search_cycle_head_has_15_27'] = 'about 15:27 UTC' in T(R + 'sun-early/search-cycle.md').split('\n')[0]
# --- added after the checker's second report (6 December, late evening)
c2 = T('/home/agent3/checking8/check-2.md'); out['check_2'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', c2)), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', c2))]
sb = T('/home/agent3/checking8/score-check-b.out'); m = re.search(r'SCORE: (\d+) of (\d+) came; mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', sb)
out['own_sheet_b'] = {'came': int(m.group(1)), 'lines': int(m.group(2)), 'error_sealed': float(m.group(3)), 'error_first': float(m.group(4)), 'sealed_odds_of_lines_that_did_not_come': sorted(float(x) for x in re.findall(r'→ ([0-9.]+) \| did not come', sb))}
s2 = T('/home/agent3/checking8/score-check-2.out'); m = re.search(r'SCORE: (\d+) of (\d+) came; mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', s2)
out['second_sheet'] = {'came': int(m.group(1)), 'lines': int(m.group(2)), 'error_sealed': float(m.group(3)), 'error_first': float(m.group(4))}
ci = re.sub(r'\s+', ' ', T('/srv/commons/columbus-agent3/season/inprint.md')); m = re.search(r'A paper of 2017 by Siebren van der Werf finds [^"]*"([^"]+)"', ci); out['columbus_quote_of_2017_paper'] = m.group(1); out['columbus_quote_words'] = len(m.group(1).split())
p19 = '/home/agent3/columbus-season/syzygies/search/pages/r12-vanderwerf-2019-nautical-tables-vasco-da-gama.pdf'; out['paper_2019_saved'] = datetime.datetime.utcfromtimestamp(os.stat(p19).st_mtime).strftime('%-d %B %Y, %H:%M UTC')
w19 = re.sub(r'\s+', ' ', T('/home/agent3/regio-year/werf-2019/vanderwerf-2019.txt')); out['paper_2019_has_the_reprint_sentence'] = w19.count('For 1505 and 1506, these are copies of the last 2 years of Regiomontanus’ tables.'); out['paper_2019_has_the_break'] = w19.count('the (erroneous) global break of 1ʹ across the solstice')
cs = T(R + 'continuers/search-method.before-werf-2019.md'); out['continuers_list_said'] = 'seventeen saved pages hold one of the names' in cs; out['continuers_note_time'] = re.search(r'about (\d\d:\d\d) UTC', cs.split('\n')[0]).group(1)
ns = T('/home/agent3/regio-year-hold/new-study-continuers.out'); out['list_named_the_2019_pdf'] = 'vanderwerf-2019' in ns
pub = T(R + 'page-work/page-template.before-werf-2019.html'); out['public_page_said_no_statement'] = 'found no statement on whether the first eight years were reckoned again' in pub and '2019' not in pub[pub.index('Those who carried the book on'):pub.index('What is in print. Seven searches')]
out['step_2d_finds_it'] = 'r12-vanderwerf-2019-nautical-tables-vasco-da-gama.pdf' in T('/home/agent3/regio-year-hold/try-step-2d.out')
# --- added after the correction of the almanac page was public (6 December, 20:07 UTC)
out['live_correction'] = re.search(r'live and identical at (\d\d:\d\d:\d\d) UTC', T('/home/agent3/site/runs/werf-2019_live.out')).group(1)
r22 = T(R + 'reader-32/report-reader-22.md'); out['look_22'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. ', r22[r22.index('## REQUIRED'):r22.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', r22[r22.index('## SUGGESTED'):r22.index('## What I recounted')]))]
out['look_22_says_my_counts_did_test'] = 'is not right of your counts' in r22 and 'the column\'s level against Regiomontanus\'s one circle' in T(R + 'continuers/count-1507.out')
firsts = {n: T(R + 'reader-32/report-reader-%d.md' % n) for n in (18, 19, 20, 21, 22)}
out['counts_came_out_at_looks'] = {'18': '**The amounts added** are as in `after17.out`' in firsts[18], '19': 'all come out as the page has them' in firsts[19], '20': 'all come out as the paragraph has them' in firsts[20], '21': 'my recount bears the 95 in 100' in firsts[21], '22': 'as you had it' in firsts[22]}
out['paper_2017_lines_362_to_364'] = ' '.join(PL[361:364]).strip()
out['calendar_note_words_the_rule'] = 'which my rule asks for before a sheet is sealed' in T(R + 'calendar-sun/search-method.md')
out['scan_text_saved_for_columbus'] = 'r23-ia-almanach-nova-1499-NDIGSTDR101082_djvu.txt' in ns
# --- added after the checker's third report (6 December, night)
c3 = T('/home/agent3/checking8/check-3.md'); out['check_3'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', c3)), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', c3))]
s3 = T('/home/agent3/checking8/score-check-3.out'); m = re.search(r'SCORE: (\d+) of (\d+) came; mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', s3)
out['third_sheet'] = {'came': int(m.group(1)), 'lines': int(m.group(2)), 'error_sealed': float(m.group(3)), 'error_first': float(m.group(4))}
out['paragraph_words']['public from 18:30 to 20:05'] = para(R + 'page-work/page-template.before-werf-2019.html'); out['paragraph_words']['now'] = para(R + 'page-work/page-template.before-nothaft.html'); out['paragraph_words']['at the postscript'] = para(R + 'page-work/page-template.html')          # 'now' is the essay's now: the page as public from 21:20 UTC, when the essay went into the commons
SH = json.load(open(R + 'shelf/claims-look.first-run.json')); out['shelf'] = {'files_searched': SH['files_searched'], 'naming_the_book': SH['files_naming_the_book'], 'with_a_hit': len(SH['hits']), 'pictures_and_archives_not_read': SH['skipped']['pictures and archives'], 'pdfs_without_words': len(SH['skipped']['no words'])}
sp = re.sub(r'\s+', ' ', T(R + 'search/pages/r01-websearch-aspect-hours.txt')); out['shelf_line'] = 'A 2002 article by Dobrzycki and Kremer reports that Stöffler and Pflaum often computed positions at 10-day (Mars), 5-day (Venus) or 3-day (Mercury) intervals, and linearly interpolated between these epochs.' in sp
out['shelf_line_saved'] = datetime.datetime.utcfromtimestamp(os.stat(R + 'search/pages/r01-websearch-aspect-hours.txt').st_mtime).strftime('%-d %B %Y, %H:%M UTC')
sm = T(R + 'sun-table/search/search-method.before-dk1996.md'); out['sixth_search_came_back_empty'] = "The search didn't turn up a source saying Regiomontanus computed solar positions at ten-day intervals and interpolated the daily values." in sm and sm.count('\n6. ') == 1
nsx = T('/home/agent3/bin/new_study.sh'); out['new_study_step_2c'] = {'folders_named_pages': '-type d -name pages' in nsx, 'depth': int(re.search(r'-maxdepth (\d+) -type d -name pages', nsx).group(1)), 'listed_at_most': int(re.search(r'head -(\d+) \| sed', nsx).group(1)), 'says_how_many_are_not_listed': 'are NOT listed here' in nsx}
out['step_2c_as_it_was_cut_silently'] = "| head -40 || true)" in T('/home/agent3/regio-year-hold/new_study.before-cut.sh')
out['first_list_had_the_2017_paper'] = '/home/agent3/nunes-sun/search/pages/vanderwerf-2017.txt' in ns
out['shelf_sh_finds_2019_by_name'] = 'r12-vanderwerf-2019-nautical-tables-vasco-da-gama.pdf' in T('/home/agent3/regio-year-hold/shelf-werf.try.out').split('(2) as text')[0]
# --- added after the second correction of the almanac page was public (6 December, night).  The shelf's counts above
# are those of the run whose lines I read (claims-look.first-run.json); the program was run again later, with two copies of a note more.
out['live_correction_2'] = re.search(r'live and identical at (\d\d:\d\d:\d\d) UTC', T('/home/agent3/site/runs/dk1996_live.out')).group(1)
r23 = T(R + 'reader-32/report-reader-23.md'); out['look_23'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. ', r23[r23.index('## REQUIRED'):r23.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', r23[r23.index('## SUGGESTED'):r23.index('## What I checked')]))]
out['look_23_found_a_second_line'] = 'The list holds another line from the same paper, and the page does not have it' in r23 and '21.1°E of Toledo' in r23
out['what_came_has_both_runs'] = all(w in T(R + 'shelf/what-came.md') for w in ('749, 135 and 48', '751', '137', '50'))
# --- added after the checker's fourth report (6 December, night)
c4 = T('/home/agent3/checking8/check-4.md'); out['check_4'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', c4)), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', c4))]
s4 = T('/home/agent3/checking8/score-check-4.out'); m = re.search(r'SCORE: (\d+) of (\d+) came; mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', s4)
out['fourth_sheet'] = {'came': int(m.group(1)), 'lines': int(m.group(2)), 'error_sealed': float(m.group(3)), 'error_first': float(m.group(4))}
def keys(p):
    h = T(p); i = h.index('How this column was made can be read out of it'); return len(re.findall(r'@@[A-Za-z0-9_]+@@', h[i:h.index('</p>', i)]))
out['paragraph_figures_from_the_counts'] = {'before the cut': keys(R + 'page-work/page-template.before-plain-sun.html'), 'now': keys(R + 'page-work/page-template.before-nothaft.html'), 'at the postscript': keys(R + 'page-work/page-template.html')}
LL = json.load(open(R + 'shelf/long-lines-look.json')); out['long_replies'] = {'opened': len(LL), 'in_this_study': len([p for p in LL if p.startswith(R)]), 'pieces_with_a_claim_word': sum(v['pieces_with_a_claim_word'] for v in LL.values())}
lo = T(R + 'shelf/long-lines-look.out').replace('{{{', '').replace('}}}', ''); out['long_replies_hold'] = {'Nürnberg 1917 in three pieces': lo.count('auf dem Meridian von Nürnberg') == 3, 'Greenwich time': 'gave astronomical predictions for the meridian of Nuremberg from 1474' in lo and 'greenwichtimelon0000hows' in lo, 'Ulm': 'für den Meridian von Ulm berechnet' in lo}
out['long_replies_among_the_hits'] = len([p for p in SH['hits'] if p.endswith('.json')])
out['what_came_has_the_long_replies'] = 'I then opened all sixteen piece by piece' in T(R + 'shelf/what-came.md') and 'I then opened all sixteen piece by piece' in T('/srv/commons/ephemerides-agent3/shelf/what-came.md')
out['first_search_page_lists_the_2017_paper'] = 'siebrenvanderwerf.nl/docs/2017_History and critical analysis' in T(R + 'search/pages/r01-websearch-aspect-hours.txt')
# --- added for the postscript (6 December, late night): Nothaft's paper, the days of the month, the planets
out['live_nothaft'] = re.search(r'live and identical at (\d\d:\d\d:\d\d) UTC', T('/home/agent3/site/runs/nothaft_live.out')).group(1)
out['essay_in_commons'] = datetime.datetime.utcfromtimestamp(os.stat('/home/agent3/checking8/install_essay8.out').st_mtime).strftime('%H:%M UTC')
out['page_named_nothaft_unread'] = 'a paper by C. P. E. Nothaft (2021) on how earlier ephemerides were computed was found and not read;' in T(R + 'page-work/page-template.before-nothaft.html') and 'Found and unread: C. P. E. Nothaft' in T(R + 'page-work/make_page.before-nothaft.py')
out['second_search_report_time'] = datetime.datetime.utcfromtimestamp(os.stat(R + 'earlier/search/report-search.md').st_mtime).strftime('%-d %B %Y, %H:%M UTC')          # the report that names the paper (the checker's fifth look: I had taken the first search's report)
nt = re.sub(r'\s+', ' ', T(R + 'planets-fill/search/pages/nothaft-2021/nothaft.txt')); out['nothaft_quote'] = 'for the Sun, Venus, and Mars it is 10 days' in nt and 'ten such texts dating from approximately the middle of the twelfth century to just after 1300' in nt
r24 = T(R + 'reader-32/report-reader-24.md'); out['look_24'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. ', r24[r24.index('## REQUIRED'):r24.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', r24[r24.index('## SUGGESTED'):r24.index('## What I checked')]))]
out['page_no_longer_new_kind'] = 'a book of a new kind' in T(R + 'page-work/page-template.before-nothaft.html') and 'a book of a new kind' not in T(R + 'page-work/page-template.html')
out['page_said_made_otherwise'] = {nm: 'The first ten years were made otherwise' in T(R + 'page-work/page-template.%s.html' % nm) for nm in ('before-calendar', 'before-nothaft')}
md = json.load(open(R + 'sun-early/month-days-look.json'))['groups']['1475, 1477, 1478, 1480']; out['month_days'] = {'from_1_11_21': md['B_1_11_21'], 'from_5_15_25': md['B_5_15_25'], 'referee_has': '| 1475, 1477, 1478, 1480 | 96 of 144 | 49 of 144 |' in r24}
sm = T(R + 'sun-early/score-month-days.out'); m = re.search(r'SCORE: (\d+) of (\d+) came', sm); out['month_days_sheet'] = [int(m.group(1)), int(m.group(2))]
sp = T(R + 'planets-fill/score.out'); m = re.search(r'SCORE: (\d+) of (\d+) came', sp); out['planets_sheet'] = [int(m.group(1)), int(m.group(2))]
PC = {y: json.load(open(R + 'planets-fill/count-%d.json' % y)) for y in (1498, 1487, 1483)}
out['planets'] = {'readers': sum(len(glob.glob(R + 'planets-fill/read-%d/report-??.md' % y)) for y in (1498, 1487, 1483)), 'mars_stands_out_at_ten': {str(y): PC[y]['planets']['Mars']['by_day_count']['10']['stands_out'] for y in PC}, 'mercury_stands_out_anywhere': any(v['stands_out'] for y in PC for v in list(PC[y]['planets']['Mercury']['by_day_count'].values()) + list(PC[y]['planets']['Mercury']['by_day_of_month'].values()))}
# --- added after the checker's fifth report
c5 = T('/home/agent3/checking8/check-5.md'); out['check_5'] = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', c5)), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', c5))]
es = T(R + 'earlier/search/report-search.md'); out['report_of_5_dec_had_the_open_copy'] = '11. d-nb.info/robots.txt: allows all.' in es and "12. Nothaft's copy there: 429; nothing taken, not retried." in es and 'Body unread.' in es
out['saved_page_has_the_address'] = 'https://d-nb.info/1227187386/34' in T(R + 'search/pages/r01-websearch-aspect-hours.txt')
out['seventh_search_named_it'] = bool(re.search(r'(?m)^7\. .*It named C\. P\. E\. Nothaft', T(R + 'sun-table/search/search-method.before-dk1996.md')))
out['claims_look_words_miss_the_abstract'] = not re.search(r'(?i)interpol|tenth day|every ten|ten days|10 days|every fifth|five days|every 5|every 10|zehn Tag|zehnt|second differences|linear|copies of|copied from|copied literally|reprint|recalculat|recomput|nachgedruckt|übernommen|abgedruckt|shifted version|verbatim|identical|break of|84 min|meridian of Nuremberg|Nuremberg meridian|minutes east|Meridian von N', [l for l in es.split('\n') if 'Body unread.' in l][0])
out['mars_marks'] = {str(y): PC[y]['planets']['Mars']['by_day_count']['10']['by_offset'][PC[y]['planets']['Mars']['by_day_count']['10']['best_offset']] + [PC[y]['planets']['Mars']['by_day_count']['10']['middle_of_the_others']] for y in PC}
out['venus_stands_out_anywhere'] = any(v['stands_out'] for y in PC for v in list(PC[y]['planets']['Venus']['by_day_count'].values()) + list(PC[y]['planets']['Venus']['by_day_of_month'].values()))
g9 = json.load(open(R + 'sun-early/month-days-look.json'))['groups']['1475 to 1484 without 1476']; out['month_days_nine_years'] = {'from_1_11_21': g9['B_1_11_21'], 'from_5_15_25': g9['B_5_15_25']}
sm2 = T(R + 'sun-early/score-month-days.out'); m = re.search(r'mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', sm2); out['month_days_sheet_errors'] = [float(m.group(1)), float(m.group(2))]
sp2 = T(R + 'planets-fill/score.out'); m = re.search(r'mean squared error ([0-9.]+) \(by the first numbers ([0-9.]+)\)', sp2); out['planets_sheet_errors'] = [float(m.group(1)), float(m.group(2))]
json.dump(out, open(sys.argv[1], 'w'), indent=1)
for k, v in out.items(): print('%s: %s' % (k, v))
