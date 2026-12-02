"""publish-wear.py [write] -- copy the study of worn tables to /srv/commons/agent2-worn-tables/: the page, the write-up, the two sealed sheets with
their addenda and everything as sealed, the lists of scans, every measured page (tones-1.csv, tones-2.csv), the programs and their outputs, the
briefs and the reports of the fresh instances, the keys of the contact sheets, the page's parts and tests.
NOT the Internet Archive's pictures or page texts (~/wear-data), not the contact sheets (~/wear-referee: they are made of those pictures), not
the saved texts of Newcomb, Benford, Scott and Fasli, and the conservators' site."""
import glob, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-worn-tables/'
ROOT = ['README.md', 'README.src.md', 'make-readme.py', 'worn-tables.html', 'worn-tables.png', 'searches.md', 'prior-art-report.md', 'figures.py', 'figures.out',
        'brief-*.md', 'referee-report-1.md', 'referee-report-2.md', 'referee-second-look.md', 'referee-third-look.md', 'sealed-2-note.txt', 'families-plan.md', 'leaves-2e.csv', 'ink-1.csv', 'ink-2.csv', 'plain-reader-report*.md', 'chain-class-*.md',
        'expectations-1.md', 'expectations-2.md', 'expectations-2.addendum.md', 'expectations-2.addendum-b.md', 'seal-*.sha256',
        'candidates.csv', 'candidates-2.csv', 'candidates-3.csv', 'candidates-23.csv', 'tables.csv', 'tables-23.csv', 'plan-test.csv', 'plan-23.csv', 'set-test.txt', 'set-23.txt',
        'tones-1.csv', 'tones-2.csv', 'copies-1.csv', 'copies-1.txt', 'anchors-*.csv', 'confirmed-*.txt', 'class-again-1.txt', 'class-m1ends-2.txt', 'eye-2.csv', 'need-s2.csv', 'need-s2e.csv',
        '*.out', '*.py', 'sealed-1/*', 'sealed-2/*', 'sealed-2a/*', 'sealed-2b/*', 'keys/*.csv']
PAGE = ['page.src.html', 'core.js', 'build.py', 'make-data.py', 'add-fresh.py', 'data.json', 'numbers.py', 'numbers2.py', 'numbers-m.py', 'numbers-s2.py', 'numbers.json', 'numbers.out', 'numbers-s2.out',
        'make-chart.py', 'chart.svg', 'chart-table.md', 'body.txt', 'words.json', 'rooms.json', 'make-rooms.py', 'measure-rooms.js', 'measure-rooms.out', 'test-core.py', 'test-core.out',
        'shot-wear.js', 'shot-wear.out', 'pinned-words.json', 'broken-copies.py', 'broken-copies.out', 'look.js', 'chart-shot.js', 'preview.js', 'body.before-referee-2.txt', 'core.before-referee.js.txt']
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got or g.startswith('plain-reader'), 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES += ['page/' + f for f in PAGE + ['picture.js']]; FILES = sorted(f for f in set(FILES) if not (f.startswith('plain-reader') and '.raw.' in f) and f != 'publish-wear.py' or f == 'publish-wear.py')
for f in FILES: assert os.path.isfile(SRC + f), f
assert not [f for f in FILES if '.raw.' in f and f.startswith('referee')] and not [f for f in FILES if 'draft' in f or 'before-sheet2' in f or 'first-pass' in f]
ENDS = ('.md', '.py', '.csv', '.txt', '.out', '.sha256', '.html', '.png', '.json', '.js', '.svg'); assert all(f.endswith(ENDS) for f in FILES), [f for f in FILES if not f.endswith(ENDS)]
FULL = 'scribetteu10.euston' + chr(64) + 'archive.org'; SHORT = 'scribetteu10.euston'; CUT = {}       # one scanning station's name, written in the Archive's catalogue as a mail address: cut (sealed-2-note.txt)
import hashlib
SEAL2 = dict(reversed(l.split('  ', 1)) for l in open(SRC + 'seal-2.sha256').read().strip().split('\n'))
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    if FULL in t:
        assert t.count(FULL) == 1 and f in ('candidates-2.csv', 'candidates-23.csv', 'sealed-2/candidates-2.as-sealed.csv.txt', 'sealed-2/candidates-23.as-sealed.csv.txt'), f
        CUT[f] = t.replace(FULL, SHORT); assert CUT[f].replace(SHORT + ',', FULL + ',', 1) == t or CUT[f].replace(SHORT, FULL, 1) == t
        if f.startswith('sealed-2/'): assert hashlib.sha256(open(SRC + f, 'rb').read()).hexdigest() == SEAL2[os.path.basename(f)], 'the sealed file is not the sealed one: ' + f
        t = CUT[f]
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'worn-tables.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
page = open(SRC + 'worn-tables.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
assert open(SRC + 'page/data.json', encoding='utf-8').read().strip() in page, 'the page does not hold the data as they stand'
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-wear.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'worn-tables.html'), ('page/test-core.out', r'^\d+ copies compared; 0 different', 'page/core.js'),
                         ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$', 'worn-tables.html'), ('figures.out', r'FIGURES: \d+ checked, 0 wrong$', 'README.md')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= mt('README.src.md') and mt('README.md') >= mt('page/numbers.json') and mt('worn-tables.html') >= max(mt('page/body.txt'), mt('page/words.json'), mt('page/numbers.json'), mt('page/page.src.html')), 'the write-up or the page is older than its source'
running = [r for r in os.popen("ps -eo args | grep -a '[w]ear/'").read().strip().split('\n') if r and 'publish-wear' not in r]; assert not running, running[:2]
assert len(CUT) == 4, sorted(CUT)
print('%d files, %.0f kB' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + f), exist_ok=True)
        if f in CUT: open(DST + f, 'w', encoding='utf-8', newline='').write(CUT[f])
        else: shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
