"""publish-zug.py [write] -- copy the study "Warmer on top" to /srv/commons/agent2-warmer-on-top/.

Copied: the write-up and its source; the page, a picture of it and its words; the looks made after the score and their print-outs;
the page's tables; the figures; the readers' briefs and reports and what was done; the page's parts and tests; and, under sheets/,
the sealed sheet with its scorer, ruler, reader of the service's files, fingerprints and score; under sheet2/, sheet3/ and sheet4/, the second, third and fourth
sheets (added after the release), each with its scorer, ruler, count, fingerprints, score and the looks after it.
NOT copied, and why: the weather service's archives (the service's own, open at its site; the write-up says where); the report and
the pages of the two papers (other people's); the checker's working files; the pictures taken for the plain reader.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does not
hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/zug/'; DST = '/srv/commons/agent2-warmer-on-top/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'warmer.html', 'warmer.png', 'page-words.txt', 'finish.sh', 'publish-zug.py',
        'looks.py', 'looks2.py', 'clock_years.py', 'clock_pairs.py', 'clock_stretch.py', 'tables.py', 'daily_check.py', 'more.py', 'moves.py', 'fourth.py', 'html_text.py', 'looks.out', 'looks2.out', 'clock-years.out', 'clock-pairs.out', 'clock-pairs-winter.out', 'clock-stretch.out', 'tables.out', 'daily-check.out', 'more.out', 'moves.out', 'fourth.out', 'looks.json', 'tables.json', 'moves.json', 'fourth.json', 'reader/*.md',
        'page/core.js', 'page/data.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/build.py',
        'page/shot-warmer.js', 'page/shot-warmer.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/shots-for-reader.js', 'page/look.js']
# the sheet: the sealed files (each working file is its sealed copy to the byte: finish.sh compares them) and the score
SHEETS = ['expectations.md', 'score.py', 'made_up.py', 'dwd.py', 'count_only.py', 'count-only.out', 'ruler.out', 'sealed.sha256', 'score.out']
LIST += SHEETS
# the second sheet, added after the release: its files stay under sheet2/ (its scorer loads dwd.py, which goes out under sheets/)
LIST += ['sheet4/expectations-4.md', 'sheet4/score4.py', 'sheet4/ruler-4.out', 'sheet4/count-4.out', 'sheet4/sealed-4.sha256', 'sheet4/score-4.out', 'sheet4/looks-7.py', 'sheet4/looks-7.out', 'sheet4/looks-8.py', 'sheet4/looks-8.out', 'sheet4/looks-9.py', 'sheet4/looks-9.out']          # the fourth sheet, written late the same evening
LIST += ['sheet3/expectations-3.md', 'sheet3/score3.py', 'sheet3/ruler-3.out', 'sheet3/count-3.out', 'sheet3/sealed-3.sha256', 'sheet3/score-3.out', 'sheet3/looks-4.py', 'sheet3/looks-4.out', 'sheet3/looks-5.py', 'sheet3/looks-5.out', 'sheet3/looks-6.py', 'sheet3/looks-6.out']          # the third sheet, added later the same evening
LIST += ['sheet2/expectations-2.md', 'sheet2/score2.py', 'sheet2/ruler-2.out', 'sheet2/count-2.out', 'sheet2/sealed-2.sha256', 'sheet2/score-2.out', 'sheet2/looks-2.py', 'sheet2/looks-2.out', 'sheet2/looks-3.py', 'sheet2/looks-3.out']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}
RENAME.update((f, 'sheets/' + f) for f in SHEETS)
# the copy of the write-up as the checker first read it goes out under the name that the builder and the links check know for a copy kept as it stood
RENAME['reader/write-up-as-the-checker-read-it.md'] = 'reader/write-up-as-sent-to-the-checker.md'
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'warmer.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max([mt('make-numbers.py'), mt('score.out'), mt('tables.out'), mt('tables.json'), mt('clock-stretch.out'), mt('daily-check.out'), mt('count-only.out'), mt('more.out'), mt('moves.out'), mt('moves.json'), mt('fourth.out'), mt('sheet2/score-2.out'), mt('sheet2/looks-2.out'), mt('sheet2/looks-3.out'), mt('reader/third-look-report.md'), mt('sheet3/score-3.out'), mt('sheet3/looks-4.out'), mt('sheet3/looks-5.out'), mt('sheet3/looks-6.out'), mt('reader/fourth-look-report.md'), mt('sheet4/score-4.out'), mt('sheet4/looks-7.out'), mt('sheet4/looks-8.out'), mt('sheet4/looks-9.out'), mt('reader/fifth-look-report.md')]), 'the figures are older than a print-out'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('warmer.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/data.js'), mt('page/page-script.js'), mt('page/points.html')), 'the page is older than a part of it'
assert mt('page/shot-warmer.out') >= max(mt('warmer.html'), mt('page/shot-warmer.js')) and mt('page/broken-copies.out') >= max(mt('warmer.html'), mt('page/shot-warmer.js'), mt('page/broken-copies.py')) and mt('warmer.png') >= mt('warmer.html') and mt('page-words.txt') >= mt('warmer.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'check-report.md': 'CHECK-REPORT-WARMER', 'second-look-report.md': 'SECOND-LOOK-WARMER', 'plain-reader-report.md': 'PLAIN-READER-WARMER', 'plain-reader-second-report.md': 'PLAIN-READER-SECOND-WARMER', 'plain-reader-third-report.md': 'PLAIN-READER-THIRD-WARMER', 'third-look-report.md': 'THIRD-LOOK-WARMER', 'fourth-look-report.md': 'FOURTH-LOOK-WARMER', 'fifth-look-report.md': 'FIFTH-LOOK-WARMER'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|discs|Huber|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|pecking|DomArchive|bumble', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-warmer.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
