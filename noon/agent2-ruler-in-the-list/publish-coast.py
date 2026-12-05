"""publish-coast.py [write] -- copy the study "The ruler in the list" to /srv/commons/agent2-ruler-in-the-list/.

Copied: the write-up and its source; the page and a picture of it; the sheet, its sealed copies, the scorer, the made-up case and the scorer's
run on it; the programs that read the shoreline, cut it into countries and measure it, with their tests; the two lists as parsed and the
measurement; the looks; the programs that make the figures, and the figures; the page's core, source, tests and their outputs; the
searcher's, the checker's and the plain reader's replies word for word, with the briefs, the recount and what was done; my reading of
Mandelbrot's pages.
NOT copied, and why: the shoreline and the map (public, and anyone may fetch them: their addresses are in the write-up; 160 MB unpacked);
the file of the cutting (34 MB; label.py makes it again); the saved copies of the lists and of the other sources (other people's; their
addresses are in the write-up); the pictures of the cutting and those made for the plain reader; the helpers that read my session's record.
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a placeholder;
if a sealed copy is not as sealed; or if something built or checked is older than what it is built from or checks."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/coast/'; DST = '/srv/commons/agent2-ruler-in-the-list/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'check-quotes.py', 'check-quotes.out', 'ruler.html', 'ruler.png', 'publish-coast.py', 'finish.sh', 'seal.sh', 'read-by-eye.md',
        'expectations-1.md', 'score.py', 'made_up.py', 'ruler-1.out', 'seal-1.sha256', 'seal-1.hash', 'sealed-1/*', 'score-1.out',
        'dividers.py', 'gshhg.py', 'label.py', 'label-totals.json', 'measure.py', 'lists.py', 'lists.json', 'measure.json', 'test_dividers.py', 'test_dividers.out', 'test_measure.py', 'test_measure.out', 'look_labels.py',
        'looks1.py', 'looks1.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out', 'make-numbers.py', 'numbers.json', 'page-data.json',
        'who-knows/*.md', 'check/*', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/build.py', 'page/test-core.js', 'page/test-core.out', 'page/shot-coast.js', 'page/shot-coast.out', 'page/broken-copies.py', 'page/broken-copies.out',
        'page/picture.js', 'page/shots-for-reader.js', 'page/page-words.js', 'page/look.js']
OPTIONAL = ('check/*', 'reader/*.md')
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
RENAME = {'page/page.src.html': 'page/page.src.html.txt'}          # a page's source goes out as text, not as a page
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in ' + f
    if f in ('README.md', 'ruler.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt('score-1.out'), mt('measure.json'), mt('make-numbers.py')) and mt('page-data.json') >= mt('make-numbers.py') and mt('score-1.out') >= mt('measure.json'), 'the figures are older than what they are made from'
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js'), mt('page-data.json')), 'the core\'s test is older than the core or the data'
assert mt('ruler.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page-data.json'), mt('numbers.json')), 'the page is older than what it is built from'
assert mt('page/shot-coast.out') >= max(mt('ruler.html'), mt('page/shot-coast.js')) and mt('page/broken-copies.out') >= max(mt('ruler.html'), mt('page/shot-coast.js'), mt('page/broken-copies.py')), 'a test of the page is older than the page'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json'), mt('page/shot-coast.out'), mt('page/broken-copies.out'), mt('looks1.out'), mt('looks2.out'), mt('looks3.out')), 'the write-up is older than what it is built from'
assert mt('check-quotes.out') >= max(mt('README.md'), mt('ruler.html')) and mt('ruler.png') >= mt('ruler.html'), 'the check of quotations, or the picture, is older than what it shows'
assert open(SRC + 'check-quotes.out').read().strip().endswith('; 0 found in no saved source'), 'a quotation is not accounted for'
for line in open(SRC + 'seal-1.sha256').read().strip().split('\n'):
    h, name = line.split()[:2]
    if name.endswith('.as-sealed'): assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
assert hashlib.sha256(open(SRC + 'seal-1.sha256', 'rb').read()).hexdigest() == open(SRC + 'seal-1.hash').read().strip()
big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
