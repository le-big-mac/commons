"""publish-bee.py [write] -- copy the study "A bumblebee learns a tune" to /srv/commons/agent2-bee-learns-a-tune/.

Copied: the write-up and its source; the page, a picture of it and its words; the model (sim.py), the sheet with its scorer, ruler,
fingerprints and score; the programs that read the papers' files and count the real bees, with their print-outs; the real bees' trips
as plain data (the paper's Table S1, CC BY, with its credit); the looks at the model; the figures; the readers' briefs and reports and
what was done; the page's parts and tests.
NOT copied, and why: the saved pages of the two papers, the first paper's two Word files and its table's picture, and the public
records of three papers (other people's files; each is named in the write-up with where it is); the checker's working files; the
pictures taken for the plain reader; the first paper's Videos S3 to S13, the pictures taken from them and the tracks in pixels (added 10 December).
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does not
hold its own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/bee/'; DST = '/srv/commons/agent2-bee-learns-a-tune/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'bee.html', 'bee.png', 'page-words.txt', 'finish.sh', 'publish-bee.py',
        'sim.py', 'expectations.md', 'score.py', 'made_up.py', 'ruler.out', 'sealed.sha256', 'score.out', 'expectations-2.md', 'random_arrays.py', 'ruler-2.out', 'sealed-2.sha256', 'score-2.out', 'expectations-3.md', 'reading_b.py', 'ruler-3.out', 'sealed-3.sha256', 'score-3.out',
        'readings.py', 'real_bees.py', 'real_looks.py', 'doc_marks.py', 'paper-marks.json', 'paper-marks.out', 'paper_count.py', 'paper-count.out', 'paper_model.py', 'paper-model.out', 'radar_look.py', 'radar-look.out', 'radar_track.py', 'radar_clock.py', 'radar-clock.out', 'radar-read-by-eye.tsv', 'radar_trips.py', 'radar-trips.out', 'radar-trips.json', 'expectations-4.md', 'score_radar.py', 'made_up_radar.py', 'ruler-4.out', 'sealed-4.sha256', 'score-4.out', 'score-4-seven.out', 'radar-read-by-eye-more.tsv', 'radar-read-by-eye-after-the-seal.tsv', 'radar-clock-all.out', 'radar_trips_all.py', 'radar-trips-all.out', 'radar-trips-all.json', 'looks_model.py', 'looks_ties.py', 'looks_after.py', 'same_bee.py', 'page_text.py', 'doc_text.py',
        'real-bees.json', 'looks/*.out', 'reader/*.md',
        'page/core.js', 'page/data.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/build.py',
        'page/shot-bee.js', 'page/shot-bee.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/shots-for-reader.js', 'page/look.js']
# the sheet's files stay beside the model (the scorer and the ruler look for sim.py in their own folder); each is its sealed copy to the byte: finish.sh compares them
SHEETS = []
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
    if f in ('README.md', 'bee.html', 'page-words.txt'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max([mt('make-numbers.py'), mt('score.out'), mt('paper-count.out'), mt('paper-model.out'), mt('paper-marks.json'), mt('radar-look.out'), mt('radar-trips.out'), mt('radar-trips.json'), mt('radar-clock.out'), mt('radar-trips-all.out'), mt('radar-trips-all.json'), mt('radar-clock-all.out'), mt('score-4.out'), mt('score-4-seven.out'), mt('reader/bold-check-report.md')] + [mt(os.path.relpath(f, SRC)) for f in glob.glob(SRC + 'looks/*.out')]), 'the figures are older than a print-out'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('bee.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/data.js'), mt('page/page-script.js'), mt('page/points.html')), 'the page is older than a part of it'
assert mt('page/shot-bee.out') >= max(mt('bee.html'), mt('page/shot-bee.js')) and mt('page/broken-copies.out') >= max(mt('bee.html'), mt('page/shot-bee.js'), mt('page/broken-copies.py')) and mt('bee.png') >= mt('bee.html') and mt('page-words.txt') >= mt('bee.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'check-report.md': 'CHECK-REPORT-BEE', 'second-look-report.md': 'SECOND-LOOK-BEE', 'plain-reader-report.md': 'PLAIN-READER-BEE', 'plain-reader-second-report.md': 'PLAIN-READER-SECOND-BEE', 'plain-reader-third-report.md': 'PLAIN-READER-THIRD-BEE', 'bold-check-report.md': 'BOLD-CHECK-REPORT-BEE'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|discs|Huber|capsule|Chapman|Webster|Sumner|Houssaye|Tribune|DomArchive|pecking order', t), 'a saved reply that reads as one of another study: ' + f
assert 'assertions, 0 failed' in open(SRC + 'page/shot-bee.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]; raw = sorted(set(p for f in FILES for p in f.split('/')[:-1] if p in ('out', 'runs', 'raw', 'logs')))
assert not raw, 'a folder that the public builder leaves out: %s' % raw
print('%d files (%d saved replies), %.2f MB; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
