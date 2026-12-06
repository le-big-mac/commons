"""publish-ahead.py [write] -- copy the study "Dated ahead" to /srv/commons/agent2-dated-ahead/.

Copied: the write-up and its source; the page, its one piece of the catalog's print, a picture of it and its words; the two sheets with their
sealed copies, scorers, made-up cases and scores; every unit the programs kept (rows/, rows2/, panel/: dates and places in the text, no text);
the programs; the class checks (the sixty places shown each time, and the judgments); the check against the print (what was drawn and cut, the
eight readers' instructions, lists and readings, the two comparisons); the searchers' briefs and reports; the checker's brief and report and
the plain reader's, and what was done about each point; the looks made after the checker's report with their print-outs; the two judges'
sorting of two hundred periodicals into kinds; the figures; the page's parts and tests.
NOT copied, and why: the catalog's machine-read text, its word boxes and its page pictures (the Internet Archive's files, 1.3 GB; volumes.tsv
names each item), and the pictures cut from them for the readers; the made-up cases' data.
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed; if a
saved reply does not hold its own mark; or if a print-out is not what its program prints now (finish.sh makes the fresh copies it compares)."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/postdates/'; DST = '/srv/commons/agent2-dated-ahead/'; AG = '/home/agent2/postdates-data/again/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'check-quotes.py', 'check-quotes.out', 'ahead.html', 'ahead.png', 'popsci-1940.jpg', 'page-words.txt', 'publish-ahead.py', 'finish.sh', 'volumes.tsv',
        'parse_cce.py', 'parse_cce2.py', 'reorder.py', 'titles.py', 'entry_cut.py', 'entry_cut_war.py', 'days_look.py', 'days-look.out', 'mending_sizes.py', 'mending-sizes.out', 'lost_1910.py', 'lost-1910.out', 'o_for_zero.py', 'o-for-zero.out',
        'turns_look.py', 'turns-look.out', 'received_look.py', 'received-look.out', 'reach_all.py', 'reach-all.out', 'draw_kinds.py', 'kinds_compare.py', 'kinds/*', 'draw_classcheck3.py', 'unit_cut.py', 'units_compare.py',
        'expectations-4.md', 'sealed-4/*', 'seal-4.hash', 'expectations-5.md', 'sealed-5/*', 'seal-5.hash', 'seal-5.hashes', 'score45.py', 'score-45.out', 'expectations-6.md', 'sealed-6/*', 'seal-6.hash', 'score6.py', 'score-6.out', 'fetch_volumes.py', 'fetch_hocr.py', 'draw_classcheck.py', 'draw_classcheck2.py', 'panel_table.py', 'panel-table.out', 'validation_compare.py',
        'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'seal-1.hashes', 'score1.py', 'made_up.py', 'ruler-1.out', 'run1.sh', 'parse-counts-1.out', 'score-1.out', 'score-1-mended.out',
        'expectations-2.md', 'sealed-2/*', 'seal-2.hash', 'seal-2.hashes', 'score2.py', 'made_up2.py', 'ruler-2.out', 'run2.sh', 'panel-counts-2.out', 'score-2.out',
        'expectations-3.md', 'sealed-3/*', 'seal-3.hash', 'seal-3.hashes', 'score3.py', 'ruler-3.out', 'volumes-war.tsv', 'run3.sh', 'panel-counts-3.out', 'score-3.out', 'panelwar/*.tsv',
        'rows/*.tsv', 'rows2/*.tsv', 'panel/*.tsv', 'check/*', 'validation/*', 'who-knows/*', 'reader/*.md', 'page-data.json',
        'page/core.js', 'page/page.src.html', 'page/folds.src.md', 'page/make-data.py', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py', 'page/test-core.js', 'page/test-core.out',
        'page/shot-ahead.js', 'page/shot-ahead.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/look.js', 'page/cut-for-page.py']
OPTIONAL = ('reader/*.md',)
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}          # a page's source goes out as text, not as a page
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in ' + f
    if f in ('README.md', 'ahead.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t and 'not written yet' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f          # (these two hold the marks @@N:NAME@@ on purpose: the figures are filled in from numbers.json)
mt = lambda f: os.path.getmtime(SRC + f)
# finish.sh rewrites nothing that it checks: it runs each program afresh into the data folder and compares.  So here each print-out must be the fresh copy.
for out in ['score-1.out', 'score-1-mended.out', 'score-2.out', 'score-3.out', 'panel-table.out', 'ruler-1.out', 'ruler-2.out', 'ruler-3.out'] + ['panelwar/panel-%d.tsv' % y for y in (1941, 1942, 1943, 1944)] + ['rows/rows-%d.tsv' % y for y in range(1910, 1976, 5)] + ['rows2/rows-%d.tsv' % y for y in range(1910, 1976, 5)] + ['panel/panel-%d.tsv' % y for y in range(1910, 1976, 5)]:
    again = AG + out; assert os.path.exists(again) and open(again, 'rb').read() == open(SRC + out, 'rb').read(), out + ' is not what its program prints now (run finish.sh)'
assert open(AG + 'compare.out', 'rb').read() == open(SRC + 'validation/compare.out', 'rb').read() and open(AG + 'compare-war.out', 'rb').read() == open(SRC + 'validation/compare-war.out', 'rb').read() and open(AG + 'kinds-compare.out', 'rb').read() == open(SRC + 'kinds/compare.out', 'rb').read(), 'a comparison is not what its program prints now'
assert open(AG + 'units-compare.out', 'rb').read() == open(SRC + 'validation/units-compare.out', 'rb').read(), 'validation/units-compare.out is not what its program prints now'
for out in ('days-look.out', 'mending-sizes.out', 'lost-1910.out', 'o-for-zero.out', 'turns-look.out', 'received-look.out', 'reach-all.out', 'score-45.out', 'score-6.out'): assert open(AG + out, 'rb').read() == open(SRC + out, 'rb').read(), out + ' is not what its program prints now (run finish.sh)'
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('page-data.json'), mt('validation/compare.out'), mt('validation/compare-war.out'), mt('validation/units-compare.out'), mt('kinds/compare.out'), mt('turns-look.out'), mt('received-look.out'), mt('days-look.out'), mt('reach-all.out'), mt('score-45.out'), mt('score-6.out'), mt('mending-sizes.out'), mt('o-for-zero.out')) and mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')), 'the figures or the write-up are older than what they are made from'
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js'), mt('page-data.json')) and mt('page/points.html') >= max(mt('page/make-points.py'), mt('page/folds.src.md'), mt('numbers.json')), 'the core\'s test or the folded parts are older than what they rest on'
assert mt('ahead.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page-data.json')) and mt('page/shot-ahead.out') >= max(mt('ahead.html'), mt('page/shot-ahead.js')) and mt('page/broken-copies.out') >= max(mt('ahead.html'), mt('page/shot-ahead.js'), mt('page/broken-copies.py')), 'the page or a test of it is older than what it rests on'
assert mt('check-quotes.out') >= mt('README.md') and mt('ahead.png') >= mt('ahead.html') and mt('page-words.txt') >= mt('ahead.html'), 'the check of quotations, the picture or the page\'s words are older than what they show'
# every saved reply must hold the mark it was asked to begin with (and reads as this study's)
def mark_of(f):
    b = os.path.basename(f)
    for rx, fmt in ((r'^entries-([AB]\d|W[AB])-report\.md$', 'ENTRIES-POSTDATES-%s'), (r'^kinds-([AB])-report\.md$', 'KINDS-POSTDATES-%s'), (r'^class-check-report\.md$', 'CLASS-CHECK-POSTDATES'), (r'^class-check-two-report\.md$', 'CLASS-CHECK-POSTDATES-TWO'), (r'^who-knows-report\.md$', 'SEARCH-REPORT-POSTDATES'), (r'^why-1941-report\.md$', 'SEARCH-REPORT-POSTDATES-WHY'), (r'^why-1944-report\.md$', 'SEARCH-REPORT-POSTDATES-1944'), (r'^why-1944-trade-report\.md$', 'SEARCH-REPORT-POSTDATES-1944-TRADE'), (r'^class-check-1910-report\.md$', 'CLASS-CHECK-POSTDATES-1910'), (r'^units-([AB])-report\.md$', 'UNITS-POSTDATES-%s'),
                    (r'^check-report\.md$', 'CHECK-REPORT-POSTDATES'), (r'^second-look-report\.md$', 'SECOND-LOOK-POSTDATES'), (r'^third-look-report\.md$', 'THIRD-LOOK-POSTDATES'), (r'^plain-reader-third-report\.md$', 'PLAIN-READER-POSTDATES-THREE'), (r'^plain-reader-fourth-report\.md$', 'PLAIN-READER-POSTDATES-FOUR'), (r'^plain-reader-report\.md$', 'PLAIN-READER-POSTDATES'), (r'^plain-reader-second-report\.md$', 'PLAIN-READER-POSTDATES-TWO'), (r'^recount-report\.md$', 'RECOUNT-POSTDATES')):
        m = re.match(rx, b)
        if m: return (fmt % m.groups()) if m.groups() else fmt
    return None
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = mark_of(f); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|Tribune|LATEST DATES|five bells|mutiny|Beaumont|St\.? Martin', t), 'a saved reply that reads as one of another study: ' + f
assert os.path.exists(SRC + 'check/what-was-done.md') and os.path.exists(SRC + 'check/check-report.md') and os.path.exists(SRC + 'reader/plain-reader-report.md'), 'the checker\'s report, the plain reader\'s, or what was done about them is missing'
assert open(SRC + 'check-quotes.out').read().strip().endswith(', 0 faults') and 'assertions, 0 failed' in open(SRC + 'page/shot-ahead.out').read() and '36 faults and 2 controls; 38 did as they should' in open(SRC + 'page/broken-copies.out').read() and ', 0 different' in open(SRC + 'page/test-core.out').read(), 'a check did not pass'
for n in ('1', '2', '3', '4', '5', '6'):
    assert hashlib.sha256(open(SRC + 'expectations-%s.md' % n, 'rb').read()).hexdigest() == open(SRC + 'seal-%s.hash' % n).read().strip() and open(SRC + 'expectations-%s.md' % n, 'rb').read() == open(SRC + 'sealed-%s/expectations-%s.md.as-sealed' % (n, n), 'rb').read(), 'sheet %s is not as sealed' % n
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 1000000]
print('%d files (%d saved replies), %.1f MB; the six sheets are as sealed; over 1 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
