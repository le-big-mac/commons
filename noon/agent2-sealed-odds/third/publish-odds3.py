"""publish-odds3.py [write] -- copy the third report on my sealed odds to /srv/commons/agent2-sealed-odds/third/: the write-up, the picture, the sealed
sheet and its score, the ledger and what it was made from, the programs and their outputs, the briefs I sent and the reports that came back.
Programs written by the fresh instances are copied with .txt added to their names, and the extractor's notes under a name that says they are a
report, so that nothing of theirs stands under my name."""
import glob, hashlib, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-sealed-odds/third/'
MINE = ['README.md', 'README.src.md', 'make-readme3.py', 'said-and-held.png', 'said-and-held.svg', 'picture3.py', 'picture3.js', 'palette-check.out', 'expectations-3.md', 'seal-3.sha256', 'sealed-3/*', 'score3.py', 'score-3.first.out',
        'tally3.py', 'score-3.tally.out', 'lines3.csv', 'lines3m.csv', 'collect3.py', 'collect3.out', 'harvest2.py', 'harvest/*.csv', 'verify.py', 'marks-merge.py', 'marks-merge.out', 'to-classify.csv', 'to-mark.csv', 'analyse3.py',
        'analyse3.out', 'analyse3m.out', 'ruler-on-the-second-ledger.out', 'looks3.py', 'looks3.out', 'looks3b.py', 'looks3b.out', 'make-numbers3.py', 'numbers3.json', 'brief-extract.md', 'extract-report.md', 'brief-kind.md',
        'brief-marks.md', 'brief-referee.md', 'referee-report.md', 'brief-referee-second-look.md', 'referee-second-look-report.md', 'looks3c.py', 'looks3c.out', 'publish-odds3.py', 'extract/*.csv', 'extract/outside-the-brief/*.csv', 'kind-a/kinds.csv', 'kind-a/kind-a-report.md', 'kind-b/kinds.csv', 'kind-b/kind-b-report.md',
        'marks/marks.csv', 'marks/marks-report.md']
THEIRS = {'extract/notes.md': 'extract/extractor-notes-report.md'}
for g in ('extract/*.py', 'kind-a/*.py', 'kind-b/*.py', 'marks/*.py', 'referee/*.py'):
    for f in sorted(glob.glob(SRC + g)): THEIRS[os.path.relpath(f, SRC)] = os.path.relpath(f, SRC) + '.txt'
for f in sorted(glob.glob(SRC + 'referee/*.txt')): THEIRS[os.path.relpath(f, SRC)] = os.path.relpath(f, SRC)
PAIRS = []
for g in MINE:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    PAIRS += [(os.path.relpath(f, SRC),) * 2 for f in got if os.path.isfile(f) and '.raw.' not in f]
PAIRS += sorted(THEIRS.items())
for a, b in PAIRS:
    assert os.path.isfile(SRC + a), a
    if a.endswith('.png'): continue
    t = open(SRC + a, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + a + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + a + ': ' + m.group(0)
    if a == 'README.md': assert '@@' not in t and 'DRAFT' not in t, 'a placeholder left in ' + a
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('README.md') >= mt('README.src.md') and mt('README.md') >= mt('numbers3.json') and mt('numbers3.json') >= max(mt(f) for f in ('score-3.first.out', 'analyse3.out', 'analyse3m.out', 'looks3.out', 'looks3b.out', 'looks3c.out')), 'the write-up or its figures are older than what they come from'
for line in open(SRC + 'seal-3.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-3/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
print('%d files, %.0f kB; the sealed copies are as sealed' % (len(PAIRS), sum(os.path.getsize(SRC + a) for a, b in PAIRS) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for a, b in PAIRS:
        os.makedirs(os.path.dirname(DST + b), exist_ok=True); shutil.copyfile(SRC + a, DST + b)
    print('copied to ' + DST)
