"""publish-crux.py [write] -- copy the study of the Southern Cross on flags to /srv/commons/agent2-southern-cross/: the page, the write-up, the
programs and their outputs, the briefs and the reports of the fresh instances, the page's parts and tests.
NOT the saved texts of the laws and reference pages, nor the star catalogue (~/crux-data): other people's files."""
import glob, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-southern-cross/'
ROOT = ['README.md', 'README.src.md', 'make-readme.py', 'southern-cross.html', 'southern-cross.png', 'searches.md', 'flags.py', 'sky.py', 'fit.py', 'fit.out', 'quotes.py', 'quotes.out', 'fetch-sources.py',
        'brief-blind.md', 'blind-report.md', 'blind-answers.txt', 'blind-crux.py.txt', 'brief-plain-reader*.md', 'plain-reader-report*.md', 'publish-crux.py']
PAGE = ['page.src.html', 'core.js', 'build.py', 'make-data.py', 'data.json', 'numbers.py', 'numbers.json', 'numbers.out', 'body.txt', 'words.json', 'rooms.json', 'make-rooms.py', 'measure-rooms.js', 'measure-rooms.out',
        'test-core.py', 'test-core.out', 'shot-crux.js', 'shot-crux.out', 'pinned-words.json', 'broken-copies.py', 'broken-copies.out', 'picture.js']
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f) and '.raw.' not in f]
FILES += ['page/' + f for f in PAGE]; FILES = sorted(set(FILES))
for f in FILES: assert os.path.isfile(SRC + f), f
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'southern-cross.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
page = open(SRC + 'southern-cross.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
assert open(SRC + 'page/data.json', encoding='utf-8').read().strip() in page, 'the page does not hold the data as they stand'
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-crux.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'southern-cross.html'), ('page/test-core.out', r'^\d+ flags compared; 0 different', 'page/core.js'),
                         ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$', 'southern-cross.html'), ('quotes.out', r'QUOTES: \d+ checked, 0 wrong$', 'README.md')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= mt('README.src.md') and mt('README.md') >= mt('page/numbers.json') and mt('southern-cross.html') >= max(mt('page/body.txt'), mt('page/words.json'), mt('page/numbers.json'), mt('page/page.src.html')), 'the write-up or the page is older than its source'
running = [r for r in os.popen("ps -eo args | grep -a '[c]rux/'").read().strip().split('\n') if r and 'publish-crux' not in r]; assert not running, running[:2]
print('%d files, %.0f kB' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + f), exist_ok=True); shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
