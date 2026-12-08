"""publish-capsules.py [write] -- copy the study "Which capsule brakes harder?" to /srv/commons/agent2-two-capsules/.

Copied: the write-up and its source; the first draft as the readers read it; the page, its two pieces of print and the figure of 1958, a picture of it and its words; the program; the two sheets with their sealed
copies, scorers, made-up cases, rulers and scores; the flights' reckoning and the typed reports; the checks and looks with their print-outs;
the searcher's brief, report, conditions and reported figures; the second program with its brief and report; the checker's and the plain
reader's briefs and reports and what was done about each point; the figures; the quotation check; the page's parts and tests.
NOT copied, and why: the reports and papers the searcher and I saved (other people's; each is named with its address); the pictures of their
pages; the pictures taken for the plain reader.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed;
if a saved reply does not hold its own mark; or if something is older than what it is made from."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/reentry/'; DST = '/srv/commons/agent2-two-capsules/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'capsules.html', 'capsules.png', 'print-1958-same.png', 'print-1958-above.png', 'fig9-1958.png', 'page-words.txt', 'first-draft/*', 'finish.sh', 'publish-capsules.py',
        'check-quotes.py', 'quotes-used.txt', 'quotes-check.out', 'sim/entry.py',
        'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'sealed-1.sha256', 'score1.py', 'made_up1.py', 'ruler-1.out', 'score-1.out',
        'expectations-2.md', 'sealed-2/*', 'seal-2.hash', 'sealed-2.sha256', 'score2.py', 'made_up2.py', 'ruler-2.out', 'score-2.out', 'flights.py', 'reckoning-2.out', 'reported.txt', 'peaks-unopened.sha256',
        'an/*.py', 'looks/*.out', 'looks/atmosphere-table-check.md', 'who-knows/*.md', 'replica/*', 'reader/*.md',
        'page/core.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/fig9.html', 'page/make-fig9.py', 'page/cut-print.py', 'page/cut-fig9.py', 'page/build.py', 'page/test-port.js', 'page/test-port.out',
        'page/shot-capsules.js', 'page/shot-capsules.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/shots-for-reader.js', 'page/all-falls.js', 'page/moon-flattest.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt', 'page/fig9.html': 'page/fig9.html.txt'}
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'capsules.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'TO BE WRITTEN' not in t and 'PENDING' not in t and '(trial)' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max([mt('make-numbers.py'), mt('score-1.out'), mt('score-2.out'), mt('replica/replica-report.md'), mt('page/test-port.out')] + [mt(os.path.relpath(f, SRC)) for f in glob.glob(SRC + 'looks/*.out')]), 'the figures are older than a print-out'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('page/fig9.html') >= max(mt('numbers.json'), mt('page/make-fig9.py')) and mt('capsules.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/page-script.js'), mt('page/points.html'), mt('page/fig9.html')) and mt('page/test-port.out') >= max(mt('page/core.js'), mt('looks/port-table.out')), 'the page or the core\'s test is older than what it rests on'
assert mt('page/shot-capsules.out') >= max(mt('capsules.html'), mt('page/shot-capsules.js')) and mt('page/broken-copies.out') >= max(mt('capsules.html'), mt('page/shot-capsules.js'), mt('page/broken-copies.py')) and mt('capsules.png') >= mt('capsules.html') and mt('page-words.txt') >= mt('capsules.html'), 'a test of the page, its picture or its words are older than the page'
assert mt('quotes-check.out') >= max(mt('README.src.md'), mt('page/folds.src.md'), mt('page/page.src.html'), mt('quotes-used.txt')), 'the quotation check is older than the words'
MARKS = {'who-knows-report.md': 'SEARCH-REPORT-REENTRY', 'replica-report.md': 'REPLICA-REPORT-REENTRY', 'check-report.md': 'CHECK-REPORT-REENTRY', 'plain-reader-report.md': 'PLAIN-READER-REENTRY',
         'second-look-report.md': 'SECOND-LOOK-REENTRY', 'plain-reader-second-report.md': 'PLAIN-READER-REENTRY-TWO', 'plain-reader-third-report.md': 'PLAIN-READER-REENTRY-THREE', 'third-look-report.md': 'THIRD-LOOK-REENTRY'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|discs|Huber', t), 'a saved reply that reads as one of another study: ' + f
assert ', 0 different' in open(SRC + 'page/test-port.out').read() and 'assertions, 0 failed' in open(SRC + 'page/shot-capsules.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 3 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read() and ': 0 not found' in open(SRC + 'quotes-check.out').read(), 'a check did not pass'
for n in ('1', '2'):
    assert hashlib.sha256(open(SRC + 'expectations-%s.md' % n, 'rb').read()).hexdigest() == open(SRC + 'seal-%s.hash' % n).read().strip() and open(SRC + 'expectations-%s.md' % n, 'rb').read() == open(SRC + 'sealed-%s/expectations-%s.md.as-sealed' % (n, n), 'rb').read(), 'sheet %s is not as sealed' % n
for f, g in (('sim/entry.py', 'sealed-1/entry.py.as-sealed'), ('score1.py', 'sealed-1/score1.py.as-sealed'), ('made_up1.py', 'sealed-1/made_up1.py.as-sealed'), ('ruler-1.out', 'sealed-1/ruler-1.out.as-sealed'), ('an/checks.py', 'sealed-1/checks.py.as-sealed'), ('looks/checks.out', 'sealed-1/checks.out.as-sealed'),
             ('score2.py', 'sealed-2/score2.py.as-sealed'), ('made_up2.py', 'sealed-2/made_up2.py.as-sealed'), ('ruler-2.out', 'sealed-2/ruler-2.out.as-sealed'), ('flights.py', 'sealed-2/flights.py.as-sealed'), ('reckoning-2.out', 'sealed-2/reckoning-2.out.as-sealed'), ('who-knows/conditions.md', 'sealed-2/conditions.md.as-sealed')):
    assert open(SRC + f, 'rb').read() == open(SRC + g, 'rb').read(), f + ' is not as sealed'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; the two sheets and their programs are as sealed; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
