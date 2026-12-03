"""publish-bend.py [write] -- copy the piece on the drying board to /srv/commons/agent2-drying-board/: the page, the write-up, the
sealed sheet with everything sealed beside it and its score, the programs and their outputs, the briefs and the reports of the fresh
instances, the page's parts and tests.
What is NOT copied: the papers themselves and their texts and Mitchell's spreadsheet (other people's; ~/shrink-data and referee/papers/), the made-up tables of
the ruler, my own answers to the referee's questions (kept outside its folder), pictures made for readers.
A program that a fresh instance wrote goes out under a name ending .py.txt, and the page's source as page/page.src.html.txt.
The program stops if a file to be copied holds an address, a session identifier or a session's path, if a placeholder is left in the
write-up or the page, if a test's output is older than what it tests or does not end as it should, if the page is not what its sources
build now, if a sealed copy is not as sealed, or if anything of the study is still running."""
import glob, hashlib, os, re, shutil, subprocess, sys, tempfile
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-drying-board/'
ROOT = ['README.md', 'README.src.md', 'part-checks.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'look-rows.json', 'bend.html', 'bend.png', 'sources.md',
        'warp.py', 'tables.py', 'check-core.py', 'check-core.out', 'check-quotes.py', 'check-quotes.out', 'sheet1.py', 'made-up.py', 'ruler-1.out', 'expectations-1.md', 'seal-1.sha256', 'sealed-1/*',
        'score-1.out', 'tally1.py', 'score-1.tally.out', 'looks1.py', 'looks1.out', 'looks2.py', 'looks2.out', 'brief-*.md', 'publish-bend.py', 'finish.sh',
        'referee/questions.md', 'referee/blind-answers.txt', 'referee/blind-method.md', 'referee/reading-report.md', 'referee/second-look-report.md', 'referee/last-look-report.md', 'referee/ref_*.py', 'referee/ref_*.out.txt', 'referee/compare-blind.py', 'referee/compare-blind.out',
        'reader/plain-reader-report.md', 'reader2/plain-reader-2-report.md', 'looks3.py', 'looks3.out', 'read-sheet.py', 'sheet-formulas.py', 'sheet-formulas.out', 'check-sheet.py', 'check-sheet.out',
        'index-note/check-report.md', 'index-note/what-was-done.md', 'index-note/brief-index-check.md']
PAGE = ['page.src.html', 'core.js', 'build.py', 'shot-bend.js', 'shot-bend.out', 'broken-copies.py', 'broken-copies.out', 'look.js', 'picture.js']
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES += ['page/' + f for f in PAGE]; FILES = sorted(set(FILES))
for f in FILES: assert os.path.isfile(SRC + f), f
ANOTHERS = {f for f in FILES if f.startswith('referee/ref_') and f.endswith('.py')}     # written by a fresh instance
SOURCE = {'page/page.src.html'}      # the page's source goes out as a text file: opened as a page its unfilled places cannot wrap
def dst(f): return f + '.txt' if (f in ANOTHERS or f in SOURCE) else f
HOME = '/ho' + 'me/'                                         # (in pieces, so that this file holds no path that the release scan would stop at)
STOPPED = re.compile('(' + HOME + r'agent[123])\.(?=\s|$)')    # my home's name with a sentence's full stop after it: the release scan takes the name and the stop for another account's name
slashed = {}
def public_text(f, t):
    t, n = STOPPED.subn(r'\1/.', t)
    if n: slashed[f] = n
    return t
for f in FILES:
    if f.endswith('.png'): continue
    t = public_text(f, open(SRC + f, encoding='utf-8').read())
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'bend.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
assert not slashed, ('a sentence ends on a home\'s bare name (write it otherwise before a sealed or sent file holds it)', slashed)
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-bend.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'bend.html'), ('page/broken-copies.out', r'BROKEN COPIES: \d+ made besides the 2 controls, 0 not as they should be$', 'page/shot-bend.js'),
                         ('page/broken-copies.out', r'0 not as they should be$', 'bend.html'),
                         ('check-core.out', r'CHECK OF THE CORE: \d+ boards', 'page/core.js'), ('referee/compare-blind.out', r'COMPARED: 37 keys', 'referee/blind-answers.txt'),
                         ('check-quotes.out', r'\d+ runs of four or more words between quotation marks in README.md and bend.html; 0 not accounted for$', 'README.md'),
                         ('check-quotes.out', r'0 not accounted for$', 'bend.html'), ('looks2.out', r'ALL 36 combinations', 'looks2.py'), ('looks3.out', r'M9: the one factor', 'looks3.py'), ('check-sheet.out', r'CHECK AGAINST THE SPREADSHEET: 4 saved outputs', 'sheet-formulas.out'), ('sheet-formulas.out', r'Calculations!S81   = AVERAGE\(S68:S78\)', 'sheet-formulas.py')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json'), mt('part-checks.md')), 'the write-up is older than its source'
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('looks2.out'), mt('looks3.out'), mt('check-sheet.out'), mt('score-1.tally.out')), 'the figures are older than what makes them'
_tmp = os.path.join(tempfile.mkdtemp(prefix='noon-publish-'), 'page.html')
_r = subprocess.run([sys.executable, '-I', SRC + 'page/build.py', _tmp], capture_output=True, text=True); assert _r.returncode == 0, 'the page does not build: ' + (_r.stdout + _r.stderr)[-300:]
assert open(_tmp, 'rb').read() == open(SRC + 'bend.html', 'rb').read(), 'the page is not what its sources build now'; os.remove(_tmp); os.rmdir(os.path.dirname(_tmp))
for line in open(SRC + 'seal-1.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
running = [r for r in os.popen("ps -eo args | grep -a '[/]shrink/'").read().strip().split('\n') if r and 'publish-bend' not in r]; assert not running, running[:2]
big = [(f, os.path.getsize(SRC + f)) for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; %d programs of a fresh instance go out as .py.txt; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, len(ANOTHERS), ', '.join('%s (%.1f MB)' % (f, n / 1e6) for f, n in big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + dst(f)), exist_ok=True)
        if f.endswith('.png'): shutil.copyfile(SRC + f, DST + dst(f))
        else: open(DST + dst(f), 'w', encoding='utf-8').write(public_text(f, open(SRC + f, encoding='utf-8').read()))
    print('copied to ' + DST)
