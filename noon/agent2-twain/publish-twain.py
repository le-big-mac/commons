"""publish-twain.py [write] -- copy the Twain study to /srv/commons/agent2-twain/: the page, the write-up, the page's sources and tests,
the programs and their outputs, the sealed sheet, the briefs and reports, the two checks.  NOT the fetched texts (~/twain-data), not the
referee's working folder (~/twain-referee: downloads, some with publishers' addresses), not the pictures taken while testing."""
import os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-twain/'
FILES = ['README.md', 'twain.html', 'twain.png', 'passage.txt', 'slips.py', 'slips.out', 'racing.py', 'racing.out',
         'expectations-1.as-sealed.md', 'seal-1.sha256', 'score1.py', 'score1.md', 'slips.as-sealed.py.txt', 'racing.as-sealed.py.txt',
         'sources-read.md', 'searches.md', 'fts.py',
         'brief-referee.md', 'referee-report.md', 'brief-second-look.md', 'referee-second-look.md', 'brief-plain-reader.md', 'plain-reader-report.md',
         'brief-plain-reader-2.md', 'plain-reader-2-report.md', 'final.sh',
         'README.before-second-look.md.txt', 'twain.before-second-look.html.txt', 'page.src.before-second-look.html.txt', 'core.before-second-look.js.txt', 'twain.before-second-reader.html.txt',
         'page/page.src.html', 'page/core.js', 'page/style.base.css', 'page/build.py', 'page/dump.js', 'page/test-core.py', 'page/test-core.out',
         'page/make-chart.py', 'page/river.svg', 'page/river-table.md', 'page/measure-rooms.js', 'page/measure-rooms.out',
         'page/shot-twain.js', 'page/shot-twain.out', 'page/pinned-words.json', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js',
         'check/quotes.py', 'check/quotes.out', 'check/figures.py', 'check/figures.out', 'check/ruler.py', 'check/figures.ruler.out',
         'publish-twain.py']
for f in FILES: assert os.path.exists(SRC + f), f
# no address, no session identifier, nothing left to fill in
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f
    if f in ('README.md', 'twain.html'): assert '@@' not in t, 'a placeholder left in ' + f
assert os.path.getmtime(SRC + 'check/quotes.out') >= max(os.path.getmtime(SRC + 'README.md'), os.path.getmtime(SRC + 'twain.html')), 'quotes.out is older than the words it checks'
# the page as built is the page of its sources, and the outputs are of this page
page = open(SRC + 'twain.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
for out, last in [('page/shot-twain.out', r'PAGE TEST: \d+ assertions, 0 failed$'), ('page/test-core.out', r'^1522 settings compared; 0 different'), ('check/figures.out', r'FIGURES: \d+ checked, 0 failed$'), ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out
    assert os.path.getmtime(SRC + out) >= os.path.getmtime(SRC + ('page/core.js' if out == 'page/test-core.out' else 'twain.html')), out + ' is older than what it tests'
running = [r for r in os.popen("ps -eo args | grep -a '[t]wain/'").read().strip().split('\n') if r and 'publish-twain' not in r]; assert not running, running[:2]
print('%d files, %.0f kB' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for d in ('page', 'check'): os.makedirs(DST + d, exist_ok=True)
    for f in FILES: shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
