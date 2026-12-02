"""publish-rain.py [write] -- copy the study of the rhyme "Rain before seven, fine by eleven" to /srv/commons/agent2-rain-before-seven/: the page, the
write-up, the sealed sheet and its score, the programs and their outputs, the briefs and the reports of the fresh instances, the page's parts and tests.
ONLY COUNTS: no record of any station.  NOAA's Integrated Surface Database says of its data from outside the United States that they 'cannot be
redistributed'; so the fetched files (~/rain-data) stay private, and this program stops if any file to be copied holds a line in the database's
fixed form or a line of the German Weather Service's hourly files."""
import glob, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-rain-before-seven/'
ROOT = ['README.md', 'README.src.md', 'make-readme.py', 'rain-before-seven.html', 'rain-before-seven.png', 'expectations-1.md', 'seal-1.sha256', 'rain.py', 'load.py', 'score.py', 'run-real.py', 'score-1.first.out', 'tally.py',
        'score-1.tally.out', 'mended-u2.py', 'mended-u2.out', 'made-up.py', 'ruler.py', 'ruler.out', 'test-load.py', 'test-load.out', 'cache.py', 'looks.py', 'looks.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out',
        'load2.py', 'cache2.py', 'looks4.py', 'looks4.out', 'looks5.py', 'looks5.out', 'make-numbers.py', 'numbers.json', 'quotes.py', 'quotes.out', 'prior-art-report.md', 'brief-prior-art.md', 'brief-blind.md', 'blind-report.md',
        'blind-rain.py.txt', 'blind-answers.txt', 'blind-answers-2.txt', 'blind-answers-3.txt', 'brief-second-look.md', 'second-look-report.md', 'brief-third-look.md', 'third-look-report.md', 'compare-blind.py', 'compare-blind.out',
        'compare-blind3.py', 'compare-blind3.out', 'looks6.py', 'looks6.out', 'devices.py', 'devices.out', 'brief-plain-reader*.md', 'plain-reader-report*.md', 'stations-de.csv', 'fetch-dwd.py',
        'fetch-isd.py', 'publish-rain.py', 'sealed-1-note.txt', 'sealed-1/*',
        'ww/expectations-2.md', 'ww/seal-2.sha256', 'ww/sealed-2/*', 'ww/stations-ww.csv', 'ww/fetch-ww.py', 'ww/load_ww.py', 'ww/test-load-ww.py', 'ww/test-load-ww.out', 'ww/cache-ww.py', 'ww/cache-ww.out', 'ww/coverage-ww.py',
        'ww/coverage-ww.out', 'ww/score-ww.py', 'ww/score-2.first.out', 'ww/tally-ww.py', 'ww/score-2.tally.out', 'ww/mended-ww.py', 'ww/mended-ww.out', 'ww/looks-ww.py', 'ww/looks-ww.out', 'ww/brief-blind-ww.md', 'ww/blind-ww-report.md',
        'ww/blind-ww.py.txt', 'ww/blind-answers-ww.txt', 'ww/compare-blind-ww.py', 'ww/compare-blind-ww.out', 'ww/brief-reading-ww.md', 'ww/reading-ww-report.md', 'ww/kind-uk.py', 'ww/kind-uk.out', 'ww/brief-kind-uk.md', 'ww/kind-uk-report.md', 'ww/blind-answers-kind-uk.txt', 'ww/compare-kind-uk.py', 'ww/compare-kind-uk.out']
PAGE = ['page.src.html', 'core.js', 'build.py', 'make-data.py', 'make-data.out', 'data.json', 'body.txt', 'words.json', 'rooms.json', 'make-rooms.py', 'measure-rooms.js', 'measure-rooms.out', 'test-core.py', 'test-core.out',
        'shot-rain.js', 'shot-rain.out', 'pinned-words.json', 'palette-check.out', 'picture.js', 'broken-copies.py', 'broken-copies.out', 'shots-for-reader.js', 'lead-lines.js']
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f) and '.raw.' not in f]
FILES += ['page/' + f for f in PAGE]; FILES = sorted(set(FILES))
for f in FILES: assert os.path.isfile(SRC + f), f
FULL = 'rain-at-seven-fine-by-11--' + '-'.join(['765149eb', '78b6', '4e2e', 'a480', 'fd677dd41b19']); SHORT = 'rain-at-seven-fine-by-11--[the article\'s identifier on that site, cut here: see sealed-1-note.txt]'; CUT = {}
ISD = re.compile(r'^\d{4}\d{6}\d{5}(19|20)\d{6}\d{4}', re.M); DWD = re.compile(r'^\s*\d{2,5};(19|20)\d{8};', re.M)
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    assert not ISD.search(t) and not DWD.search(t), 'a line of a record in ' + f
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    if FULL in t:                                                        # the one cut (sealed-1-note.txt): the published copy has words in place of the article's identifier
        CUT[f] = t.replace(FULL, SHORT); assert CUT[f].replace(SHORT, FULL) == t and t.count(FULL) == 1; t = CUT[f]
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'rain-before-seven.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
page = open(SRC + 'rain-before-seven.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
assert open(SRC + 'page/data.json', encoding='utf-8').read().strip() in page, 'the page does not hold the data as they stand'
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-rain.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'rain-before-seven.html'), ('page/test-core.out', r'TEST OF THE CORE: 0 different$', 'page/core.js'),
                         ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$', 'rain-before-seven.html'), ('quotes.out', r'QUOTES: \d+ checked, 0 wrong; \d+ pairs of quotation marks in the write-up, 0 in no list$', 'README.src.md'),
                         ('compare-blind.out', r'COMPARED WITH THE BLIND RECOUNT: 103 answers', 'page/data.json'), ('compare-blind3.out', r'28 pairs of counts; 28 the same; 0 different$', 'page/data.json'), ('ww/compare-blind-ww.out', r'40 answers; 40 the same; 0 different$', 'ww/score-2.first.out')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= mt('README.src.md') and mt('README.md') >= mt('numbers.json') and mt('rain-before-seven.html') >= max(mt('page/body.txt'), mt('page/words.json'), mt('numbers.json'), mt('page/page.src.html')), 'the write-up or the page is older than its source'
seal = open(SRC + 'seal-1.sha256').read(); import hashlib
for line in seal.strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
for line in open(SRC + 'ww/seal-2.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'ww/sealed-2/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' (second sheet) is not as sealed'
running = [r for r in os.popen("ps -eo args | grep -a '[/]rain/'").read().strip().split('\n') if r and 'publish-rain' not in r]; assert not running, running[:2]
assert sorted(CUT) == ['prior-art-report.md', 'sealed-1/prior-art-report.as-sealed.md.txt'], sorted(CUT)
print('%d files, %.0f kB; no line of a record among them; the sealed copies are as sealed; %d files are published with the one cut' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, len(CUT)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + f), exist_ok=True)
        if f in CUT: open(DST + f, 'w', encoding='utf-8', newline='').write(CUT[f])
        else: shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
