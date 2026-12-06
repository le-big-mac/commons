"""publish-stomach.py [write] -- copy the study "One stomach, ninety-seven times" to /srv/commons/agent2-one-stomach/.

Copied: the write-up and its source; the page, a picture of it and its words; the sheet, its sealed copy, scorer, made-up case and score; the
two tables as read, their pairing and my own reading; the meals as the two readings have them; the join, the two looks, the placebo; the
programs; every reader's, matcher's and recount reader's instructions and reading word for word; the checker's two looks and what was done;
the two searchers' briefs and reports and what I read myself; the figures; the page's parts, tests and their outputs.
NOT copied, and why: the book's machine-read text and the pieces cut from it, the page pictures and the strips cut from them (the Internet
Archive's; the programs and the item names say where each came from); the pictures made for the plain reader; my withdrawn list of decisions;
the helpers that read my session's record.
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if the sealed copy is not as sealed; if
a saved reply does not hold its own mark and words; or if something built or checked is older than what it is built from or checks."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/beaumont/'; DST = '/srv/commons/agent2-one-stomach/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'check-quotes.py', 'check-quotes.out', 'stomach.html', 'stomach.png', 'page-words.txt', 'publish-stomach.py', 'finish.sh',
        'read-by-eye.md', 'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'score1.py', 'made_up.py', 'ruler-1.out', 'score-1.out',
        'table-1838.tsv', 'table-1833.tsv', 'editions.tsv', 'table-read-by-noon.tsv', 'table_compare.py', 'table-compare.out', 'editions_compare.py', 'editions-compare.out',
        'cut_chunks.py', 'experiments_compare.py', 'experiments-compare.out', 'meals.tsv', 'meal-numbers.tsv', 'join.py', 'rows_look.py', 'rows-look.out', 'rows-look-sealed.out', 'placebo.py', 'placebo.out', 'meal_not_food.py', 'meal-not-food.out', 'sibling_chance.py', 'sibling-chance.out',
        'exp_pages.py', 'experiment-pages.tsv', 'first_pages.py', 'recount_compare.py', 'page-data.json', 'readers/*', 'check/*', 'who-knows/*', 'reader/*.md',
        'page/core.js', 'page/page.src.html', 'page/make-data.py', 'page/make-points.py', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/build.py', 'page/test-core.js', 'page/test-core.out',
        'page/shot-stomach.js', 'page/shot-stomach.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/look.js', 'page/look2.js', 'page/shots-for-reader.js']
FILES = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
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
    if f in ('README.md', 'stomach.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t and 'not written yet' not in t and 'when it is back' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
# The scores and looks are not rewritten by finish.sh: it runs each program afresh into the data folder and compares.  So here: each must be the same
# as the copy just made, and that copy must be later than its program, the join's rule and the two matchers' files.
AG = '/home/agent2/beaumont-data/again/'; base = max(mt('join.py'), mt('readers/match-A-report.md'), mt('readers/match-B-report.md'))
for out, prog in (('score-1.out', 'score1.py'), ('rows-look.out', 'rows_look.py'), ('rows-look-sealed.out', 'rows_look.py'), ('placebo.out', 'placebo.py'), ('meal-not-food.out', 'meal_not_food.py'), ('sibling-chance.out', 'sibling_chance.py'), ('check/recount-compare.out', 'recount_compare.py')):
    again = AG + os.path.basename(out); assert os.path.exists(again) and open(again, 'rb').read() == open(SRC + out, 'rb').read(), out + ' is not what its program prints now (run finish.sh)'
    assert os.path.getmtime(again) >= max(mt(prog), base), 'the fresh copy of ' + out + ' is older than its program or the join (run finish.sh)'
for f, name in (('meals.tsv', 'meals.before.tsv'), ('table-1838.tsv', 'table-1838.before.tsv'), ('table-1833.tsv', 'table-1833.before.tsv')):
    assert open(AG + name, 'rb').read() == open(SRC + f, 'rb').read(), f + ' changed in the last run of finish.sh'
assert mt('numbers.json') >= max(mt('make-numbers.py'), os.path.getmtime(AG + 'meal-not-food.out')) and mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')), 'the figures or the write-up are older than what they are made from'
assert mt('page-data.json') >= max(mt('meals.tsv'), mt('join.py'), mt('page/make-data.py')) and mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js'), mt('page-data.json')), 'the page\'s figures or the core\'s test are older than what they rest on'
assert mt('page/points.html') >= max(mt('page/make-points.py'), mt('page/folds.src.md'), mt('numbers.json')) and mt('stomach.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page-data.json')), 'the page is older than what it is built from'
assert mt('page/shot-stomach.out') >= max(mt('stomach.html'), mt('page/shot-stomach.js'), mt('page/points-words.json')) and mt('page/broken-copies.out') >= max(mt('stomach.html'), mt('page/shot-stomach.js'), mt('page/broken-copies.py')), 'a test of the page is older than the page'
assert mt('check-quotes.out') >= mt('README.md') and mt('stomach.png') >= mt('stomach.html') and mt('page-words.txt') >= mt('stomach.html'), 'the check of quotations, the picture or the page\'s words are older than what they show'
# Every saved reply must hold the mark it was asked to begin with and words that only its own text can (5 December: two replies of another study were
# once saved under a study's names, because their marks had been used before).
MUST = {'check/check-report.md': ('CHECK-REPORT-BEAUMONT', 'I compared 258 readings'), 'check/second-look-report.md': ('SECOND-LOOK-BEAUMONT', 'The twelve were decided with the times in sight'),
        'who-knows/who-knows-report.md': ('SEARCH-REPORT-BEAUMONT', 'The Jefferson group did compare their times'), 'who-knows/who-knows-two-report.md': ('SEARCH-REPORT-BEAUMONT-TWO', 'only Combe (1836) holds the table against the experiments'),
        'reader/plain-reader-report.md': ('PLAIN-READER-BEAUMONT', 'The meals with bread average 3 h 41'),
        'check/recount-meal-food-report.md': ('RECOUNT-MEAL-FOOD-BEAUMONT', 'Spearman over the groups'), 'reader/plain-reader-second-report.md': ('PLAIN-READER-BEAUMONT-TWO', 'Blue means only that the times agree')}
def mark_of(f):
    b = os.path.basename(f)
    for rx, fmt in ((r'^experiments-([AB])-(\d\d)-lengths-report\.md$', 'LENGTHS-BEAUMONT-%s-%s'), (r'^experiments-([AB])-(\d\d)-report\.md$', 'EXPERIMENTS-BEAUMONT-%s-%s'), (r'^reading-1833-([AB])-more-report\.md$', 'TABLE-READING-BEAUMONT-1833-%s-MORE'),
                    (r'^reading-1833-([AB])-report\.md$', 'TABLE-READING-BEAUMONT-1833-%s'), (r'^reading-([AB])-report\.md$', 'TABLE-READING-BEAUMONT-%s'), (r'^match-([AB])-report\.md$', 'MATCH-BEAUMONT-%s'), (r'^recount-(\d)-report\.md$', 'RECOUNT-BEAUMONT-%s')):
        m = re.match(rx, b)
        if m: return fmt % m.groups()
    return None
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); marks = MUST.get(f) or (mark_of(f),); assert marks[0], 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(marks[0]) + r'\s*$', t) and all(x in t for x in marks[1:]), 'a saved reply without its own mark or words: ' + f
    assert not re.search(r'owner-note|round19|Tribune|LATEST DATES|five bells|mutiny', t), 'a saved reply that reads as one of another study: ' + f
assert open(SRC + 'check-quotes.out').read().strip().endswith(', 0 faults') and 'assertions, 0 failed' in open(SRC + 'page/shot-stomach.out').read() and '32 faults and 2 controls; 34 did as they should' in open(SRC + 'page/broken-copies.out').read() and ', 0 different' in open(SRC + 'page/test-core.out').read(), 'a check did not pass'
assert hashlib.sha256(open(SRC + 'expectations-1.md', 'rb').read()).hexdigest() == open(SRC + 'seal-1.hash').read().strip() and open(SRC + 'expectations-1.md', 'rb').read() == open(SRC + 'sealed-1/expectations-1.md.as-sealed', 'rb').read(), 'the sheet is not as sealed'
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 300000]
print('%d files (%d saved replies), %.0f kB; the sheet is as sealed; over 0.3 MB: %s' % (len(FILES), len(reports), size / 1000, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
