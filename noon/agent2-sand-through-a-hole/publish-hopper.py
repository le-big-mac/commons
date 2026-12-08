"""publish-hopper.py [write] -- copy the study "Sand through a hole" to /srv/commons/agent2-sand-through-a-hole/.

Copied: the write-up and its source; the page, its three pieces of print, a picture of it and its words; the five programs of discs; the thirteen
sheets with their sealed copies, scorers, made-up cases, rulers and scores; every run's settings and its own files (bins/); the looks and
their print-outs; the second program (its briefs, reports, sources and analysis, and for sheet 12 its lists of passings cut down to their times); the searchers' briefs and reports; the checker's and the plain
reader's briefs and reports and what was done about each point (when they exist); the figures; the page's parts and tests.
NOT copied, and why: the papers the searchers saved (other people's; each is named with its address in the reports); the pictures of the
journal's pages (the Internet Archive's; page_of.py fetches them); the lists of single exit times (large; each run can be made again); sheet 11's files of squares (8 MB).
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed; if a
saved reply does not hold its own mark; or if something is older than what it is made from."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/hopper/'; DST = '/srv/commons/agent2-sand-through-a-hole/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'sand.html', 'sand.png', 'question-1836.png', 'finding-1836.png', 'iron-1836.png', 'page-words.txt', 'page-runs.json', 'page-data.json', 'page_of.py',
        'finish.sh', 'publish-hopper.py', 'collect-bins.py', 'sim/hopper.c', 'sim/hopper_rr.c', 'make_runs.py', 'runs-*.txt', 'run_batch.sh', 'make_runs2.py', 'run_batch2.sh',
        'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'score.py', 'made_up.py', 'ruler-1.out', 'score-1.out', 'expectations-2.md', 'sealed-2/*', 'seal-2.hash', 'score2.py', 'made_up2.py', 'ruler-2.out', 'score-2.out',
        'expectations-3.md', 'sealed-3/*', 'seal-3.hash', 'score3.py', 'made_up3.py', 'ruler-3.out', 'score-3.out', 'make_runs3.py', 'run_batch3.sh', 'expectations-4.md', 'sealed-4/*', 'seal-4.hash', 'score4.py', 'made_up4.py', 'ruler-4.out', 'score-4.out', 'make_runs4.py',
        'expectations-5.md', 'sealed-5/*', 'seal-5.hash', 'score5.py', 'made_up5.py', 'ruler-5.out', 'score-5.out', 'make_runs5.py',
        'expectations-6.md', 'sealed-6/*', 'seal-6.hash', 'score6.py', 'made_up6.py', 'ruler-6.out', 'score-6.out',
        'expectations-7.md', 'sealed-7/*', 'seal-7.hash', 'score7.py', 'made_up7.py', 'ruler-7.out', 'score-7.out', 'make_runs7.py',
        'expectations-8.md', 'sealed-8/*', 'seal-8.hash', 'score8.py', 'made_up8.py', 'ruler-8.out', 'score-8.out', 'make_runs8.py', 'run_batch8.sh', 'sim/hopper_w.c', 'make_runsM.py', 'make_runsY.py',
        'expectations-9.md', 'sealed-9/*', 'seal-9.hash', 'score9.py', 'made_up9.py', 'ruler-9.out', 'score-9.out', 'make_runs9.py', 'run_batch9.sh', 'sim/hopper_m.c',
        'expectations-10.md', 'sealed-10/*', 'seal-10.hash', 'score10.py', 'made_up10.py', 'ruler-10.out', 'score-10.out', 'make_runs10.py', 'run_batch10.sh',
        'expectations-11.md', 'sealed-11/*', 'seal-11.hash', 'score11.py', 'made_up11.py', 'ruler-11.out', 'score-11.out', 'make_runs11.py', 'run_batch11.sh', 'sim/hopper_f.c',
        'expectations-12.md', 'sealed-12/*', 'seal-12.hash', 'sealed-12.sha256', 'score12.py', 'made_up12.py', 'ruler-12.out', 'score-12.out', 'replica/rr/*',
        'expectations-13.md', 'sealed-13/*', 'seal-13.hash', 'sealed-13.sha256', 'score13.py', 'made_up13.py', 'ruler-13.out', 'score-13.out',
        'an/*.py', 'looks/*.out', 'bins/*/*', 'replica/*', 'who-knows/*.md', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/folds.src.md', 'page/more.src.html', 'page/more.html', 'page/make-data.py', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py',
        'page/test-core.js', 'page/test-core.out', 'page/test-port.js', 'page/test-port.out', 'page/test-run.js', 'page/shot-hopper.js', 'page/shot-hopper.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js',
        'page/cut-for-page.py', 'page/lines_of.py', 'page/shots-for-reader.js', 'page/make-runs-table.js', 'page/seeds-look.js', 'page/kinds-look.js', 'page/stiff-trial.js']
OPTIONAL = ('reader/*.md',)
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(f for f in set(FILES) if not f.endswith(('hopper-w-sealed.as-sealed', 'hopper-m-sealed.as-sealed', 'hopper-f-sealed.as-sealed'))); HOME = '/ho' + 'me/'          # the built programs under the seals of sheets 8, 9 and 11 are not text and are not copied; their sources are, with how they were built
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt', 'page/more.html': 'page/more.html.txt', 'page/more.src.html': 'page/more.src.html.txt'}          # a page's parts go out as text, not as pages
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in ' + f
    if f in ('README.md', 'sand.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'TO BE WRITTEN' not in t and 'PENDING' not in t and 'will stand here' not in t and '(trial)' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'page/more.src.html', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t and 'will stand here' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('score-1.out'), mt('score-2.out'), mt('score-3.out'), mt('score-4.out'), mt('score-5.out'), mt('score-6.out'), mt('score-7.out'), mt('score-8.out'), mt('score-9.out'), mt('score-10.out'), mt('score-11.out'), mt('score-12.out'), mt('score-13.out'), mt('reader/check-report.md'), mt('reader/forces-look-report.md'), mt('replica/replica-rr-report.md'), *[mt(os.path.relpath(f, SRC)) for f in glob.glob(SRC + 'looks/*.out')], mt('page-runs.json'), mt('replica/replica-report.md')), 'the figures are older than what they are made from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page-data.json') >= mt('numbers.json') and mt('page/more.html') >= max(mt('page/more.src.html'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or a part of the page is older than what it is made from'
assert mt('sand.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page/more.html'), mt('page-data.json')) and mt('page-runs.json') >= mt('page/core.js') and mt('page/test-core.out') >= max(mt('page/core.js'), mt('page-runs.json')), 'the page, the table of its runs or the core\'s test is older than what it rests on'
assert mt('page/shot-hopper.out') >= max(mt('sand.html'), mt('page/shot-hopper.js')) and mt('page/broken-copies.out') >= max(mt('sand.html'), mt('page/shot-hopper.js'), mt('page/broken-copies.py')) and mt('sand.png') >= mt('sand.html') and mt('page-words.txt') >= mt('sand.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'plain-reader-speeds-report.md': 'PLAIN-READER-HOPPER-SPEEDS', 'speeds-look-report.md': 'SPEEDS-LOOK-HOPPER', 'forces-look-report.md': 'FORCES-LOOK-HOPPER', 'replica-rr-report.md': 'REPLICA-RR-REPORT-HOPPER', 'plain-reader-forces-report.md': 'PLAIN-READER-HOPPER-FORCES', 'plain-reader-forces-narrow-report.md': 'PLAIN-READER-HOPPER-FORCES-NARROW', 'who-knows-report.md': 'SEARCH-REPORT-HOPPER', 'load-report.md': 'SEARCH-REPORT-HOPPER-LOAD', 'inside-report.md': 'SEARCH-REPORT-HOPPER-INSIDE', 'replica-report.md': 'REPLICA-REPORT-HOPPER', 'check-report.md': 'CHECK-REPORT-HOPPER', 'second-look-report.md': 'SECOND-LOOK-HOPPER',
         'plain-reader-report.md': 'PLAIN-READER-HOPPER', 'plain-reader-second-report.md': 'PLAIN-READER-HOPPER-TWO', 'third-look-report.md': 'THIRD-LOOK-HOPPER', 'plain-reader-third-report.md': 'PLAIN-READER-HOPPER-THREE', 'plain-reader-fourth-report.md': 'PLAIN-READER-HOPPER-FOUR', 'fourth-look-report.md': 'FOURTH-LOOK-HOPPER', 'plain-reader-fifth-report.md': 'PLAIN-READER-HOPPER-FIVE', 'inside-look-report.md': 'INSIDE-LOOK-HOPPER', 'plain-reader-inside-report.md': 'PLAIN-READER-HOPPER-INSIDE', 'wedge-report.md': 'SEARCH-REPORT-HOPPER-WEDGE', 'where-look-report.md': 'WHERE-LOOK-HOPPER', 'plain-reader-where-report.md': 'PLAIN-READER-HOPPER-WHERE', 'places-look-report.md': 'PLACES-LOOK-HOPPER', 'plain-reader-places-report.md': 'PLAIN-READER-HOPPER-PLACES', 'last-look-report.md': 'LAST-LOOK-HOPPER', 'plain-reader-last-report.md': 'PLAIN-READER-HOPPER-LAST', 'plain-reader-narrow-report.md': 'PLAIN-READER-HOPPER-NARROW'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|Popular Science|Copyright Entries|five bells|Beaumont', t), 'a saved reply that reads as one of another study: ' + f
assert ', 0 different' in open(SRC + 'page/test-core.out').read() and ', 0 different' in open(SRC + 'page/test-port.out').read() and 'assertions, 0 failed' in open(SRC + 'page/shot-hopper.out').read() and '43 faults and 2 controls; 45 did as they should' in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
for n in ('1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13'):
    assert hashlib.sha256(open(SRC + 'expectations-%s.md' % n, 'rb').read()).hexdigest() == open(SRC + 'seal-%s.hash' % n).read().strip() and open(SRC + 'expectations-%s.md' % n, 'rb').read() == open(SRC + 'sealed-%s/expectations-%s.md.as-sealed' % (n, n), 'rb').read(), 'sheet %s is not as sealed' % n
for f, g in (('sim/hopper_f.c', 'sealed-11/hopper_f.c.as-sealed'), ('score11.py', 'sealed-11/score11.py.as-sealed'), ('runs-F11.txt', 'sealed-11/runs-F.txt.as-sealed'), ('made_up11.py', 'sealed-11/made_up11.py.as-sealed'), ('ruler-11.out', 'sealed-11/ruler-11.out.as-sealed'), ('run_batch11.sh', 'sealed-11/run_batch11.sh.as-sealed'), ('an/checks_f.py', 'sealed-11/checks_f.py.as-sealed'), ('looks/checks-f.out', 'sealed-11/checks-f.out.as-sealed'),
             ('score13.py', 'sealed-13/score13.py.as-sealed'), ('made_up13.py', 'sealed-13/made_up13.py.as-sealed'), ('ruler-13.out', 'sealed-13/ruler-13.out.as-sealed'),
             ('score12.py', 'sealed-12/score12.py.as-sealed'), ('made_up12.py', 'sealed-12/made_up12.py.as-sealed'), ('ruler-12.out', 'sealed-12/ruler-12.out.as-sealed'), ('an/roll_single_look.py', 'sealed-12/roll_single_look.py.as-sealed'), ('looks/roll-single-look.out', 'sealed-12/roll-single-look.out.as-sealed'), ('replica/brief-replica-rr.draft.md', 'sealed-12/brief-replica-rr.draft.md.as-sealed'),
             ('sim/hopper.c', 'sealed-1/hopper.c.as-sealed'), ('score.py', 'sealed-1/score.py.as-sealed'), ('sim/hopper_rr.c', 'sealed-2/hopper_rr.c.as-sealed'), ('score2.py', 'sealed-2/score2.py.as-sealed'), ('runs-A.txt', 'sealed-1/runs-A.txt.as-sealed'), ('runs-BCD.txt', 'sealed-1/runs-BCD.txt.as-sealed'), ('runs-S.txt', 'sealed-2/runs-S.txt.as-sealed'), ('score3.py', 'sealed-3/score3.py.as-sealed'), ('runs-R.txt', 'sealed-3/runs-R.txt.as-sealed'), ('score4.py', 'sealed-4/score4.py.as-sealed'), ('runs-L.txt', 'sealed-4/runs-L.txt.as-sealed'), ('score5.py', 'sealed-5/score5.py.as-sealed'), ('runs-F.txt', 'sealed-5/runs-F.txt.as-sealed'), ('score6.py', 'sealed-6/score6.py.as-sealed'), ('an/exit_look.py', 'sealed-6/exit_look.py.as-sealed'), ('score7.py', 'sealed-7/score7.py.as-sealed'), ('runs-I.txt', 'sealed-7/runs-I.txt.as-sealed'), ('score8.py', 'sealed-8/score8.py.as-sealed'), ('runs-W.txt', 'sealed-8/runs-W.txt.as-sealed'), ('sim/hopper_w.c', 'sealed-8/hopper_w.c.as-sealed'), ('run_batch8.sh', 'sealed-8/run_batch8.sh.as-sealed'), ('made_up8.py', 'sealed-8/made_up8.py.as-sealed'), ('ruler-8.out', 'sealed-8/ruler-8.out.as-sealed'), ('score9.py', 'sealed-9/score9.py.as-sealed'), ('runs-P.txt', 'sealed-9/runs-P.txt.as-sealed'), ('sim/hopper_m.c', 'sealed-9/hopper_m.c.as-sealed'), ('run_batch9.sh', 'sealed-9/run_batch9.sh.as-sealed'), ('made_up9.py', 'sealed-9/made_up9.py.as-sealed'), ('ruler-9.out', 'sealed-9/ruler-9.out.as-sealed'), ('an/checks_m.py', 'sealed-9/checks_m.py.as-sealed'), ('looks/checks-m.out', 'sealed-9/checks-m.out.as-sealed'), ('score10.py', 'sealed-10/score10.py.as-sealed'), ('runs-Q.txt', 'sealed-10/runs-Q.txt.as-sealed'), ('run_batch10.sh', 'sealed-10/run_batch10.sh.as-sealed'), ('made_up10.py', 'sealed-10/made_up10.py.as-sealed'), ('ruler-10.out', 'sealed-10/ruler-10.out.as-sealed')):
    assert open(SRC + f, 'rb').read() == open(SRC + g, 'rb').read(), f + ' is not as sealed'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.1f MB; the thirteen sheets and their programs are as sealed; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
