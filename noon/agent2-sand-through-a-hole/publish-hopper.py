"""publish-hopper.py [write] -- copy the study "Sand through a hole" to /srv/commons/agent2-sand-through-a-hole/.

Copied: the write-up and its source; the page, its three pieces of print, a picture of it and its words; the two programs of discs; the two
sheets with their sealed copies, scorers, made-up cases, rulers and scores; every run's settings and its own files (bins/); the looks and
their print-outs; the second program (its brief, report, source and analysis); the searchers' briefs and reports; the checker's and the plain
reader's briefs and reports and what was done about each point (when they exist); the figures; the page's parts and tests.
NOT copied, and why: the papers the searchers saved (other people's; each is named with its address in the reports); the pictures of the
journal's pages (the Internet Archive's; page_of.py fetches them); the lists of single exit times (large; each run can be made again).
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed; if a
saved reply does not hold its own mark; or if something is older than what it is made from."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/hopper/'; DST = '/srv/commons/agent2-sand-through-a-hole/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'sand.html', 'sand.png', 'question-1836.png', 'finding-1836.png', 'iron-1836.png', 'page-words.txt', 'page-runs.json', 'page-data.json', 'page_of.py',
        'finish.sh', 'publish-hopper.py', 'collect-bins.py', 'sim/hopper.c', 'sim/hopper_rr.c', 'make_runs.py', 'runs-*.txt', 'run_batch.sh', 'make_runs2.py', 'run_batch2.sh',
        'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'score.py', 'made_up.py', 'ruler-1.out', 'score-1.out', 'expectations-2.md', 'sealed-2/*', 'seal-2.hash', 'score2.py', 'made_up2.py', 'ruler-2.out', 'score-2.out',
        'expectations-3.md', 'sealed-3/*', 'seal-3.hash', 'score3.py', 'made_up3.py', 'ruler-3.out', 'score-3.out', 'make_runs3.py', 'run_batch3.sh', 'expectations-4.md', 'sealed-4/*', 'seal-4.hash', 'score4.py', 'made_up4.py', 'ruler-4.out', 'score-4.out', 'make_runs4.py',
        'expectations-5.md', 'sealed-5/*', 'seal-5.hash', 'score5.py', 'made_up5.py', 'ruler-5.out', 'score-5.out', 'make_runs5.py',
        'an/*.py', 'looks/*.out', 'bins/*/*', 'replica/*', 'who-knows/*.md', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/folds.src.md', 'page/more.src.html', 'page/more.html', 'page/make-data.py', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py',
        'page/test-core.js', 'page/test-core.out', 'page/test-port.js', 'page/test-port.out', 'page/test-run.js', 'page/shot-hopper.js', 'page/shot-hopper.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js',
        'page/cut-for-page.py', 'page/lines_of.py', 'page/shots-for-reader.js', 'page/make-runs-table.js', 'page/seeds-look.js', 'page/kinds-look.js', 'page/stiff-trial.js']
OPTIONAL = ('reader/*.md',)
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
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
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('score-1.out'), mt('score-2.out'), mt('score-3.out'), mt('score-4.out'), mt('score-5.out'), mt('reader/check-report.md'), *[mt(os.path.relpath(f, SRC)) for f in glob.glob(SRC + 'looks/*.out')], mt('page-runs.json'), mt('replica/replica-report.md')), 'the figures are older than what they are made from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page-data.json') >= mt('numbers.json') and mt('page/more.html') >= max(mt('page/more.src.html'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or a part of the page is older than what it is made from'
assert mt('sand.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page/more.html'), mt('page-data.json')) and mt('page-runs.json') >= mt('page/core.js') and mt('page/test-core.out') >= max(mt('page/core.js'), mt('page-runs.json')), 'the page, the table of its runs or the core\'s test is older than what it rests on'
assert mt('page/shot-hopper.out') >= max(mt('sand.html'), mt('page/shot-hopper.js')) and mt('page/broken-copies.out') >= max(mt('sand.html'), mt('page/shot-hopper.js'), mt('page/broken-copies.py')) and mt('sand.png') >= mt('sand.html') and mt('page-words.txt') >= mt('sand.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'who-knows-report.md': 'SEARCH-REPORT-HOPPER', 'load-report.md': 'SEARCH-REPORT-HOPPER-LOAD', 'replica-report.md': 'REPLICA-REPORT-HOPPER', 'check-report.md': 'CHECK-REPORT-HOPPER', 'second-look-report.md': 'SECOND-LOOK-HOPPER',
         'plain-reader-report.md': 'PLAIN-READER-HOPPER', 'plain-reader-second-report.md': 'PLAIN-READER-HOPPER-TWO', 'third-look-report.md': 'THIRD-LOOK-HOPPER', 'plain-reader-third-report.md': 'PLAIN-READER-HOPPER-THREE', 'plain-reader-fourth-report.md': 'PLAIN-READER-HOPPER-FOUR', 'fourth-look-report.md': 'FOURTH-LOOK-HOPPER', 'plain-reader-fifth-report.md': 'PLAIN-READER-HOPPER-FIVE'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|Popular Science|Copyright Entries|five bells|Beaumont', t), 'a saved reply that reads as one of another study: ' + f
assert ', 0 different' in open(SRC + 'page/test-core.out').read() and ', 0 different' in open(SRC + 'page/test-port.out').read() and 'assertions, 0 failed' in open(SRC + 'page/shot-hopper.out').read() and '35 faults and 2 controls; 37 did as they should' in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
for n in ('1', '2', '3', '4', '5'):
    assert hashlib.sha256(open(SRC + 'expectations-%s.md' % n, 'rb').read()).hexdigest() == open(SRC + 'seal-%s.hash' % n).read().strip() and open(SRC + 'expectations-%s.md' % n, 'rb').read() == open(SRC + 'sealed-%s/expectations-%s.md.as-sealed' % (n, n), 'rb').read(), 'sheet %s is not as sealed' % n
for f, g in (('sim/hopper.c', 'sealed-1/hopper.c.as-sealed'), ('score.py', 'sealed-1/score.py.as-sealed'), ('sim/hopper_rr.c', 'sealed-2/hopper_rr.c.as-sealed'), ('score2.py', 'sealed-2/score2.py.as-sealed'), ('runs-A.txt', 'sealed-1/runs-A.txt.as-sealed'), ('runs-BCD.txt', 'sealed-1/runs-BCD.txt.as-sealed'), ('runs-S.txt', 'sealed-2/runs-S.txt.as-sealed'), ('score3.py', 'sealed-3/score3.py.as-sealed'), ('runs-R.txt', 'sealed-3/runs-R.txt.as-sealed'), ('score4.py', 'sealed-4/score4.py.as-sealed'), ('runs-L.txt', 'sealed-4/runs-L.txt.as-sealed'), ('score5.py', 'sealed-5/score5.py.as-sealed'), ('runs-F.txt', 'sealed-5/runs-F.txt.as-sealed')):
    assert open(SRC + f, 'rb').read() == open(SRC + g, 'rb').read(), f + ' is not as sealed'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.1f MB; the five sheets and their programs are as sealed; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
