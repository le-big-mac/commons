"""publish-nickel.py [write] -- copy the study "The nickel packet" to /srv/commons/agent2-nickel-packet/.

Copied: the write-up and its source; the page, its two pictures of the print, a picture of it and its words; the four sheets with their
sealed copies, scorers, made-up cases, rulers and scores; the programs; the looks made after the scores with their print-outs; the tables
of every counted catalog's prices and the fetches' logs (tables/); the class check (the places shown, the judge's instructions and
judgments); the check against the print (what was cut, the two readers' instructions, lists and readings, the comparisons); the
searchers' briefs and reports; the checker's and the plain reader's briefs and reports and what was done about each point (when they
exist); the figures; the page's parts and tests.
NOT copied, and why: the catalogs' machine-read texts, the lists of the library's records, the page pictures and the pictures cut from
them for the readers (the Internet Archive's files; every item is named in tables/); the made-up cases' data.
It stops if a file to be copied holds an address, a session's identifier or path, or a placeholder; if a sealed copy is not as sealed; if a
saved reply does not hold its own mark; or if a print-out is not what its program prints now (finish.sh makes the fresh copies it compares)."""
import glob, hashlib, os, re, shutil, sys
SRC = '/home/agent2/pansy/'; DST = '/srv/commons/agent2-nickel-packet/'; AG = '/home/agent2/pansy-data/again/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'check-quotes.py', 'check-quotes.out', 'nickel.html', 'nickel.png', 'asparagus-1919.png', 'asparagus-1920.png', 'spine-1924.png', 'spine-1925.png', 'inland-1919.png', 'page-words.txt', 'publish-nickel.py', 'finish.sh', 'cpi-1880-1950.tsv',
        'packets.py', 'packets2.py', 'panel.py', 'panel2.py', 'bare.py', 'reversed.py', 'fetch_list.py', 'fetch_list2.py', 'fetch_text.py', 'fetch_scored.py', 'fetch_panel.py', 'page_of.py', 'price_tables.py', 'tables/*.tsv', 'tables/fetched/*.tsv',
        'expectations-1.md', 'sealed-1/*', 'seal-1.hash', 'seal-1.hashes', 'score.py', 'made_up.py', 'ruler-1.out', 'score-1.out',
        'expectations-2.md', 'sealed-2/*', 'seal-2.hash', 'seal-2.hashes', 'score2.py', 'score-2.out', 'draw_classcheck.py', 'unit_cut.py', 'unit_cut2.py', 'units_compare.py', 'units_compare2.py',
        'expectations-3.md', 'sealed-3/*', 'seal-3.hash', 'seal-3.hashes', 'score3.py', 'made_up3.py', 'ruler-3.out', 'score-3.out', 'count_panel.py', 'count-panel.out', 'title_years.py', 'title-years.out',
        'expectations-4.md', 'sealed-4/*', 'seal-4.hash', 'seal-4.hashes', 'score4.py', 'made_up4.py', 'ruler-4.out', 'score-4.out', 'reach_early.py',
        'forms_look.py', 'forms-look.out', 'size_look.py', 'size-look.out', 'reach_look.py', 'reach-look.out', 'garble_look.py', 'garble-look.out', 'numword_look.py', 'numword-look.out', 'missed_look.py', 'missed-look.out',
        'panel_look.py', 'panel-look.out', 'farmer_look.py', 'farmer-look.out', 'share_look.py', 'share-look.out', 'same_names.py', 'same-names.out', 'lot_vs_panel.py', 'lot-vs-panel.out', 'halfcent_look.py', 'halfcent-look.out', 'houses_table.py', 'houses-table-mended.out', 'panel-look-mended.out', 'share-look-mended.out', 'issued_look.py', 'issued-look.out', 'second_look.py', 'second-look.out', 'last_asks.py', 'last-asks.out', 'own_words.py', 'own-words-*.out',
        'check/*', 'validation/*', 'who-knows/*', 'reader/*.md', 'page-data.json',
        'page/core.js', 'page/page.src.html', 'page/folds.src.md', 'page/make-data.py', 'page/make-points.py', 'page/points.html', 'page/points-words.json', 'page/build.py', 'page/test-core.js', 'page/test-core.out',
        'page/shot-nickel.js', 'page/shot-nickel.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/cut-for-page.py', 'page/shots-for-reader.js']
OPTIONAL = ('reader/*.md',)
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
    if f in ('README.md', 'nickel.html'): assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'TO BE WRITTEN' not in t and 'PENDING' not in t and 'not written yet' not in t, 'a placeholder left in ' + f
    if f in ('README.src.md', 'page/folds.src.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + f          # (these two hold the marks @@N:NAME@@ on purpose: the figures are filled in from numbers.json)
mt = lambda f: os.path.getmtime(SRC + f)
# finish.sh rewrites nothing that it checks: it runs each program afresh into the data folder and compares.  So here each print-out must be the fresh copy.
for out in ['score-1.out', 'score-2.out', 'score-3.out', 'score-4.out', 'ruler-3.out', 'ruler-4.out', 'forms-look.out', 'size-look.out', 'reach-look.out', 'garble-look.out', 'numword-look.out', 'missed-look.out', 'panel-look.out', 'title-years.out', 'count-panel.out', 'farmer-look.out', 'share-look.out', 'same-names.out', 'lot-vs-panel.out', 'halfcent-look.out', 'houses-table-mended.out', 'panel-look-mended.out', 'share-look-mended.out', 'issued-look.out', 'second-look.out', 'last-asks.out']:
    again = AG + out; assert os.path.exists(again) and open(again, 'rb').read() == open(SRC + out, 'rb').read(), out + ' is not what its program prints now (run finish.sh)'
assert open(AG + 'compare.out', 'rb').read() == open(SRC + 'validation/compare.out', 'rb').read() and open(AG + 'compare-2.out', 'rb').read() == open(SRC + 'validation/compare-2.out', 'rb').read(), 'a comparison is not what its program prints now'
for f in ('prices-lot.tsv', 'prices-panel.tsv', 'prices-panel-mended.tsv', 'fetched/panel-log.tsv'): assert open(AG + 'tables/' + f, 'rb').read() == open(SRC + 'tables/' + f, 'rb').read(), 'tables/' + f + ' is not what its program writes now'
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('score-1.out'), mt('score-2.out'), mt('score-3.out'), mt('score-4.out'), mt('panel-look-mended.out'), mt('share-look-mended.out'), mt('halfcent-look.out'), mt('farmer-look.out'), mt('garble-look.out'), mt('missed-look.out')) and mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')), 'the figures or the write-up are older than what they are made from'
assert mt('page/test-core.out') >= max(mt('page/core.js'), mt('page/test-core.js'), mt('page-data.json')) and mt('page/points.html') >= max(mt('page/make-points.py'), mt('page/folds.src.md'), mt('numbers.json')), 'the core\'s test or the folded parts are older than what they rest on'
assert mt('nickel.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/points.html'), mt('page-data.json')) and mt('page/shot-nickel.out') >= max(mt('nickel.html'), mt('page/shot-nickel.js')) and mt('page/broken-copies.out') >= max(mt('nickel.html'), mt('page/shot-nickel.js'), mt('page/broken-copies.py')), 'the page or a test of it is older than what it rests on'
assert mt('check-quotes.out') >= mt('README.md') and mt('nickel.png') >= mt('nickel.html') and mt('page-words.txt') >= mt('nickel.html'), 'the check of quotations, the picture or the page\'s words are older than what they show'
# every saved reply must hold the mark it was asked to begin with (and reads as this study's)
MARKS = {'who-knows-report.md': 'SEARCH-REPORT-PANSY', 'why-1925-report.md': 'SEARCH-REPORT-PANSY-1925', 'class-check-report.md': 'CLASS-CHECK-PANSY', 'units-A-report.md': 'UNITS-PANSY-A', 'units-B-report.md': 'UNITS-PANSY-B',
         'check-report.md': 'CHECK-REPORT-PANSY', 'second-look-report.md': 'SECOND-LOOK-PANSY', 'plain-reader-report.md': 'PLAIN-READER-PANSY', 'plain-reader-second-report.md': 'PLAIN-READER-PANSY-TWO', 'plain-reader-third-report.md': 'PLAIN-READER-PANSY-THREE'}
reports = [f for f in FILES if f.endswith('-report.md')]
for f in reports:
    t = open(SRC + f, encoding='utf-8').read(); mk = MARKS.get(os.path.basename(f)); assert mk, 'a report whose mark I do not know: ' + f
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert not re.search(r'owner-note|round19|Popular Science|Popular Mechanics|Copyright Entries|five bells|mutiny|Beaumont|St\.? Martin', t), 'a saved reply that reads as one of another study: ' + f
assert open(SRC + 'check-quotes.out').read().strip().endswith(', 0 faults') and 'assertions, 0 failed' in open(SRC + 'page/shot-nickel.out').read() and '40 faults and 2 controls; 42 did as they should' in open(SRC + 'page/broken-copies.out').read() and ', 0 different' in open(SRC + 'page/test-core.out').read(), 'a check did not pass'
for n in ('1', '2', '3', '4'):
    assert hashlib.sha256(open(SRC + 'expectations-%s.md' % n, 'rb').read()).hexdigest() == open(SRC + 'seal-%s.hash' % n).read().strip() and open(SRC + 'expectations-%s.md' % n, 'rb').read() == open(SRC + 'sealed-%s/expectations-%s.md.as-sealed' % (n, n), 'rb').read(), 'sheet %s is not as sealed' % n
size = sum(os.path.getsize(SRC + f) for f in FILES); big = [f for f in FILES if os.path.getsize(SRC + f) > 400000]
print('%d files (%d saved replies), %.1f MB; the four sheets are as sealed; over 0.4 MB: %s' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none'))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in FILES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    print('copied to ' + DST)
