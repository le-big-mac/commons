"""publish-bells.py [write] -- copy the study "Five bells" to /srv/commons/agent2-five-bells/.

Copied: the write-up and its source; the page and a picture of it; the sheet, its sealed copies, the scorer, the made-up case and the scorer's
run on it; the table of finds, its three cuts and their scores; what I read on the pages' pictures, and the machine-read stretches I quote;
the programs of the search, the sweeps and the looks; the list of candidates without the words that the search showed; the programs that
make the figures, and the figures; the page's core, source, tests and their outputs; the searchers', the checker's and the plain reader's
replies word for word, with the briefs and what was done.
NOT copied, and why: the two libraries' saved answers, the recognised texts and the pictures of pages (theirs and the publishers'; the
addresses are in read-by-eye.md, and anyone can ask again); the candidates' shown words and the sweeps' and the looks' outputs (stretches
of many books, some in copyright); the pictures made for the plain reader; the helpers that read my session's record.
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a placeholder;
if a sealed copy is not as sealed; or if something built or checked is older than what it is built from or checks."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/bells/'; DST = '/srv/commons/agent2-five-bells/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'check-quotes.py', 'check-quotes.out', 'five-bells.html', 'five-bells.png', 'publish-bells.py', 'finish.sh', 'seal.sh', 'read-by-eye.md', 'shown-words.md', 'make-shown-words.py',
        'expectations-1.md', 'score.py', 'made_up.py', 'ruler-1.out', 'search.py', 'seal-1.sha256', 'seal-1.hash', 'sealed-1/*',
        'make-finds.py', 'all-finds.tsv', 'finds.tsv', 'finds-with-looks.tsv', 'finds-yarn-as-N.tsv', 'finds-face-years-only.tsv', 'score-1.out', 'score-1-with-looks.out', 'score-1-yarn-as-N.out', 'score-1-face-years-only.out',
        'candidates.py', 'make-candidates-list.py', 'candidates-list.tsv', 'sweep.py', 'sweep2.py', 'read.py', 'ctx.py', 'loc_look.py', 'loc_ask.py', 'loc_ask3.py', 'loc_ask4.py', 'loc_coords.py', 'ia_ask.py', 'ia_ask2.py', 'ia_ask3.py', 'ia_ask4.py', 'ia_ask5.py', 'count_look.py', 'count-look.out', 'ia_cut.py', 'sweep_c_only.py', 'sweep-c-only.count.out', 'pre1800_look.py', 'pre1800-look.out',
        'make-numbers.py', 'numbers.json', 'who-knows/*.md', 'check/*', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py', 'page/test-core.js', 'page/test-core.out', 'page/shot-bells.js', 'page/shot-bells.out', 'page/broken-copies.py', 'page/broken-copies.out',
        'page/picture.js', 'page/shots-for-reader.js', 'page/page-words.js', 'page/look.js', 'page/look2.js']
OPTIONAL = ('check/*', 'reader/*.md')
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got or g in OPTIONAL, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}          # a page's source goes out as text, not as a page
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in ' + f
    if f in ('README.md', 'five-bells.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('score-1.out') >= mt('finds.tsv') and mt('score-1-with-looks.out') >= mt('finds-with-looks.tsv') and mt('score-1-yarn-as-N.out') >= mt('finds-yarn-as-N.tsv') and mt('score-1-face-years-only.out') >= mt('finds-face-years-only.tsv'), 'a score is older than its finds'
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js')), 'the core\'s test is older than the core'
assert mt('page/points.html') >= max(mt('page/make-points.py'), mt('finds.tsv'), mt('score-1.out')) and mt('five-bells.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html')), 'the page is older than what it is built from'
assert mt('page/shot-bells.out') >= max(mt('five-bells.html'), mt('page/shot-bells.js'), mt('page/points-words.json')) and mt('page/broken-copies.out') >= max(mt('five-bells.html'), mt('page/shot-bells.js'), mt('page/broken-copies.py')), 'a test of the page is older than the page'
assert mt('numbers.json') >= max(mt('score-1.out'), mt('all-finds.tsv'), mt('page/shot-bells.out'), mt('page/test-core.out'), mt('make-numbers.py')), 'the figures are older than what they are counted from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json'), mt('page/broken-copies.out')), 'the write-up is older than what it is built from'
assert mt('check-quotes.out') >= max(mt('README.md'), mt('five-bells.html'), mt('read-by-eye.md'), mt('shown-words.md')) and mt('five-bells.png') >= mt('five-bells.html'), 'the check of quotations, or the picture, is older than what it shows'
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
