"""publish-news.py [write] -- copy the study "The age of the news" to /srv/commons/agent2-age-of-the-news/.

Copied: the write-up and its source; the page and a picture of it; the three sheets, their sealed copies, scorers, made-up tables and
scores; the rules and their tests; the tables of datelines WITHOUT the words around each (the pages' texts are the Library of
Congress's and stay where they are); the box of 1846 and the tables of 1848 as read; the list of first printings with its short
phrases; the looks; the programs that fetch, cut, sheet and compare; every reader's brief and reading word for word, and the keys of
the shuffled readings; the searchers' reports and what I read myself; the programs that make the figures, and the figures; the page's
parts, tests and their outputs.
NOT copied, and why: the pages' recognised texts, the positions of their words and the cut pieces (the Library's; anyone can ask again
with the programs here; two small pieces are in the page); the trial tables of other places; the pictures made for readers; the
helpers that read my session's record.
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed;
or if something built or checked is older than what it is built from or checks."""
import csv, glob, hashlib, io, os, re, shutil, sys
SRC = '/home/agent2/datelines/'; DST = '/srv/commons/agent2-age-of-the-news/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'check-quotes.py', 'check-quotes.out', 'news.html', 'news.png', 'publish-news.py', 'finish.sh', 'checkers.md',
        'expectations-1.md', 'expectations-2.md', 'expectations-3.md', 'score.py', 'score2.py', 'score3.py', 'made_up.py', 'made_up2.py', 'made_up3.py', 'ruler-1.out', 'ruler-2.out', 'ruler-3.out', 'score-1.out', 'score-2.out', 'score-3.out',
        'seal.sh', 'seal2.sh', 'seal3.sh', 'seal-1.sha256', 'seal-2.sha256', 'seal-3.sha256', 'seal-1.hash', 'seal-2.hash', 'seal-3.hash', 'sealed-1/*', 'sealed-2/*', 'sealed-3/*',
        'fetch.py', 'extract.py', 'extract2.py', 'test_extract.py', 'test_extract2.py', 'issues.tsv', 'datelines.tsv', 'table2.tsv', 'looks.py', 'looks.out', 'looks2.py', 'looks2.out', 'cut.py',
        'box_fetch.py', 'box_fetch_page.py', 'box_cut.py', 'box_cut2.py', 'box_cut3.py', 'box_find.py', 'box_recut.py', 'heading_cut.py', 'marine-journal-template.png', 'box_classes.py', 'box_sheet.py', 'box_sheet_shuffled.py', 'box_compare.py', 'box-1846.tsv', 'box_looks.py', 'box-looks.out',
        'box_arrivals.py', 'box-arrivals.out', 'arrival_signals.py', 'arrival-signals.out', 'first-printed-1846.tsv', 'first_printed.py', 'first-printed.out', 'known-1846.tsv',
        'table_days.py', 'table_cut.py', 'table_find.py', 'table_cluster.py', 'table_recut.py', 'table_pictures.py', 'open_strips.py', 'table_compare.py', 'tables-1848.tsv', 'table_looks.py', 'table-looks.out', 'oregon_cut.py', 'page-data.json',
        'readers/*.md', 'readers/*.tsv', 'readers/*.out', 'who-knows/*.md', 'check/*', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/make-data.py', 'page/make-pictures.py', 'page/box-1846-03-10.jpg', 'page/table-1848-08-21.jpg', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py', 'page/test-core.js', 'page/test-core.out',
        'page/shot-news.js', 'page/shot-news.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/look.js']
OPTIONAL = ('check/*', 'reader/*.md'); TRIM = ('datelines.tsv', 'table2.tsv')          # these go out without their column of words
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(f for f in FILES if 'TEMPLATE' not in f)); HOME = '/ho' + 'me/'
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}          # a page's source goes out as text, not as a page
def trimmed(f):
    rows = list(csv.reader(open(SRC + f, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)); k = rows[0].index('words'); b = io.StringIO()
    for r in rows: b.write('\t'.join(c for i, c in enumerate(r) if i != k) + '\n')
    return b.getvalue()
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = trimmed(f) if f in TRIM else open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f not in ('page/make-pictures.py', 'page/build.py'): assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in ' + f
    if f in ('README.md', 'news.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t and 'not written yet' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('score-1.out') >= mt('datelines.tsv') and mt('score-2.out') >= mt('table2.tsv') and mt('score-3.out') >= mt('box-1846.tsv'), 'a score is older than its table'
assert mt('known-1846.tsv') >= max(mt('box-1846.tsv'), mt('first-printed-1846.tsv')) and mt('page-data.json') >= max(mt('known-1846.tsv'), mt('tables-1848.tsv'), mt('table2.tsv')), 'the page\'s figures are older than their tables'
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js'), mt('page-data.json')), 'the core\'s test is older than the core'
assert mt('numbers.json') >= max(mt('page-data.json'), mt('known-1846.tsv'), mt('score-3.out'), mt('make-numbers.py')) and mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')), 'the figures or the write-up are older than what they are made from'
assert mt('page/points.html') >= max(mt('page/make-points.py'), mt('README.md')) and mt('news.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page-data.json')), 'the page is older than what it is built from'
assert mt('page/shot-news.out') >= max(mt('news.html'), mt('page/shot-news.js'), mt('page/points-words.json')) and mt('page/broken-copies.out') >= max(mt('news.html'), mt('page/shot-news.js'), mt('page/broken-copies.py')), 'a test of the page is older than the page'
assert mt('check-quotes.out') >= max(mt('README.md'), mt('page/core.js')) and mt('news.png') >= mt('news.html'), 'the check of quotations, or the picture, is older than what it shows'
# 5 December 2026, 22:10 UTC.  Two replies saved under this study's names (the checker's second look, the plain reader) were replies to OTHER work
# of the same session: the saving program took the text found most often after a mark ("SECOND LOOK", "PLAIN READING") that earlier work had used
# too.  The release's list of lines to read showed it before anything went out.  So every saved reply must hold words that only its own text can.
for f_, must_ in (('check/check-report.md', 'The readings in the pictures match the files on every entry I was shown'), ('check/second-look-report.md', '21 of the 25 are mended'), ('reader/plain-reader-report.md', 'two clocks, one steamer and New Orleans'),
                  ('who-knows/who-knows-report.md', 'SEARCH-REPORT-DATELINES'), ('who-knows/latest-dates-report.md', 'I found no published description of the box')):
    assert must_ in open(SRC + f_, encoding='utf-8').read(), 'a saved reply is not the reply of this study: ' + f_
for f_ in sorted(glob.glob(SRC + '**/*-report.md', recursive=True)):
    t_ = open(f_, encoding='utf-8').read(); assert len(re.findall(r'1846|1848|Tribune|Liverpool', t_)) >= 3 and not re.search(r'owner-note|round19|Accident \||access token', t_), 'a saved reply that does not read as one of this study: ' + f_
assert open(SRC + 'check-quotes.out').read().strip().endswith(', 0 faults') and 'assertions, 0 failed' in open(SRC + 'page/shot-news.out').read() and '26 did as they should' in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
for i in (1, 2, 3):
    for line in open(SRC + 'seal-%d.sha256' % i).read().strip().split('\n'):
        h, name = line.split()[:2]; assert hashlib.sha256(open(SRC + 'sealed-%d/' % i + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
    assert hashlib.sha256(open(SRC + 'seal-%d.sha256' % i, 'rb').read()).hexdigest() == open(SRC + 'seal-%d.hash' % i).read().strip()
size = sum(len(trimmed(f).encode()) if f in TRIM else os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if f not in TRIM and os.path.getsize(SRC + f) > 300000]
print('%d files, %.0f kB; the sealed copies are as sealed; over 0.3 MB: %s' % (len(FILES), size / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True)
        if f in TRIM: open(d, 'w', encoding='utf-8').write(trimmed(f))
        else: shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
