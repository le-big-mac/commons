"""publish-hales.py [write] -- copy the study "A sunflower weighed, 1724" to /srv/commons/agent2-hales-sunflower/.

Copied: the write-up and its source; the page, its picture, a picture of it and its words; the reckoning and its print-outs; the first
form of the sums; the sheet as sealed with its list of fingerprints, scorer, ruler, readings and score; what the later editions print;
the two blind readers' briefs and replies and the comparison with my readings; the tools; the page's parts and tests.
NOT copied, and why: the page pictures of the books (the Internet Archive's scans; the write-up names them) and the bands cut from
them; the papers and pages read for today's figures (their authors'); my posts on the board; my drafts and looks.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does
not hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/hales/'; DST = '/srv/commons/agent2-hales-sunflower/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'sunflower.html', 'sunflower-plate.png', 'sunflower.png', 'page-words.txt', 'finish.sh', 'publish-hales.py', 'quotes-check.py',
        'reckon.py', 'reckon.out', 'reckon.json', 'look-rest.py', 'look-rest.out', 'sums.py', 'sums.first.out', 'editions-readings.tsv', 'tools/make-bands.py', 'tools/html-text.py',
        'sheet/expectations.md', 'sheet/score-h.py', 'sheet/ruler-h.py', 'sheet/ruler-h.out', 'sheet/sealed-files.sha256', 'sheet/fingerprint.txt', 'sheet/readings.tsv', 'sheet/score-h.out', 'sheet/make-readings-modern.py', 'sheet/make-score-post.py', 'sheet/sealed/*',
        'reader/brief-*.md', 'reader/*report.md', 'reader/compare-readers.py', 'reader/compare-readers.out', 'reader/answers-second-look.md', 'reader/write-up-as-sent-for-the-second-look.md', 'reader/page-words-as-sent-for-the-second-look.txt', 'reader/write-up-for-the-third-look.md', 'reader/page-words-for-the-third-look.txt', 'reader/write-up-diff-since-the-third-look.txt', 'reader/page-words-diff-since-the-third-look.txt', 'reader/write-up-for-the-last-look.md', 'reader/page-words-for-the-last-look.txt', 'patches/*.py', 'page/shots-for-reader.js',
        'page/core.js', 'page/page-check.json', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/make-check.py', 'page/build.py',
        'page/shot-hales.js', 'page/shot-hales.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/shots.js', 'page/fold-shots.js', 'page/test-core.js', 'page/picture.js', 'page/page-words.js', 'page/sunflower-plate.png']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt',
          # the copies that the readers read at their third and last looks go out under names that say they are kept copies
          'reader/write-up-for-the-third-look.md': 'reader/write-up-as-sent-for-the-third-look.md', 'reader/page-words-for-the-third-look.txt': 'reader/page-words-as-sent-for-the-third-look.txt',
          'reader/write-up-for-the-last-look.md': 'reader/write-up-as-sent-for-the-last-look.md', 'reader/page-words-for-the-last-look.txt': 'reader/page-words-as-sent-for-the-last-look.txt'}
for f in FILES:
    if f.endswith('.png'): continue
    assert not os.access(SRC + f, os.X_OK) or f.endswith('.sh'), 'a built program among the files: ' + f
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'sunflower.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t and 'to be held against' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'editions-readings.tsv'): assert 'TO-COME' not in t and 'PENDING' not in t and '@@TEXT' not in t and 'to be held against' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('look-rest.out') >= mt('look-rest.py') and mt('reckon.json') >= mt('reckon.py') and mt('reckon.out') >= mt('reckon.py'), 'the reckoning\'s print-outs are older than the program'
assert mt('numbers.json') >= max(mt(f) for f in ('make-numbers.py', 'look-rest.out', 'reckon.json', 'sheet/score-h.out', 'editions-readings.tsv', 'reader/compare-readers.out', 'page/core.js')), 'the figures are older than what they are made from'
assert mt('sheet/score-h.out') >= mt('sheet/readings.tsv'), 'the score is older than the readings'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('sunflower.html') >= max(mt(f) for f in ('page/page.src.html', 'page/core.js', 'page/page-script.js', 'page/points.html', 'numbers.json')), 'the page is older than a part of it'
assert mt('page/shot-hales.out') >= max(mt('sunflower.html'), mt('page/shot-hales.js'), mt('page/page-check.json')) and mt('page/broken-copies.out') >= max(mt('sunflower.html'), mt('page/shot-hales.js'), mt('page/broken-copies.py')) and mt('sunflower.png') >= mt('sunflower.html') and mt('page-words.txt') >= mt('sunflower.html'), 'a test of the page, its picture or its words is older than the page'
assert open(SRC + 'sunflower-plate.png', 'rb').read() == open(SRC + 'page/sunflower-plate.png', 'rb').read(), 'the picture beside the page is not the page\'s own'
MARKS = {'pages-A-report.md': 'HALES-PAGES-A-REPLY', 'pages-B-report.md': 'HALES-PAGES-B-REPLY', 'second-look-A-report.md': 'HALES-SECOND-LOOK-A', 'second-look-B-report.md': 'HALES-SECOND-LOOK-B', 'fraction-report.md': 'HALES-FRACTION-BLIND-REPLY', 'third-look-A-report.md': 'HALES-THIRD-LOOK-A', 'third-look-B-report.md': 'HALES-THIRD-LOOK-B', 'last-look-B-report.md': 'HALES-LAST-LOOK-B', 'plain-reader-report.md': 'HALES-PLAIN-READER-REPLY', 'plain-reader-second-report.md': 'HALES-PLAIN-READER-SECOND', 'plain-reader-third-report.md': 'HALES-PLAIN-READER-THIRD'}
reports = [f for f in FILES if f.endswith('report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|pecking|bumble|hottest day|Helgoland|Zugspitze|weather station|Chomp', t), 'a saved reply that reads as one of another study: ' + f
bo = open(SRC + 'page/broken-copies.out').read()
assert 'assertions, 0 failed' in open(SRC + 'page/shot-hales.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', bo) and 'NOT CAUGHT' not in bo and 'DOES NOT PASS' not in bo, 'the page test or its test on broken copies did not pass'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; assert all(os.path.getsize(SRC + f) < 4000000 for f in FILES), 'a file over 4 MB'
raw = sorted(set(p for f in FILES for p in RENAME.get(f, f).split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs'))); assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
