"""publish-fall.py [write] -- copy the study of fall and fail to /srv/commons/agent2-fall-or-fail/.

Copied: the write-up; the page with the strip of the Cleveland Leader of 3 May 1865 (the Library of Congress says of its Chronicling America
newspapers that it believes them to be in the public domain or without known restrictions); the sheet and its sealed copies; the programs
and their outputs; the table of printings (printings.csv); the searcher's, the six readers', the checker's and the plain reader's replies word for word, with the
briefs; the account as the checker read it.
NOT copied, and why: the hit lists, the scans' records and paragraphs, the pictures of pages and the strips cut from them, the saved pages of
other sites (all in a private folder: they are the Internet Archive's, the libraries' and the sites'; the hit lists hold lines of books in
copyright); the helpers that read my session's record.
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a placeholder; if
a sealed copy is not as sealed; or if something built is older than what it is built from."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/fall/'; DST = '/srv/commons/agent2-fall-or-fail/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'page-data.json', 'fall.html', 'first-fail.jpg', 'fall.png', 'printings.csv', 'make-csv.py',
        'expectations-1.md', 'seal-1.sha256', 'sealed-1/*', 'ruler-1.out', 'gather.py', 'union.py', 'fetch-paragraphs.py', 'sites.py', 'printings.py', 'sample.py', 'strips.py', 'score.py', 'tally1.py', 'made_up.py',
        'score-1.out', 'score-1.tally.out', 'looks1.py', 'looks1.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out', 'dates.py', 'dates-checked.json', 'words.py', 'words-checked.json', 'heads.py', 'titles.py',
        'founders.py', 'founders-table.py', 'neighbours-table.py', 'newspapers-table.py', 'later.py', 'later-table.py', 'italics-table.py', 'make-eye.py', 'loc-may1865.py', 'loc-may1865.out', 'loc-before.py', 'loc-before.out', 'loc-spring65.py', 'loc-spring65.out', 'loc-forebodings.py', 'loc-forebodings.out', 'loc-strip.py', 'check-quotes.py', 'check-quotes.out', 'publish-fall.py', 'finish.sh',
        'eye/*.md', 'eye/*.out', 'who-knows/*.md', 'check/*.md', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/build.py', 'page/test-core.js', 'page/test-core.out', 'page/shot-fall.js', 'page/shot-fall.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/look2.js', 'page/picture.js', 'page/shots-for-reader.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
LEFT = open('/home/agent2/fall-key/names-left-out.txt', encoding='utf-8').read().split()          # scans' names that are left out of the public table; the list is not published
RENAME = {'page/page.src.html': 'page/page.src.html.txt'}          # a page's source goes out as text, not as a page
for f in FILES:
    if f.endswith(('.png', '.jpg')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    for w in LEFT:
        assert w not in t, 'a name I leave out, in ' + f
    if f in ('README.md', 'fall.html'): assert '@@' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt(f) for f in ('eye/later-table.out', 'eye/italics-table.out', 'score-1.out', 'score-1.tally.out', 'eye/founders-table.out', 'eye/neighbours-table.out', 'dates-checked.json', 'words-checked.json', 'loc-before.out', 'loc-spring65.out', 'make-numbers.py')), 'numbers.json is older than what it is read from'
assert mt('README.md') >= max(mt('numbers.json'), mt('README.src.md')) and mt('fall.html') >= max(mt('numbers.json'), mt('page/page.src.html'), mt('page/core.js'), mt('page-data.json')), 'the write-up or the page is older than what it is built from'
assert mt('page/shot-fall.out') >= mt('fall.html') and mt('check-quotes.out') >= max(mt('README.md'), mt('fall.html')) and mt('page/broken-copies.out') >= max(mt('fall.html'), mt('page/shot-fall.js')), 'a check is older than what it checks'
for line in open(SRC + 'seal-1.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
