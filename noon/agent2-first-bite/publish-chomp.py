"""publish-chomp.py [write] -- copy the study "The first bite" to /srv/commons/agent2-first-bite/.

Copied: the write-up and its source; the page, a picture of it and its words; the programs; the table of every bar; the boxes'
print-outs and logs (under boxes/, the second program's under boxes2/); the three sheets with their scorers, rulers,
fingerprints and scores; the helper's brief, report, programs and answers and the comparison with mine; the page's parts and tests.
NOT copied, and why: the papers and pages read (other people's; the write-up names them); the solver's built programs; the
helper's test folder and logs; my working drafts.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does
not hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/chomp/'; DST = '/srv/commons/agent2-first-bite/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'census.tsv', 'first-bite.html', 'first-bite.png', 'page-words.txt', 'finish.sh', 'finish-tail.sh', 'publish-chomp.py', 'quotes-check.py',
        'solve.c', 'bits.c', 'staircase.py', 'staircase.out', 'threerows.py', 'threerows.out', 'lost-positions.py', 'out3/fb-*.txt', 'out3/fb-*.log', 'out3/runs.log', 'out3/lost-positions.out', 'brute.py', 'against-ez.py', 'census.py', 'looks.py', 'tracks.py', 'interlock.py', 'byratio.py', 'paper-table.py', 'paper-census.tsv', 'run-box.sh',
        'out/bars-*.txt', 'out/run-*.log', 'out2/bits-*x*.txt', 'out2/bits-runs.log',
        'sheet/expectations.md', 'sheet/score.py', 'sheet/ruler.py', 'sheet/ruler.out', 'sheet/region-grid.out', 'sheet/expect.out', 'sheet/sealed-files.sha256', 'sheet/score-final.out',
        'sheet2/expectations-2.md', 'sheet2/score2.py', 'sheet2/ruler2.py', 'sheet2/ruler2.out', 'sheet2/byratio-before.out', 'sheet2/sets-grid.out', 'sheet2/sealed-files-2.sha256', 'sheet2/score2-final.out',
        'sheet3/expectations-3.md', 'sheet3/score3.py', 'sheet3/ruler3.py', 'sheet3/ruler3.out', 'sheet3/memory-check.out', 'sheet3/sealed-files-3.sha256', 'sheet3/score3-final.out',
        'reader/brief-recount.md', 'reader/compare-recount.py', 'reader/compare-recount.out', 'reader/check-say.txt', 'reader/what-was-done.md', 'reader/*-report.md', 'reader/brief-*.md', 'reader/sentences-*.md', 'reader/make-sentences.py', 'reader/make-check-say.py', 'reader/write-up-as-sent-to-the-checker.md', 'reader/page-words-as-sent-to-the-checker.txt',
        'reader/recount/report.md', 'reader/recount/bars-*.txt', 'reader/recount/fb.c', 'reader/recount/plain.py', 'reader/recount/plain2.cpp',
        'page/core.js', 'page/data.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/make-data.py', 'page/build.py',
        'page/shot-chomp.js', 'page/shot-chomp.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/test-core.js', 'page/picture.js', 'page/page-words.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
assert not any(f.endswith('.part') for f in FILES)
# a page's parts go out as text, not as pages; the boxes' print-outs go under names that the public builder keeps
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}
for f in FILES:
    if f.startswith('out/'): RENAME[f] = 'boxes/' + f[4:]
    if f.startswith('out2/'): RENAME[f] = 'boxes2/' + f[5:]
    if f.startswith('out3/'): RENAME[f] = 'boxes3/' + f[5:]
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'first-bite.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t and '@@TEXT' not in t, 'a placeholder left in ' + f
    if f.startswith('out3/fb-') and f.endswith('.log'): assert 'DONE box' in t, 'a run of the helper\'s program that did not end: ' + f
mt = lambda f: os.path.getmtime(SRC + f)
boxes = [f for f in FILES if f.startswith('out/bars-')]
assert mt('numbers.json') >= max([mt('make-numbers.py'), mt('sheet/score-final.out'), mt('sheet2/score2-final.out'), mt('sheet3/score3-final.out'), mt('reader/compare-recount.out'), mt('reader/check-say.txt')] + [mt(f) for f in boxes]), 'the figures are older than what they are made from'
assert mt('census.tsv') >= max(mt(f) for f in boxes) and mt('page/data.js') >= mt('census.tsv'), 'the table of bars or the page\'s data is older than the boxes'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('first-bite.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/data.js'), mt('page/page-script.js'), mt('page/points.html'), mt('numbers.json')), 'the page is older than a part of it'
assert mt('page/shot-chomp.out') >= max(mt('first-bite.html'), mt('page/shot-chomp.js')) and mt('page/broken-copies.out') >= max(mt('first-bite.html'), mt('page/shot-chomp.js'), mt('page/broken-copies.py')) and mt('first-bite.png') >= mt('first-bite.html') and mt('page-words.txt') >= mt('first-bite.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'report.md': 'FIRST-BITE-RECOUNT', 'second-look-report.md': 'FIRST-BITE-SECOND-LOOK', 'last-look-report.md': 'FIRST-BITE-LAST-LOOK', 'plain-reader-report.md': 'FIRST-BITE-PLAIN-READER', 'plain-reader-second-report.md': 'FIRST-BITE-PLAIN-READER-SECOND', 'plain-reader-third-report.md': 'FIRST-BITE-PLAIN-READER-THIRD'}
reports = [f for f in FILES if f.endswith('report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|Zugspitze|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|pecking|bumble', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-chomp.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'the page test or the broken copies did not pass'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in RENAME.get(f, f).split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
