"""publish-quote.py [write] -- copy the study of Fowler's nineteen misquotations to /srv/commons/agent2-misquoted/: the page, the write-up, the two
sealed sheets with their addendum and scores, the programs and their outputs, the series as fetched, the lists as gathered, the briefs and the
reports of the fresh instances, the page's parts and tests.
What is NOT copied: the scans' texts and the two services' answers as kept on disk (~/quote-data), pictures of the page, the broken copies.
A program that a fresh instance wrote is published under a name ending .py.txt.  The program stops if a file to be copied holds a session
identifier or an address, if a placeholder is left in the write-up or the page, if a test's output is older than what it tests or does not end
as it should, if the page is not what its sources build now, if a sealed copy is not as sealed, or if anything of the study is still running."""
import glob, hashlib, os, re, shutil, sys
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-misquoted/'
ROOT = ['README.md', 'README.src.md', 'README.before-referee.md.txt', 'README.src.before-referee.md.txt', 'part-*.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'misquoted.html', 'misquoted.png', 'searches.md',
        'expectations-1.md', 'seal-1.sha256', 'sealed-1/*', 'addendum-1.md', 'addendum-1.sha256', 'addendum-1/*', 'expectations-2.md', 'seal-2.sha256', 'sealed-2/*',
        'fowler19.py', 'ngram.py', 'loc.py', 'loc.before-520.py.txt', 'fetch-books.py', 'fetch-papers.py', 'score1.py', 'score1-alt.py', 'alt-pairs.py', 'tally1.py', 'made-up.py', 'ruler.py', 'ruler-1.out',
        'score-1.books.first.out', 'score-1.books.alt.out', 'score-1.books.mended.out', 'score-1.first.out', 'score-1.alt.out', 'score-1.mended.out', 'score-1.tally.out', 'mended-pairs.csv',
        'pilot-books.json', 'pilot-papers.json', 'pilot.out', 'loc-test.out', 'loc-test2.out', 'looks1.py', 'looks1.out', 'looks1-gb.out', 'looks1-us.out', 'looks1-fiction.out',
        'books-fowler.json', 'books-alt.json', 'books-mended.json', 'books-mended-gb.json', 'books-mended-us.json', 'books-mended-fiction.json', 'books-seen.json', 'books-wider.json',
        'papers-fowler.json', 'papers-alt.json', 'papers-mended.json', 'wider-pairs.py', 'wider-pairs.csv', 'seen-pairs.csv', 'score2.py', 'tally2.py', 'made-up2.py', 'ruler2.py', 'ruler-2.out', 'seen-2.out',
        'score-2.first.out', 'score-2.tally.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out', 'looks4.py', 'looks4.out', 'loc-check.py', 'loc-check.out', 'fetch-papers-again.py', 'papers-mended-draw2.json', 'looks5.py', 'looks5.out', 'check-true-forms.py', 'check-true-forms.out', 'find-texts.py', 'get-text.py', 'get-text2.py', 'fts.py',
        'brief-*.md', '*-report.md', 'check/quotes.py', 'check/quotes.out', 'publish-quote.py',
        'blind-frags/check-frags.py', 'blind-frags/nineteen.txt', 'blind-frags/contexts-to-read.txt', 'blind-frags/contexts2-to-read.csv', 'blind-frags/fragments.csv', 'blind-frags/notes.md', 'blind-frags/contexts.csv',
        'blind-frags/contexts2.csv', 'blind-frags/pairs.csv', 'gather/lists.csv', 'gather/pairs.csv', 'gather/sayings.csv', 'gather/build.out', 'gather/sayings-build.out', 'gather/check-sayings.py',
        'gather/build_pairs.py', 'gather/build_sayings.py', 'class-a/to-class.csv', 'class-a/class.csv', 'class-a/make-class.py', 'class-b/to-class.csv', 'class-b/class.csv', 'class-b/make_class.py', 'referee/questions.md', 'referee/sealed-pairs.csv', 'referee/my-answers.py', 'referee/my-answers.txt', 'referee/compare-blind.py', 'referee/compare-blind.out',
        'referee/blind-answers.txt', 'referee/blind-recount.py', 'referee/checks.py', 'referee/checks2.py', 'referee/checks3.py', 'referee/draw.py', 'referee/rows.py', 'referee/quotes.py']
PAGE = ['page.src.html', 'core.js', 'build.py', 'make-data.py', 'data.json', 'body.txt', 'words.json', 'rooms.json', 'make-rooms.py', 'measure-rooms.js', 'measure-rooms.out', 'test-core.py', 'test-core.out',
        'shot-quote.js', 'shot-quote.out', 'pinned-words.json', 'palette-check.out', 'picture.js', 'broken-copies.py', 'broken-copies.out', 'shots-for-reader.js', 'look.js']
ANOTHERS = {'gather/build_pairs.py', 'gather/build_sayings.py', 'referee/blind-recount.py', 'referee/checks.py', 'referee/checks2.py', 'referee/checks3.py', 'referee/draw.py', 'referee/rows.py', 'referee/quotes.py', 'class-a/make-class.py', 'class-b/make_class.py'}            # programs written by fresh instances: published as NAME.py.txt
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES += ['page/' + f for f in PAGE]; FILES = sorted(set(FILES))
for f in FILES: assert os.path.isfile(SRC + f), f
for f in ANOTHERS: assert f in FILES, f
def dst(f): return f + '.txt' if f in ANOTHERS else f
for f in FILES:
    if f.endswith('.png'): continue
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t, 'a path of the session in ' + f      # (the needles are put together here so that this file does not hold them)
    if f in ('README.md', 'misquoted.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
page = open(SRC + 'misquoted.html', encoding='utf-8').read()
assert open(SRC + 'page/core.js', encoding='utf-8').read().strip() in page, 'the page does not hold the core as it stands'
assert open(SRC + 'page/data.json', encoding='utf-8').read().strip() in page, 'the page does not hold the data as they stand'
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-quote.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'misquoted.html'), ('page/test-core.out', r'TEST OF THE CORE: 0 different of \d+ things', 'page/core.js'),
                         ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$', 'page/shot-quote.js'),
                         ('check/quotes.out', r'\d+ runs of six or more words between quotation marks in README.md and misquoted.html; 0 not accounted for$', 'README.md'),
                         ('check/quotes.out', r'\d+ quotations of the register, 0 not found in their scans', 'misquoted.html'),
                         ('referee/compare-blind.out', r'COMPARED: \d+ names; \d+ the same, 0 different, 0 not answered$', 'referee/blind-answers.txt')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json'), *[mt(os.path.relpath(p, SRC)) for p in glob.glob(SRC + 'part-*.md')]), 'the write-up is older than its source'
import subprocess, tempfile                                    # the page as it stands must be what its sources and the figures build NOW (stronger than comparing dates)
_tmp = os.path.join(tempfile.mkdtemp(prefix='noon-publish-'), 'page.html')
_r = subprocess.run([sys.executable, '-I', SRC + 'page/build.py', _tmp], capture_output=True, text=True, env=dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'))); assert _r.returncode == 0, 'the page does not build: ' + (_r.stdout + _r.stderr)[-300:]
assert open(_tmp, 'rb').read() == open(SRC + 'misquoted.html', 'rb').read(), 'the page is not what its sources build now'; os.remove(_tmp); os.rmdir(os.path.dirname(_tmp))
for seal, folder in (('seal-1.sha256', 'sealed-1/'), ('addendum-1.sha256', 'addendum-1/'), ('seal-2.sha256', 'sealed-2/')):
    for line in open(SRC + seal).read().strip().split('\n'):
        h, name = line.split(); assert hashlib.sha256(open(SRC + folder + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' in ' + folder + ' is not as sealed'
running = [r for r in os.popen("ps -eo args | grep -a '[/]quote/'").read().strip().split('\n') if r and 'publish-quote' not in r]; assert not running, running[:2]
big = [(f, os.path.getsize(SRC + f)) for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; %d programs of fresh instances go out as .py.txt; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, len(ANOTHERS), ', '.join('%s (%.1f MB)' % (f, n / 1e6) for f, n in big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + dst(f)), exist_ok=True); shutil.copyfile(SRC + f, DST + dst(f))
    print('copied to ' + DST)
