"""publish-winter.py [write] -- copy the study "Soul, not heart" (a line that goes around as Victor Hugo's) to
/srv/commons/agent2-winter-on-my-head/.

Copied: the write-up and its source; the page, its four pictures of print, a picture of it and its words; the programs of the looks and
their print-outs; the figures; the quotation list, its check and the check's trial; the readers' briefs and reports and what was done;
the page's parts and tests; and, under sheets/, the four sealed sheets of expectations with their gatherers, scorers, rulers,
fingerprints and print-outs, and my three readings.
NOT copied, and why: the answers of the two collections as they came and the texts of the scans (other people's; the kept answers
also hold this machine's network address and uploaders' addresses); the leaves' pictures from which the print was cut (the cuts are
copied); the checker's own working files; the pictures taken for the plain reader.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does not hold
its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/hugo/'; DST = '/srv/commons/agent2-winter-on-my-head/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'winter.html', 'winter.png', 'print-1879.png', 'print-1891.png', 'print-1876.png', 'print-1876-heading.png', 'pictures.sh', 'page-words.txt', 'finish.sh', 'publish-winter.py',
        'joiners2.py', 'joiners2_eye.py', 'first_but.py', 'tribune_letters.py', 'life_in_paris.py', 'page_text.py', 'loose_look.py', 'looks.py', 'look_pages.py', 'widen.py', 'looks/*.out', 'check-quotes.py', 'quotes-used.txt', 'quotes-check.out', 'quotes-trial.py', 'quotes-trial.out', 'reader/*.md',
        'page/core.js', 'page/data.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/cut-print.py', 'page/stack-print.py', 'page/build.py',
        'page/shot-winter.js', 'page/shot-winter.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/shots-for-reader.js', 'page/look.js']
# the sheets: the sealed files (each working file is its sealed copy to the byte: finish.sh compares them), the print-outs, the readings
SHEETS = ['expectations-1.draft.md', 'expectations-1.md', 'expectations-2.md', 'expectations-3.md', 'expectations-4.md', 'gather1.py', 'gather2.py', 'gather3.py', 'gather4.py', 'score1.py', 'score2.py', 'score3.py', 'score4.py',
          'made_up1.py', 'made_up2.py', 'made_up3.py', 'made_up4.py', 'ruler-1.out', 'ruler-2.out', 'ruler-3.out', 'ruler-4.out', 'count_only.py', 'ask.py', 'sealed-1.sha256', 'sealed-2.sha256', 'sealed-3.sha256', 'sealed-4.sha256',
          'score-1.out', 'score-2.out', 'score-3.out', 'score-4.out', 'gather-A.out', 'gather-B.out', 'gather-2.out', 'gather-3.out', 'gather-3b.out', 'gather-4.out', 'reading-1.md', 'reading-2.md', 'reading-3.md']
LIST += SHEETS
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}
RENAME.update((f, 'sheets/' + f) for f in SHEETS)
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + f
    if f in ('README.md', 'winter.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max([mt('make-numbers.py'), mt('joiners2.py'), mt('joiners2_eye.py')] + [mt(f) for f in ('score-1.out', 'score-2.out', 'score-3.out', 'score-4.out', 'gather-A.out', 'gather-4.out')] + [mt(os.path.relpath(f, SRC)) for f in glob.glob(SRC + 'looks/*.out')]), 'the figures are older than a print-out'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('winter.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/data.js'), mt('page/page-script.js'), mt('page/points.html')), 'the page is older than a part of it'
assert mt('page/shot-winter.out') >= max(mt('winter.html'), mt('page/shot-winter.js')) and mt('page/broken-copies.out') >= max(mt('winter.html'), mt('page/shot-winter.js'), mt('page/broken-copies.py')) and mt('winter.png') >= mt('winter.html') and mt('page-words.txt') >= mt('winter.html'), 'a test of the page, its picture or its words are older than the page'
assert mt('quotes-check.out') >= max(mt('README.src.md'), mt('page/folds.src.md'), mt('page/page.src.html'), mt('quotes-used.txt'), mt('check-quotes.py')) and mt('quotes-trial.out') >= max(mt('check-quotes.py'), mt('quotes-trial.py'), mt('quotes-used.txt')), 'the quotation check or its trial is older than the words'
MARKS = {'check-report.md': 'CHECK-REPORT-HUGO', 'second-look-report.md': 'SECOND-LOOK-HUGO', 'third-look-report.md': 'THIRD-LOOK-HUGO', 'plain-reader-report.md': 'PLAIN-READER-HUGO', 'plain-reader-second-report.md': 'PLAIN-READER-SECOND-HUGO'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|discs|Huber|capsule|Chapman|Webster|Sumner', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-winter.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read() and ': 0 not found' in open(SRC + 'quotes-check.out').read() and '14 planted and 1 control; 15 did as they should' in open(SRC + 'quotes-trial.out').read(), 'a check did not pass'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
