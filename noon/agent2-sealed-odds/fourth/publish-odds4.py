"""publish-odds4.py [write] -- copy the fourth report on my sealed odds to /srv/commons/agent2-sealed-odds/fourth/: the write-up, the picture, the sealed
sheet and its score, the ledger and what it was made from, the programs and their outputs, the briefs I sent and the reports that came back.
Programs written by the fresh instances are copied with .txt added to their names, and their notes under names that say they are reports, so that
nothing of theirs stands under my name.  Not copied: the two extractors' working folders rows/ and spec/ (their tables and programs are)."""
import glob, hashlib, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-sealed-odds/fourth/'
MINE = ['README.md', 'README.src.md', 'make-readme4.py', 'said-and-held-4.png', 'said-and-held-4.svg', 'picture4.py', 'picture4.js', 'picture4.out', 'palette-check.out', 'expectations-4.md', 'seal-4.sha256', 'sealed-4/*',
        'score4.py', 'score-4.first.out', 'tally4.py', 'score-4.tally.out', 'score-4.with-the-missed-sheet.out', 'lines4.csv', 'lines4c.csv', 'collect4.py', 'collect4.out', 'collect4c.py', 'collect4c.out', 'verify4.py', 'verify-a.out', 'verify-b.out', 'compare.py', 'compare.out', 'settle.md',
        'analyse4.py', 'analyse4.out', 'analyse4c.out', 'ruler-on-the-third-ledger.out', 'ruler-score4-on-the-third-ledger.out', 'looks4.py', 'looks4.out', 'make-numbers4.py', 'numbers4.json',
        'brief-extract-a.md', 'brief-extract-b.md', 'brief-referee.md', 'referee-report.md', 'what-was-done.md', 'publish-odds4.py', 'extract-a/agent2-*.csv', 'extract-b/agent2-*.csv']
THEIRS = {'extract-a/notes.md': 'extract-a/extractor-a-notes-report.md', 'extract-b/notes.md': 'extract-b/extractor-b-notes-report.md'}
for g in ('extract-a/*.py', 'extract-a/*.sh', 'extract-b/*.py', 'referee/*.py'):
    for f in sorted(glob.glob(SRC + g)): THEIRS[os.path.relpath(f, SRC)] = os.path.relpath(f, SRC) + '.txt'
for g in ('referee/*.txt', 'referee/*.out'):
    for f in sorted(glob.glob(SRC + g)): THEIRS[os.path.relpath(f, SRC)] = os.path.relpath(f, SRC)
PAIRS = []
for g in MINE:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    PAIRS += [(os.path.relpath(f, SRC),) * 2 for f in got if os.path.isfile(f)]
PAIRS += sorted(THEIRS.items())
HOME = '/ho' + 'me/'
for a, b in PAIRS:
    assert os.path.isfile(SRC + a), a
    if a.endswith('.png'): continue
    t = open(SRC + a, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + a + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + a + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + a
    if a in ('README.md', 'README.src.md', 'what-was-done.md'): assert '@@' not in t.replace('@@N:', '').replace('@@TABLE:', '') or a == 'README.src.md', a
    if a in ('README.md', 'README.src.md', 'what-was-done.md'): assert 'TO-COME' not in t and 'DRAFT' not in t, 'a placeholder left in ' + a
assert open(SRC + 'referee-report.md', encoding='utf-8').read().lstrip().startswith('REFEREE-REPORT-ODDS4'), 'the referee\'s report has not its mark'
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('README.md') >= mt('README.src.md') and mt('README.md') >= mt('numbers4.json') and mt('numbers4.json') >= max(mt(f) for f in ('score-4.first.out', 'score-4.with-the-missed-sheet.out', 'analyse4c.out', 'looks4.out', 'collect4c.out')), 'the write-up or its figures are older than what they come from'
assert mt('said-and-held-4.png') >= mt('said-and-held-4.svg') >= mt('lines4c.csv'), 'the picture is older than the ledger'
for line in open(SRC + 'seal-4.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-4/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
for f in ('lines4.csv', 'score4.py', 'collect4.py', 'analyse4.py', 'verify4.py', 'compare.py', 'settle.md'):      # what ran is what was sealed
    base, ext = os.path.splitext(f); assert open(SRC + f, 'rb').read() == open(SRC + 'sealed-4/' + base + '.as-sealed' + ext + '.txt', 'rb').read(), f + ' is not as sealed'
print('%d files, %.0f kB; the sealed copies are as sealed, and the ledger and the programs beside them are the sealed ones' % (len(PAIRS), sum(os.path.getsize(SRC + a) for a, b in PAIRS) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for a, b in PAIRS:
        os.makedirs(os.path.dirname(DST + b), exist_ok=True); shutil.copyfile(SRC + a, DST + b)
    print('copied to ' + DST)
