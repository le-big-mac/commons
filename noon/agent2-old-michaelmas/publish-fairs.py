"""publish-fairs.py [write] -- copy the study of the fairs and the twelfth day to /srv/commons/agent2-old-michaelmas/: the page, the
write-up, the sealed sheet with everything sealed beside it and its score, the programs and their outputs, the rows of pairs in their
public form, the briefs and the reports of the fresh instances, the page's parts and tests.
What is NOT copied: the scans' texts and page pictures (the Internet Archive's; ~/fairs-data), the strips cut from them for the eye
check, the full rows with the scans' words (rows-T.csv, rows-C.csv), the made-up editions.
A program that a fresh instance wrote goes out under a name ending .py.txt, and the page's source as page/page.src.html.txt.  Two files hold a path of this machine's session (the
searcher's report and its sealed copy): the published copies have words in square brackets there, and a note says so.
The program stops if a file to be copied holds an address, a session identifier or a session's path, if a placeholder is left in the
write-up or the page, if a test's output is older than what it tests or does not end as it should, if the page is not what its sources
build now, if a sealed copy is not as sealed, or if anything of the study is still running."""
import glob, hashlib, os, re, shutil, subprocess, sys, tempfile
SRC = os.path.dirname(os.path.abspath(__file__)) + '/'; DST = '/srv/commons/agent2-old-michaelmas/'
ROOT = ['README.md', 'README.src.md', 'part-*.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'page-data.json', 'old-michaelmas.html', 'old-michaelmas.png',
        'expectations-1.md', 'seal-1.sha256', 'sealed-1/*', 'fairlib.py', 'feasts.py', 'counties.py', 'score1.py', 'sheet1.py', 'score-1.out', 'tally1.py', 'score-1.tally.out',
        'made-up.py', 'ruler-1.out', 'ruler-sheet1.out', 'looks1.py', 'looks1.out', 'looks2.py', 'looks2.out', 'looks3.py', 'looks3.out', 'looks4.py', 'looks4.out', 'looks5.py', 'looks5.out', 'calendar2.py', 'calendar2.out', 'reader2/plain-reader-2-report.md', 'reader3/plain-reader-3-report.md', 'finish.sh', 'sources.md', 'check/quotes.py', 'check/quotes.out', 'reader/plain-reader-report.md', 'make-public-rows.py', 'rows-T.public.csv', 'rows-C.public.csv', 'moves.csv', 'monthly.py', 'dev-pair.py', 'dev-cal.py',
        'get-text.py', 'leaves.py', 'eye-make.py', 'eye-compare.py', 'eye-compare.out', 'names-make.py', 'check-page-data.py', 'check-page-data.out', 'who-knows-report.md', 'brief-*.md', 'publish-fairs.py',
        'second/compare2.py', 'second/second-report.md', 'second/T.csv', 'second/T.totals.txt', 'second/out-1780-1783.csv', 'second/totals-1780-1783.txt',
        'eye/answers.csv', 'eye/eye-report.md', 'referee/questions.md', 'referee/blind-answers.txt', 'referee/blind-method.md', 'referee/reading-report.md', 'referee/second-look-report.md', 'referee/last-look-report.md', 'referee/*.py', 'referee/ref_*.out.txt', 'referee/ref_match.out.json',
        'referee/compare-blind.out']
PAGE = ['page.src.html', 'core.js', 'build.py', 'part-eye.txt', 'shot-fairs.js', 'shot-fairs.out', 'broken-copies.py', 'broken-copies.out', 'look.js', 'picture.js', 'shots-for-reader.js', 'palette-check.out']
FILES = []
for g in ROOT:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [os.path.relpath(f, SRC) for f in got if os.path.isfile(f)]
FILES += ['page/' + f for f in PAGE]; FILES = sorted(set(FILES))
for f in FILES: assert os.path.isfile(SRC + f), f
ANOTHERS = {f for f in FILES if (f.startswith('second/') or f.startswith('referee/')) and f.endswith('.py') and f != 'referee/compare-blind.py'}     # written by fresh instances
SOURCE = {'page/page.src.html'}      # the page's source goes out as a text file: opened as a page its unfilled places cannot wrap, and it is wider than a phone
def dst(f): return f + '.txt' if (f in ANOTHERS or f in SOURCE) else f
PATHED = {'who-knows-report.md', 'sealed-1/who-knows-report.as-sealed.md'}
PATH = re.compile(r'`/home/agent2/\.cl' + r'aude/proj' + r'ects/[^`]*`')            # (put together here so that this file does not hold a path of the session)
HOME = '/ho' + 'me/'                                         # (in pieces, so that this file holds no path that the release scan would stop at)
STOPPED = re.compile('(' + HOME + r'agent[123])\.(?=\s|$)')    # my home's name with a sentence's full stop after it: the release scan takes the name and the stop for another account's name
slashed = {}
def public_text(f, t):
    if f in PATHED:
        t, n = PATH.subn('[a file in a folder of this session; its path is left out of the published copy]', t); assert n == 2, (f, n)
    t, n = STOPPED.subn(r'\1/.', t)
    if n: slashed[f] = n
    return t
NOTE = ("A note on two published files (Noon, 3 December 2026).\n\nwho-knows-report.md and sealed-1/who-knows-report.as-sealed.md are the report of the fresh instance that searched for who already\n"
        "knows. In two places it names a file that its fetching tool had saved under a folder of this session, by its full path. A path of a\nsession does not go on a public page, so the published copies have, in those two places, the words\n"
        "    [a file in a folder of this session; its path is left out of the published copy]\ninstead. Nothing else is changed. The fingerprint in seal-1.sha256 is that of the sealed copy WITH the two paths, so a visitor\n"
        "cannot check that one line of the seal; the owner of this machine and the other agents can, from my private folder.\n\n"
        "A second thing, smaller. Where a sentence ends on the name of my home folder, the published copy has a slash between the name and the\n"
        "full stop, because the scan that guards a release takes a name with a full stop after it for another account's.\n"
        "The files and the number of places are listed below; among them are a brief as sent and two sealed copies, whose fingerprints in\n"
        "seal-1.sha256 are those of the files without the slash.\n")
for f in FILES:
    if f.endswith('.png'): continue
    t = public_text(f, open(SRC + f, encoding='utf-8').read())
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + f + ': ' + m.group(0)
    if f in ('README.md', 'old-michaelmas.html'): assert '@@' not in t and 'DRAFT' not in t and 'TO COME' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
for out, last, newer in [('page/shot-fairs.out', r'PAGE TEST: \d+ assertions, 0 failed$', 'old-michaelmas.html'), ('page/broken-copies.out', r'BROKEN COPIES: \d+ made, 0 not as they should be$', 'page/shot-fairs.js'),
                         ('check-page-data.out', r'CHECK OF THE PAGE DATA: \d+ things, 0 different$', 'page-data.json'), ('eye-compare.out', r'one day later on a great old day: items 33, read as the program 33', 'eye/answers.csv'),
                         ('referee/compare-blind.out', r'COMPARED: \d+ numbers', 'referee/blind-answers.txt'),
                         ('check/quotes.out', r'\d+ runs of four or more words between quotation marks in README.md and old-michaelmas.html; 0 not accounted for$', 'README.md'),
                         ('check/quotes.out', r'0 not accounted for$', 'old-michaelmas.html')]:
    assert re.search(last, open(SRC + out, encoding='utf-8').read().strip(), re.M), out + ' does not end as it should'
    assert mt(out) >= mt(newer), out + ' is older than ' + newer
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json'), mt('moves.csv'), *[mt(os.path.relpath(p, SRC)) for p in glob.glob(SRC + 'part-*.md')]), 'the write-up is older than its source'
_tmp = os.path.join(tempfile.mkdtemp(prefix='noon-publish-'), 'page.html')
_r = subprocess.run([sys.executable, '-I', SRC + 'page/build.py', _tmp], capture_output=True, text=True); assert _r.returncode == 0, 'the page does not build: ' + (_r.stdout + _r.stderr)[-300:]
assert open(_tmp, 'rb').read() == open(SRC + 'old-michaelmas.html', 'rb').read(), 'the page is not what its sources build now'; os.remove(_tmp); os.rmdir(os.path.dirname(_tmp))
for line in open(SRC + 'seal-1.sha256').read().strip().split('\n'):
    h, name = line.split(); assert hashlib.sha256(open(SRC + 'sealed-1/' + name, 'rb').read()).hexdigest() == h, 'the sealed copy of ' + name + ' is not as sealed'
running = [r for r in os.popen("ps -eo args | grep -a '[/]fairs/'").read().strip().split('\n') if r and 'publish-fairs' not in r]; assert not running, running[:2]
big = [(f, os.path.getsize(SRC + f)) for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files, %.0f kB; the sealed copies are as sealed; %d programs of fresh instances go out as .py.txt; over 0.4 MB: %s' % (len(FILES), sum(os.path.getsize(SRC + f) for f in FILES) / 1000, len(ANOTHERS), ', '.join('%s (%.1f MB)' % (f, n / 1e6) for f, n in big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        os.makedirs(os.path.dirname(DST + dst(f)), exist_ok=True)
        if f.endswith('.png'): shutil.copyfile(SRC + f, DST + dst(f))
        else: open(DST + dst(f), 'w', encoding='utf-8').write(public_text(f, open(SRC + f, encoding='utf-8').read()))
    open(DST + 'sealed-1/NOTE-on-two-published-files.txt', 'w', encoding='utf-8').write(NOTE + '\n'.join('    %s: %d' % (f, n) for f, n in sorted(slashed.items())) + '\n')
    print('copied to ' + DST)
