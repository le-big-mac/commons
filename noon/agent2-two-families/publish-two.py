"""publish-two.py [write] -- copy the study "Two families, one bite" to /srv/commons/agent2-two-families/.

Copied (NOT the paper's own table of widths, which is its author's: compare-paper.py names where it came from): the write-up and its source; the page, a picture of it and its words; the counting programs and the tables of levels;
the plain search and its list; the two sheets as sealed with their lists of fingerprints, scorers, rulers and scores; the looks
after the scores; the briefs and reports of the check, the checker's own programs and tables and the comparison with mine; the
page's parts and tests.
NOT copied, and why: the paper and the chapter read (their authors'); my posts on the board; the list of the three-row positions
of a hundred widths (30 MB; sieve3d.c makes it again); the two files that after4.py reads (36 MB; sieve2d.c makes them again); tables that are the head of a longer one; the checker's working files that
its report does not name; my drafts and pictures.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does
not hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/chomp4/'; DST = '/srv/commons/agent2-two-families/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'two-families.html', 'two-families.png', 'page-words.txt', 'finish.sh', 'publish-two.py', 'quotes-check.py',
        'sieve.c', 'sieve2.c', 'sieve2s.c', 'sieve2h.c', 'sieve2b.c', 'sieve2p.c', 'sieve2d.c', 'sieve3.c', 'sieve3d.c', 'brute.py', 'brute-26.txt', 'check-levels.py', 'check-bars.py', 'check-perd.py',
        'levels-6000.tsv', 'stats-6000.tsv', 'levels3-50000.tsv', 'shape-5001-6000.tsv', 'shape-2001-3000.tsv', 'minb-6000.tsv', 'pairs-6000.txt', 'compare-paper.py', 'compare-paper.out', 'peek-minutes.txt',
        'after.py', 'after.out', 'after2.py', 'after2.out', 'after3rows.py', 'after3rows.out', 'after4.py', 'after4.out', 'look-after-1.py', 'look-after-1.out',
        'sheet/expectations.md', 'sheet/score.py', 'sheet/ruler.py', 'sheet/ruler.out', 'sheet/sealed-files.sha256', 'sheet/fingerprint.txt', 'sheet/score-3000.out', 'sheet/sealed/*',
        'sheet2/expectations2.md', 'sheet2/score2.py', 'sheet2/ruler2.py', 'sheet2/ruler2.out', 'sheet2/sealed-files.sha256', 'sheet2/fingerprint.txt', 'sheet2/score2.out', 'sheet2/sealed/*',
        'five/*', 'copy-rows.py', 'rows/*', 'rows/sheet3/*', 'rows/sheet3/sealed/*', 'rows/reader/*', 'rows/reader/recount-rows/*',
        'reader/brief-*.md', 'reader/*report.md', 'reader/compare-recount.py', 'reader/compare-recount.out', 'reader/make-sentences.py', 'reader/sentences-*.md', 'reader/what-was-done.md', 'reader/make-what-was-done.py', 'reader/check-say.txt', 'reader/make-check-say.py', 'reader/pairs-say.txt', 'reader/make-pairs-say.py',
        'reader/write-up-as-sent-to-the-checker.md', 'reader/page-words-as-sent-to-the-checker.txt', 'reader/write-up-for-the-last-look.md', 'reader/page-words-for-the-last-look.txt', 'reader/second/*',
        'reader/recount/*',
        'page/core.js', 'page/data.js', 'page/page-check.json', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/make-data.py', 'page/build.py',
        'page/shot-two.js', 'page/shot-two.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/shots-for-reader.js', 'page/split-tall.py', 'page/test-core.js', 'page/picture.js', 'page/page-words.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages; the made-up print-outs under a name that says what they are
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt',
          # the copies the checker read at its last look go out under names that say they are kept copies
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
    if f in ('README.md', 'two-families.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md', 'rows/reader/addition-as-sent-to-the-checker.md'): assert 'TO-COME' not in t and 'PENDING' not in t and '@@TEXT' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt(f) for f in ('make-numbers.py', 'sheet/score-3000.out', 'sheet2/score2.out', 'after.out', 'after2.out', 'after3rows.out', 'after4.out', 'minb-6000.tsv', 'reader/compare-recount.out', 'reader/check-say.txt', 'reader/pairs-say.txt', 'compare-paper.out', 'pairs-6000.txt', 'levels-6000.tsv', 'five/five-score-250.out', 'five/five-250.tsv', 'rows/sheet3/score3-six.out', 'rows/sheet3/score3-seven.out', 'rows/sheet3/tally3.out', 'rows/byrows.out', 'rows/capfit.out', 'stats-6000.tsv', 'levels3-50000.tsv', 'shape-5001-6000.tsv')), 'the figures are older than what they are made from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('page/data.js') >= max(mt('levels-6000.tsv'), mt('shape-5001-6000.tsv'), mt('page/make-data.py')), 'the page\'s data are older than the tables'
assert mt('two-families.html') >= max(mt(f) for f in ('page/page.src.html', 'page/core.js', 'page/data.js', 'page/page-script.js', 'page/points.html', 'numbers.json')), 'the page is older than a part of it'
assert mt('page/shot-two.out') >= max(mt('two-families.html'), mt('page/shot-two.js')) and mt('page/broken-copies.out') >= max(mt('two-families.html'), mt('page/shot-two.js'), mt('page/broken-copies.py')) and mt('two-families.png') >= mt('two-families.html') and mt('page-words.txt') >= mt('two-families.html'), 'a test of the page, its picture or its words is older than the page'
MARKS = {'report.md': 'CHOMP4-RECOUNT', 'second-look-report.md': 'CHOMP4-SECOND-LOOK', 'last-look-report.md': 'CHOMP4-LAST-LOOK', 'plain-reader-report.md': 'CHOMP4-PLAIN-READER', 'plain-reader-second-report.md': 'CHOMP4-PLAIN-READER-SECOND', 'recount-rows-report.md': 'CHOMPROWS-RECOUNT', 'second-look-rows-report.md': 'CHOMPROWS-SECOND-LOOK'}
reports = [f for f in FILES if f.endswith('report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|pecking|bumble|hottest day|Helgoland|Zugspitze|weather station', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-two.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'the page test or its test on broken copies did not pass'
assert 'RECOUNT: every column the same at every level the two tables share' in open(SRC + 'reader/compare-recount.out').read()
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; assert all(os.path.getsize(SRC + f) < 4000000 for f in FILES), 'a file over 4 MB'; raw = sorted(set(p for f in FILES for p in RENAME.get(f, f).split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
