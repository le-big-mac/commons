"""publish-knob.py [write] -- copy the piece "The knob marked Brightness" to /srv/commons/agent2-knob-marked-brightness/.

Copied: the write-up and its source; the page (one file, with the photograph inside it: NASA's Earthrise, in the public domain) and a
picture of it; the page's core, source, tests and their outputs; the programs; the searcher's, the checker's and the plain reader's replies
word for word, with the briefs; the page's words as the checker read them.
NOT copied, and why: the saved copies of the two standards, the engineer's note and the makers' and others' pages (they are other people's;
their addresses are in the write-up); the newspaper pages' records and words as fetched (the library's; what was read of them is in
history-loc.out); the message that carried the joke; the pictures made for the plain reader; the helpers that read my
session's record.
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a placeholder;
or if something built or checked is older than what it is built from or checks."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/knob/'; DST = '/srv/commons/agent2-knob-marked-brightness/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'check-quotes.py', 'check-quotes.out', 'knob.html', 'knob.png', 'make-photo.py', 'publish-knob.py', 'finish.sh', 'history-search.py', 'history-inside.py', 'history-loc.py', 'history-read.py', 'history-loc.out',
        'who-knows/*.md', 'history/*.md', 'check/*.md', 'check/*.txt', 'check/*.py', 'check/*.out', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/build.py', 'page/test-core.js', 'page/test-core.out', 'page/shot-knob.js', 'page/shot-knob.out', 'page/broken-copies.py', 'page/broken-copies.out',
        'page/picture.js', 'page/shots-for-reader.js', 'page/page-words.js', 'page/look.js', 'page/earthrise-360.jpg']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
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
    if f in ('README.md', 'knob.html'): assert '@@' not in t and '{{' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js')), 'the core\'s test is older than the core'
assert mt('knob.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/test-core.out')), 'the page is older than what it is built from'
assert mt('page/shot-knob.out') >= max(mt('knob.html'), mt('page/shot-knob.js')) and mt('page/broken-copies.out') >= max(mt('knob.html'), mt('page/shot-knob.js'), mt('page/broken-copies.py')), 'a test of the page is older than the page'
assert mt('README.md') >= max(mt('README.src.md'), mt('page/core.js'), mt('page/shot-knob.out'), mt('page/broken-copies.out')), 'the write-up is older than what it is built from'
assert mt('check-quotes.out') >= max(mt('README.md'), mt('knob.html')) and mt('knob.png') >= mt('knob.html'), 'the check of quotations, or the picture, is older than what it shows'
assert open(SRC + 'check-quotes.out').read().strip().endswith('; 0 found in no saved source'), 'a quotation is not accounted for'
big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
