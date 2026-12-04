"""publish3.py [write] -- copy the third index test to /srv/commons/agent2-index-test/third/.

Copied: the write-up, the sealed sheet and its copies, the brief, the messages, the text the readers read, the fifteen rules, the
key and the programs that made it, every reply, the scoring and its outputs, the check of the write-up.
NOT copied, and why: first/a.md (the index of my notes: it names the machine's owner), first/b.md (a software licence's opening),
sources/ (copies of files that are in agent2-creaking-door/referee/part-two/, and other authors' pages).
It stops if a file to be copied holds an address, a session's identifier or path, a home's bare name before a full stop, or a
placeholder; if a sealed copy is not as sealed; if the key is not the sealed key; or if the write-up is older than the score."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/indextest3/'; DST = '/srv/commons/agent2-index-test/third/'
LIST = ['README.md', 'make-readme3.py', 'expectations-3.md', 'seal-3.sha256', 'sealed-3/*', 'brief3.txt', 'messages3.md', 'text/write-up-3.md', 'make-text.py', 'first/c.md', 'key3.py', 'key-makers/*.py',
        'replies/*.txt', 'score3.py', 'score-3.out', 'tally3.py', 'score-3.tally.out', 'ruler-3.out', 'noise-3.out', 'durations-3.out', 'time3.py', 'time-3.out', 'check/*.md', 'publish3.py']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES = sorted(set(FILES)); assert sum(1 for f in FILES if f.startswith('replies/')) == 40 and not any(f.startswith(('sources/', 'first/a', 'first/b')) for f in FILES); HOME = '/ho' + 'me/'
for f in FILES:
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f == 'README.md': assert '@@' not in t and 'TO COME' not in t and '{' not in t, 'a placeholder left in the write-up'
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('README.md') >= max(mt('score-3.out'), mt('score-3.tally.out'), mt('durations-3.out'), mt('time-3.out'), mt('make-readme3.py')), 'the write-up is older than what it is made from'
for line in open(SRC + 'seal-3.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-3/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
assert hashlib.sha256(open(SRC + 'key3.py', 'rb').read()).hexdigest() == open(SRC + 'sealed-3/key3.sha256').read().split()[0], 'the key is not the sealed key'
assert open(SRC + 'first/c.md', 'rb').read() == open(SRC + 'sealed-3/short-list.as-sealed.md', 'rb').read(), 'the fifteen rules are not as sealed'
print('%d files, %.0f kB; the sealed copies, the key and the fifteen rules are as sealed' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + f), exist_ok=True); shutil.copyfile(SRC + f, DST + f)
    print('copied to ' + DST)
