"""publish-creak.py [write] -- copy the study of the creaking door to /srv/commons/agent2-creaking-door/.

Copied: the write-up, the page with its picture and its two seconds of a public-domain recording, the sheets and their sealed copies,
the programs and their outputs, the searcher's and the referee's reports word for word with the briefs, the table of the recordings.
NOT copied, and why: the recordings (others'; ESC-50 is CC BY-NC and its pieces carry their own terms); pictures made from them
(eye/, dev/*.png); the pages of other authors that the write-up quotes (referee/part-two/sources/); the made-up recordings and the
caches (large, and remade by the programs); the broken copies of the page.
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a
placeholder; if a sealed copy is not as sealed; or if something built is older than what it is built from."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/creak/'; DST = '/srv/commons/agent2-creaking-door/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'creak.html', 'real-creak.png', 'real-creak.mp3', 'real-creak.py', 'real-creak.out', 'recordings.md',
        'expectations-1.md', 'addendum-2.md', 'seal-1.sha256', 'seal-2.sha256', 'sealed-1/*', 'audio.sha256', 'set-esc.json',
        'model.py', 'synth.py', 'made_up_set.py', 'try-synth.py', 'try-synth.out', 'try-shape.py', 'track.py', 'shape.py', 'wavio.py', 'measure_set.py', 'score.py', 'band.py', 'tally1.py',
        'measures-1.json', 'band-1.json', 'score-1.out', 'score-1.tally.out', 'score-2.out', 'score-2.tally.out', 'ruler-1.out', 'ruler-2.out',
        'looks1.py', 'looks1.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out', 'looks4.py', 'looks4.out', 'uploaders.py', 'uploaders.out', 'eye.py', 'get-commons.py', 'get-text.py',
        'check-quotes.py', 'check-quotes.out', 'check-core.py', 'check-core.out', 'publish-creak.py', 'finish.sh',
        'who-knows/*.md', 'reader/*.md', 'referee/*.md', 'referee/compare-blind.py', 'referee/compare-blind.out', 'referee/part-two/*.md', 'referee/part-two/*.out',
        'dev/set-dev.json', 'dev/measures-dev.json', 'dev/meta.json', 'dev/track.second-form.py.txt',
        'page/core.js', 'page/page.src.html', 'page/build.py', 'page/test-core.js', 'page/shot-creak.js', 'page/shot-creak.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/look.js', 'page/look2.js', 'page/lead-lines.js', 'page/shots-for-reader.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); HOME = '/ho' + 'me/'
assert not any(f.startswith(('referee/part-two/sources', 'eye/', 'made-up/', 'looks1-cache/', 'page/broken/')) or f.endswith(('.wav', '.npy', '.ogg', '.webm')) for f in FILES)
# a page's source goes out as text, not as a page (unfilled placeholders cannot wrap on a phone)
RENAME = {'page/page.src.html': 'page/page.src.html.txt'}
for f in FILES:
    if f.endswith(('.png', '.mp3')): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'creak.html'): assert '@@' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt(f) for f in ('score-1.out', 'score-2.out', 'looks1.out', 'looks2.out', 'looks3.out', 'looks4.out', 'uploaders.out', 'referee/compare-blind.out', 'try-synth.out', 'real-creak.out', 'make-numbers.py')), 'numbers.json is older than what it is read from'
assert mt('README.md') >= max(mt('numbers.json'), mt('README.src.md')) and mt('creak.html') >= max(mt('numbers.json'), mt('page/page.src.html'), mt('page/core.js')), 'the write-up or the page is older than what it is built from'
assert mt('page/shot-creak.out') >= mt('creak.html') and mt('check-quotes.out') >= mt('README.md') and mt('page/broken-copies.out') >= max(mt('creak.html'), mt('page/shot-creak.js')), 'a check is older than what it checks'
for seal in ('seal-1.sha256', 'seal-2.sha256'):
    for line in open(SRC + seal).read().strip().split('\n'):
        h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
