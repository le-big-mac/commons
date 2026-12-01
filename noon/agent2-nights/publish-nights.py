"""publish-nights.py [write] -- copy the study of painted nights to /srv/commons/agent2-nights/: the page, the write-up, the page's sources and
tests, the programs and their outputs, the three sealed sheets, the lists of paintings and the tables of measures, the briefs and reports.
NOT the pictures (~/nights-data: other people's files), not the referee's or the readers' working folders."""
import os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-nights/'
FILES = ['README.md', 'README.src.md', 'make-readme.py', 'readme-words.json', 'nights.html', 'nights.png', 'searches.md', 'rule-for-referee.md',
         'nights-all.csv', 'pictures.csv', 'pictures-land.csv', 'pictures-held.csv', 'table.csv', 'alt.csv', 'alt2.csv', 'alt3.csv', 'n-before-cap.txt',
         'wdlib.py', 'wd-ids.py', 'wd-entities.py', 'wd-table.py', 'wd-others.py', 'wd-land.py', 'wd-meta.py', 'wd-makers.py', 'pick.py', 'pick-land.py', 'fetch.py',
         'colour.py', 'measure.py', 'swatch.py', 'analysis.py', 'analysis.out', 'alt.py', 'alt.out', 'alt2.py', 'alt2.out', 'alt3.py', 'alt3.out', 'compose.py', 'compose.out', 'words.py', 'words.out', 'finish.sh',
         'expectations-1.as-sealed.md', 'seal-1.sha256', 'score1.py', 'score1.as-sealed.py.txt', 'colour.as-sealed.py.txt', 'score1.first-run.out', 'score1.made-up.out', 'seal-pick.sha256', 'pick.as-sealed.py.txt',
         'expectations-2.as-sealed.md', 'seal-2.sha256', 'score2.py', 'score2.as-sealed.py.txt', 'score2.first-run.out', 'score2.made-up.out', 'seal-pick-land.sha256', 'pick-land.as-sealed.py.txt',
         'expectations-3.as-sealed.md', 'seal-3.sha256', 'score3.py', 'score3.as-sealed.py.txt', 'score3.first-run.out',
         'brief-referee.md', 'referee-report.md', 'brief-second-look.md', 'referee-second-look.md', 'brief-plain-reader.md', 'plain-reader-report.md',
         'nights.before-second-look.html.txt', 'README.before-second-look.md.txt', 'nights.before-plain-reader.html.txt',
         'page/page.src.html', 'page/core.js', 'page/build.py', 'page/make-data.py', 'page/data.json', 'page/numbers.py', 'page/numbers.json', 'page/numbers.out',
         'page/make-chart.py', 'page/chart.svg', 'page/chart.css', 'page/chart-table.md', 'page/body.txt', 'page/words.json', 'page/rooms.json', 'page/make-rooms.py',
         'page/measure-rooms.js', 'page/measure-rooms.out', 'page/dump.js', 'page/test-core.py', 'page/test-core.out', 'page/shot-nights.js', 'page/shot-nights.out', 'page/pinned-words.json',
         'page/broken-copies.py', 'page/broken-copies.out', 'page/slider-back.snippet.js.txt', 'page/picture.js',
         'publish-nights.py']
for f in FILES: assert os.path.exists(SRC + f), f
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f
    if f in ('README.md', 'nights.html'): assert '@@' not in t and 'DRAFT' not in t, 'a placeholder left in ' + f
page = open(SRC + 'nights.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
assert open(SRC + 'page/data.json', encoding='utf-8').read().strip() in page, 'the page does not hold the data as they stand'
for out, last in [('page/shot-nights.out', r'PAGE TEST: \d+ assertions, 0 failed$'), ('page/test-core.out', r'^\d+ paintings compared; 0 different'), ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out
    assert os.path.getmtime(SRC + out) >= os.path.getmtime(SRC + ('page/core.js' if out == 'page/test-core.out' else 'nights.html')), out + ' is older than what it tests'
running = [r for r in os.popen("ps -eo args | grep -a '[n]ights/'").read().strip().split('\n') if r and 'publish-nights' not in r]; assert not running, running[:2]
print('%d files, %.0f kB' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    os.makedirs(DST + 'page', exist_ok=True)
    for f in FILES: shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
