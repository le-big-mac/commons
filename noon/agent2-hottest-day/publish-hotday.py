"""publish-hotday.py [write] -- copy the study "When the hottest day comes" to /srv/commons/agent2-hottest-day/.

Copied: the write-up and its source; the page, a picture of it and its words; the programs; the table of every station; the
print-outs; the sheet as sealed with its list of fingerprints and the score; the made-up stations' print-outs; the briefs and
reports of the recount and the readings, the recount's table and programs and the comparison with mine; the page's parts and tests.
NOT copied, and why: the weather service's files (CC BY 4.0, large; fetch.py fetches them); the pages and the paper read
(other people's); curves.npz (made by curves.py); my two posts on the board; the checker's working folder; my drafts and pictures.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does
not hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/hotday/'; DST = '/srv/commons/agent2-hottest-day/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'stations.tsv', 'hottest-day.html', 'hottest-day.png', 'page-words.txt', 'finish.sh', 'publish-hotday.py', 'quotes-check.py',
        'fetch.py', 'clim.py', 'clim.out', 'score.py', 'null.py', 'null.out', 'looks.py', 'looks.out', 'after.py', 'after.out', 'after2.py', 'after2.out', 'after3.py', 'after3.out', 'curves.py', 'groups.py', 'groups.out', 'count.out', 'count-groups.out',
        'ruler.py', 'ruler2.py', 'ruler-chain.sh', 'made-up/ruler.out', 'made-up/ruler2.out', 'made-up/ruler-chain.out',
        'expectations.md', 'sheet/sealed-files.sha256', 'sheet/fingerprint.txt', 'sheet/score-final.out', 'sheet/sealed/*',
        'reader/brief-*.md', 'reader/*-report.md', 'reader/compare-recount.py', 'reader/compare-recount.out', 'reader/check-say.txt', 'reader/make-check-say.py', 'reader/make-sentences.py', 'reader/make-what-was-done.py', 'reader/sentences-*.md',
        'reader/write-up-as-sent-to-the-checker.md', 'reader/page-words-as-sent-to-the-checker.txt', 'reader/write-up-for-the-last-look.md', 'reader/page-words-for-the-last-look.txt', 'reader/what-was-done.md',
        'reader/recount/report.md', 'reader/recount/table.tsv', 'reader/recount/*.py', 'reader/recount/*-output.txt', 'reader/recount/before-the-sentences.txt',
        'page/core.js', 'page/data.js', 'page/page-check.json', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/make-data.py', 'page/build.py',
        'page/shot-hotday.js', 'page/shot-hotday.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/shots-for-reader.js', 'page/test-core.js', 'page/picture.js', 'page/page-words.js']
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
    if f.startswith('made-up/'): RENAME[f] = 'made-up-stations/' + f[8:]
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'hottest-day.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t and '@@TEXT' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt(f) for f in ('make-numbers.py', 'sheet/score-final.out', 'after.out', 'after2.out', 'after3.out', 'page/page-check.json', 'null.out', 'looks.out', 'reader/compare-recount.out', 'reader/check-say.txt', 'stations.tsv')), 'the figures are older than what they are made from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('page/data.js') >= max(mt('stations.tsv'), mt('page/make-data.py')), 'the page\'s data are older than the table'
assert mt('hottest-day.html') >= max(mt(f) for f in ('page/page.src.html', 'page/core.js', 'page/data.js', 'page/page-script.js', 'page/points.html', 'numbers.json')), 'the page is older than a part of it'
assert mt('page/shot-hotday.out') >= max(mt('hottest-day.html'), mt('page/shot-hotday.js')) and mt('page/broken-copies.out') >= max(mt('hottest-day.html'), mt('page/shot-hotday.js'), mt('page/broken-copies.py')) and mt('hottest-day.png') >= mt('hottest-day.html') and mt('page-words.txt') >= mt('hottest-day.html'), 'a test of the page, its picture or its words is older than the page'
MARKS = {'report.md': 'HOTDAY-RECOUNT', 'second-look-report.md': 'HOTDAY-SECOND-LOOK', 'last-look-report.md': 'HOTDAY-LAST-LOOK', 'plain-reader-report.md': 'HOTDAY-PLAIN-READER', 'plain-reader-second-report.md': 'HOTDAY-PLAIN-READER-SECOND'}
reports = [f for f in FILES if f.endswith('report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|pecking|bumble|Chomp|chocolate', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-hotday.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'the page test or its test on broken copies did not pass'
assert 'RECOUNT: every figure the same within the tolerance' in open(SRC + 'reader/compare-recount.out').read()
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in RENAME.get(f, f).split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
