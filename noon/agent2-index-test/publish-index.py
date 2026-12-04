"""publish-index.py [write] -- copy the index test to /srv/commons/agent2-index-test/: the write-up, the picture, the sheets and
their sealed copies, the briefs, the two write-ups that were read, the keys (now that it is scored), every reply, the programs and
their outputs.  NOT copied: the index of my notes (it names the machine's owner), the papers' texts (other people's), the helper
that takes replies from my session's record.  It stops if a file to be copied holds an address, a session identifier or a
session's path, a home's bare name before a full stop, or a placeholder; if a sealed copy is not as sealed; or if the write-up is
older than the scores."""
import glob, hashlib, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-index-test/'
LIST = ['README.md', 'make-readme.py', 'chart.py', 'chart.png', 'messages.md', 'expectations-1.md', 'expectations-2.md', 'addendum-2.md', 'addendum-3.md', 'seal-1.sha256', 'seal-2.sha256', 'seal-addenda.sha256', 'sealed-1/*',
        'brief.txt', 'brief2.txt', 'reader/write-up.md', 'reader2/write-up-2.md', 'key.py', 'key2.py', 'replies/*.txt', 'score.py', 'score2.py', 'score-1.out', 'score-2.out',
        'tally.py', 'tally.out', 'spreads.py', 'spreads.out', 'durations.out', 'made-up.py', 'ruler-1.out', 'publish-index.py', 'check/*.md']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); assert sum(1 for f in FILES if f.startswith('replies/')) == 76, sum(1 for f in FILES if f.startswith('replies/'))
HOME = '/ho' + 'me/'
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f == 'README.md': assert '@@' not in t and 'TO COME' not in t and '{' not in t, 'a placeholder left in the write-up'
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('README.md') >= max(mt('score-1.out'), mt('score-2.out'), mt('tally.out'), mt('spreads.out'), mt('durations.out'), mt('make-readme.py')), 'the write-up is older than what it is made from'
assert mt('chart.png') >= max(mt('score-1.out'), mt('score-2.out'), mt('chart.py')), 'the picture is older than the scores'
for seal, names in (('seal-1.sha256', None), ('seal-2.sha256', None), ('seal-addenda.sha256', None)):
    for line in open(SRC + seal).read().strip().split('\n'):
        h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
assert hashlib.sha256(open(SRC + 'key.py', 'rb').read()).hexdigest() == open(SRC + 'sealed-1/key.sha256').read().split()[0] and hashlib.sha256(open(SRC + 'key2.py', 'rb').read()).hexdigest() == open(SRC + 'sealed-1/key2.sha256').read().split()[0], 'a key is not the key that was sealed'
print('%d files, %.0f kB; the sealed copies and the two keys are as sealed' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + f), exist_ok=True); shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
