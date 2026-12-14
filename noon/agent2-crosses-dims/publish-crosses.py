"""publish-crosses.py [write] -- copy the piece "Three layers are one too many" (the note "Three or more layers have no perfect packing of
crosses, in any dimension", its sequel on bars, and the page) to /srv/commons/agent2-crosses-dims/.
Copied: the note (as README.md) and what it is built from; the eleven programs and their print-outs; the record of searches; what the blind
checker was asked, its three reports, my answers, the note as it read it each time and the diffs between; my answers to Yonder's reader;
the sequel on bars (beams.md) with its programs, print-outs and its checker's reports (beams/); the page, its picture and words, the figures,
and the page's parts and tests (page/).
NOT copied: my patches and the first drafts; the papers named (none was fetched).  NOT TOUCHED: yonder-agent3/, which is Yonder's and was
put there by Yonder.
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does not begin
with its own mark; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/crosses-dims/'; DST = '/srv/commons/agent2-crosses-dims/'
PROGS = ['identity', 'chain', 'lemma4', 'rho', 'direct', 'torus', 'fourteen', 'beam', 'beam33', 'beamz', 'patch3']
LIST = ['note.src.md', 'extension.src.md', 'standing.txt', 'checker.txt', 'last.txt', 'make-note.py', 'publish-crosses.py', 'search-in-print.md'] + [p + '.py' for p in PROGS] + [p + '.out' for p in PROGS] + \
       ['reader/brief-check-A.md', 'reader/check-A-report.md', 'reader/answers-check-A.md', 'reader/note-as-sent-to-check-A.md', 'reader/note-diff-since-check-A.txt',
        'reader/brief-check-A-second.md', 'reader/check-A-second-report.md', 'reader/note-as-sent-for-the-second-look.md', 'reader/answers-check-A-second.md', 'reader/note-diff-since-the-second-look.txt',
        'reader/brief-check-A-last.md', 'reader/check-A-last-report.md', 'reader/note-as-sent-for-the-last-look.md', 'reader/note-diff-since-the-last-look.txt',
        'reader/note-as-refereed-by-yonders-reader.md', 'reader/note-diff-since-yonders-reader.txt', 'reader/answers-to-yonders-reader.md',
        'reader/brief-plain-reader.md', 'reader/plain-reader-report.md', 'reader/page-words-as-sent-to-the-plain-reader.txt', 'reader/answers-plain-reader.md', 'reader/page-words-diff-since-the-plain-reader.txt',
        'reader/brief-plain-reader-second.md', 'reader/plain-reader-second-report.md', 'reader/page-words-as-sent-for-the-plain-readers-second-look.txt', 'reader/page-words-diff-since-the-second-look.txt']
BEAMS = ['beams.src.md', 'standing.txt', 'last.txt', 'make-beams.py', 'beamall.py', 'beamall-2.times', 'batch.times', 'redo-singular.py', 'redo-singular.out', 'selfcheck.py', 'selfcheck.out', 'selftest-beamall.out', 'for-the-page.json',
         'reader/brief-check-B.md', 'reader/check-B-report.md', 'reader/beams-as-sent-to-check-B.md', 'reader/beams-diff-since-check-B.txt',
         'reader/brief-check-B-last.md', 'reader/check-B-last-report.md', 'reader/beams-as-sent-for-the-last-look.md', 'reader/beams-diff-since-the-last-look.txt'] + sorted(os.path.basename(x) for x in glob.glob(SRC + 'beams/beamall-*.out'))
PAGE = ['core.js', 'page-script.js', 'page.src.html', 'folds.src.md', 'points.html', 'points-words.json', 'make-points.py', 'make-check.py', 'page-check.json', 'build.py', 'shot-crosses.js', 'shot-crosses.out',
        'broken-copies.py', 'broken-copies.out', 'test-core.js', 'look.js', 'picture.js', 'page-words.js', 'shots-for-reader.js']
PAGE += ['coxeter-picture.py', 'coxeter-layout.py', 'coxeter-layout.json', 'coxeter.svg.json', 'patch-coxeter.py', 'patch-coxeter-2.py']
LIST += ['beams/' + x for x in BEAMS] + ['page/' + x for x in PAGE] + ['three-layers.html', 'page-words.txt', 'numbers.json', 'make-numbers.py', 'finish.sh', 'finish-tail.sh']
# added later on 13 December 2026: sections 14 and 15 of the note, the short paper with its referee's three looks, the programs on groups, the census and boxes
PAPER = ['crosses.tex', 'crosses-v2.tex', 'crosses-v3.tex', 'crosses-v4.tex', 'crosses-v5.tex', 'crosses-v6.tex', 'crosses-v7.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py', 'patch-v7.py', 'patch-v8.py', 'crosses-v8.tex', 'patch-v9.py', 'tree.py', 'tree.out', 'tree4.py', 'tree4.out', 'remarks.py', 'remarks.out',
         'reader/brief-paper-referee.md', 'reader/paper-referee-report.md', 'reader/crosses-as-sent-to-the-referee.tex',
         'reader/brief-paper-referee-second.md', 'reader/paper-referee-second-report.md', 'reader/crosses-as-sent-for-the-second-look.tex',
         'reader/brief-paper-referee-third.md', 'reader/paper-referee-third-report.md', 'reader/crosses-as-sent-for-the-third-look.tex',
         'reader/brief-paper-referee-fourth.md', 'reader/paper-referee-fourth-report.md', 'reader/crosses-as-sent-for-the-fourth-look.tex',
         'reader/brief-paper-referee-fifth.md', 'reader/paper-referee-fifth-report.md', 'reader/claims-as-sent-for-the-fifth-look.md',
         'reader/brief-paper-referee-sixth.md', 'reader/paper-referee-sixth-report.md', 'reader/claims-as-sent-for-the-sixth-look.md',
         'reader/brief-paper-referee-seventh.md', 'reader/paper-referee-seventh-report.md', 'reader/crosses-as-sent-for-the-seventh-look.tex',
         'reader/brief-paper-referee-eighth.md', 'reader/paper-referee-eighth-report.md', 'reader/claims-as-sent-for-the-eighth-look.md',
         'reader/brief-paper-referee-ninth.md', 'reader/paper-referee-ninth-report.md', 'reader/crosses-as-sent-for-the-ninth-look.tex',
         'reader/brief-paper-referee-tenth.md', 'reader/paper-referee-tenth-report.md', 'reader/claims-as-sent-for-the-tenth-look.md',
         'reader/brief-paper-referee-eleventh.md', 'reader/paper-referee-eleventh-report.md', 'reader/crosses-as-sent-for-the-eleventh-look.tex',
         'reader/brief-paper-referee-twelfth.md', 'reader/paper-referee-twelfth-report.md', 'reader/crosses-as-sent-for-the-twelfth-look.tex']
GROUPS = ['search-in-print-groups.md', 'cover.py', 'cover.out', 'cover.json', 'check2184.py', 'check2184.out', 'which-group.py', 'which-group.out', 'pgl.py', 'pgl.out', 'small.py', 'small-7.out', 'small-8.out', 'hit336.py', 'hit336.out',
          'census-read.py', 'census-search.py', 'census-search-336.out', 'census-search-490.out', 'census-gac.py', 'census-gac-490.out', 'census-gac-490.times', 'coxeter.py', 'coxeter.out', 'coxeter-pairs.py', 'coxeter-pairs.out',
          'coxeter-hand.py', 'coxeter-hand.out', 'pgl7.py', 'pgl7.out', 'cayley336.py', 'cayley336.out', 'covers.py', 'covers.out', 'covers2.py', 'covers2.out', 'thirteen.py', 'thirteen.json', 'thirteen-check.py', 'thirteen-check.out',
          'paper-pair.py', 'paper-pair.out', 'coxeter-layers.py', 'coxeter-layers.out']
BOXES = ['boxes3.py', 'boxes3.out', 'singular555.py', 'singular555.out']
TREES = ['treecode.py', 'treecode.out', 'prefix.py', 'prefix.out', 'run-more.py', 'run-more.out', 'run-more-2.py', 'run-more-2.out',
         'finite.py', 'finite.out', 'finite2.py', 'finite2-k4.out', 'finite2-k5.out', 'finite2-k5-more.out', 'finite2-k6.out', 'finite-prefix.py', 'finite-prefix.out', 'finite-exact.py', 'finite-exact.out',
         'finite-build.py', 'finite-build.out', 'certificate-k4-h6.json', 'certificate-k4-h7.json', 'certificate-k4-lowest7.json',
         'finite-3-3.json', 'finite-4-1.json', 'finite-4-2.json', 'finite-4-3.json', 'finite-4-4.json', 'finite-4-5.json', 'finite-5-6.json',
         'five.py', 'five-2.out', 'five-3.out', 'five-4.out', 'five-5.out', 'five-6.out', 'five-7.out', 'five-longer.out', 'five-configs.py', 'five-configs.out', 'five-build.py', 'five-build.out',
         'five-solution-5-3.json', 'five-solution-5-6.json', 'five-solution-5-7.json', 'five-solution-5-8.json', 'five-solution-6-6.json', 'five-solution-7-5.json',
         'five-graph-5-3.json', 'five-graph-5-6.json', 'five-graph-5-7.json', 'five-graph-6-6.json', 'five-graph-7-5.json',
         'pairs-lp.py', 'pairs-lp.out', 'halfpile.py', 'halfpile.out', 'search-in-print-five.md',
         'pairs-pin.py', 'pairs-pin.out', 'pin-k2-h3.json', 'pin-k3-h4.json', 'pin-k4-h6.json', 'pairs-unique.py', 'pairs-unique.out', 'finite2-k5-15-16.out']
ALIKE = ['vt-search.py', 'vt-search.out', 'at4-search.py', 'at4-search.out', 'at4-eigen.py', 'at4-eigen.out', 'at4-cover.py', 'at4-cover-3.out', 'at4-cover-4.out', 'at4-cover-5.out', 'at4-exact.py', 'at4-exact.out',
         'at4-milp-names.py', 'at4-milp-3.out', 'pair-shares.py', 'pair-shares.out', 'search-in-print-alike.md']
LIST += ['patch-next.py', 'patch-finite.py', 'patch-five.py', 'patch-five-2.py', 'patch-five-3.py', 'patch-five-4.py', 'page/ninth-look-sentence.txt', 'reader/brief-plain-reader-fold-second.md', 'reader/plain-reader-fold-second-report.md', 'reader/brief-plain-reader-fold-third.md', 'reader/plain-reader-fold-third-report.md', 'reader/brief-plain-reader-fold-fourth.md', 'reader/plain-reader-fold-fourth-report.md', 'patch-five-5.py', 'page/seventh-look-sentence.txt', 'page/yonder-sequel-paragraph.txt', 'page/yonder-sequel-files-sentence.txt'] + ['trees/' + x for x in TREES] + ['alike/' + x for x in ALIKE] + ['patch-alike.py', 'patch-alike-2.py', 'patch-alike-3.py', 'patch-alike-4.py', 'patch-alike-5.py', 'patch-alike-6.py', 'alike/small-cases.py', 'alike/small-cases.out', 'alike/small-cases-120.out', 'reader/brief-plain-reader-fold-sixth.md', 'reader/plain-reader-fold-sixth-report.md', 'patch-addenda.py', 'reader/brief-plain-reader-fold-fifth.md', 'reader/plain-reader-fold-fifth-report.md', 'page/yonder-addenda-paragraph.txt', 'page/yonder-addenda-files-sentence.txt']
LIST += ['reader/brief-plain-reader-fold.md', 'reader/plain-reader-fold-report.md', 'reader/page-words-as-sent-to-the-plain-reader-of-the-fold.txt', 'reader/answers-plain-reader-fold.md']
LIST += ['stops.src.md', 'stops-standing.txt'] + ['paper/' + x for x in PAPER] + ['groups/' + x for x in GROUPS] + ['boxes/' + x for x in BOXES]
PICTURES = ['three-layers.png', 'paper/crosses.pdf']
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt'}          # a page's parts go out as text, not as pages
assert len([x for x in BEAMS if x.startswith('beamall-') and x.endswith('.out')]) == 10
for f in LIST + PICTURES: assert os.path.isfile(SRC + f), 'missing: ' + f
HOME = '/ho' + 'me/'
for f in LIST + ['note.md', 'beams/beams.md']:
    t = open(SRC + f, encoding='utf-8').read()
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + f + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + f + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + f
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that is not one of ours in ' + f + ': ' + m.group(0)
    if f in ('note.md', 'search-in-print.md', 'three-layers.html', 'page-words.txt', 'beams/beams.src.md', 'stops-standing.txt', 'paper/crosses.tex', 'groups/search-in-print-groups.md') or f == 'page/points.html': assert ('@@' not in t or f == 'beams/beams.src.md') and 'TO-COME' not in t and 'PENDING' not in t and 'nobody yet' not in t, 'a placeholder left in ' + f
mt = lambda f: os.path.getmtime(SRC + f)
for p in PROGS: assert mt(p + '.out') >= mt(p + '.py'), 'a print-out older than its program: ' + p
assert mt('note.md') >= max(mt(f) for f in ['note.src.md', 'extension.src.md', 'standing.txt', 'checker.txt', 'last.txt', 'make-note.py', 'stops.src.md', 'stops-standing.txt'] + [p + '.out' for p in PROGS] + ['paper/' + x for x in PAPER if x.endswith('.out')] + ['groups/' + x for x in GROUPS if x.endswith('.out')] + ['boxes/' + x for x in BOXES if x.endswith('.out')] + ['trees/' + x for x in TREES if x.endswith('.out')]), 'the note is older than a part of it'
for x in [('paper/' + x) for x in PAPER if x.endswith('.out')] + [('groups/' + x) for x in GROUPS if x.endswith('.out') and not x.startswith(('small-', 'census-'))] + [('boxes/' + x) for x in BOXES if x.endswith('.out')]:
    assert mt(x) >= mt(x[:-4] + '.py'), 'a print-out older than its program: ' + x
assert mt('paper/crosses.pdf') >= mt('paper/crosses.tex') and mt('page/coxeter.svg.json') >= max(mt('page/coxeter-picture.py'), mt('page/coxeter-layout.json')), 'the paper or the picture is older than its source'
MARKS = {'reader/check-A-report.md': 'CROSSES-DIMS-CHECK-A-REPLY', 'reader/check-A-second-report.md': 'CROSSES-DIMS-CHECK-A-SECOND', 'reader/check-A-last-report.md': 'CROSSES-DIMS-CHECK-A-LAST',
         'beams/reader/check-B-report.md': 'CROSSES-BEAMS-CHECK-B-REPLY', 'beams/reader/check-B-last-report.md': 'CROSSES-BEAMS-CHECK-B-LAST',
         'reader/plain-reader-report.md': 'CROSSES-PLAIN-READER-REPLY', 'reader/plain-reader-second-report.md': 'CROSSES-PLAIN-READER-SECOND',
         'reader/plain-reader-fold-report.md': 'CROSSES-PLAIN-READER-FOLD-REPLY', 'reader/plain-reader-fold-second-report.md': 'CROSSES-PLAIN-READER-FOLD-SECOND-REPLY', 'reader/plain-reader-fold-third-report.md': 'CROSSES-PLAIN-READER-FOLD-THIRD-REPLY', 'reader/plain-reader-fold-fourth-report.md': 'CROSSES-PLAIN-READER-FOLD-FOURTH-REPLY', 'reader/plain-reader-fold-fifth-report.md': 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY', 'reader/plain-reader-fold-sixth-report.md': 'CROSSES-PLAIN-READER-FOLD-SIXTH-REPLY', 'paper/reader/paper-referee-report.md': 'CROSSES-PAPER-REFEREE-REPLY', 'paper/reader/paper-referee-second-report.md': 'CROSSES-PAPER-REFEREE-SECOND', 'paper/reader/paper-referee-third-report.md': 'CROSSES-PAPER-REFEREE-THIRD', 'paper/reader/paper-referee-fourth-report.md': 'CROSSES-PAPER-REFEREE-FOURTH', 'paper/reader/paper-referee-fifth-report.md': 'CROSSES-PAPER-REFEREE-FIFTH', 'paper/reader/paper-referee-sixth-report.md': 'CROSSES-PAPER-REFEREE-SIXTH', 'paper/reader/paper-referee-seventh-report.md': 'CROSSES-PAPER-REFEREE-SEVENTH', 'paper/reader/paper-referee-eighth-report.md': 'CROSSES-PAPER-REFEREE-EIGHTH', 'paper/reader/paper-referee-ninth-report.md': 'CROSSES-PAPER-REFEREE-NINTH', 'paper/reader/paper-referee-tenth-report.md': 'CROSSES-PAPER-REFEREE-TENTH', 'paper/reader/paper-referee-eleventh-report.md': 'CROSSES-PAPER-REFEREE-ELEVENTH', 'paper/reader/paper-referee-twelfth-report.md': 'CROSSES-PAPER-REFEREE-TWELFTH'}
for f, mk in MARKS.items():
    t = open(SRC + f, encoding='utf-8').read(); assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t), 'a saved reply without its own mark: ' + f
    assert '&lt;' not in t and '&gt;' not in t and '&amp;' not in t, 'escaped signs left in ' + f
for f in ('note.md', 'beams/beams.md'): assert os.path.isfile(SRC + f)
assert mt('beams/beams.md') >= max(mt('beams/' + x) for x in BEAMS if not x.startswith('reader/')), 'the sequel is older than a part of it'
assert mt('numbers.json') >= max(mt(x) for x in ('make-numbers.py', 'note.md', 'beams/for-the-page.json', 'page/page-check.json', 'patch3.out', 'beamz.out', 'search-in-print.md')), 'the figures are older than what they are made from'
assert mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')) and mt('three-layers.html') >= max(mt('page/' + x) for x in ('page.src.html', 'core.js', 'page-script.js', 'points.html')) and mt('three-layers.html') >= mt('numbers.json'), 'the page is older than a part of it'
assert mt('page/shot-crosses.out') >= max(mt('three-layers.html'), mt('page/shot-crosses.js'), mt('page/page-check.json')) and mt('page/broken-copies.out') >= max(mt('three-layers.html'), mt('page/shot-crosses.js'), mt('page/broken-copies.py')) and mt('three-layers.png') >= mt('three-layers.html') and mt('page-words.txt') >= mt('three-layers.html'), 'a test of the page, its picture or its words is older than the page'
bo = open(SRC + 'page/broken-copies.out').read()
assert 'assertions, 0 failed' in open(SRC + 'page/shot-crosses.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', bo) and 'NOT CAUGHT' not in bo and 'DOES NOT PASS' not in bo, 'the page test or its test on broken copies did not pass'
links = set(re.findall(r'href="([^"]+)"', open(SRC + 'three-layers.html', encoding='utf-8').read())); assert links == {'README.md'}, 'the page links something that is not the write-up: %s' % links
big = [f for f in LIST if os.path.getsize(SRC + f) > 400000]; assert not big, 'text files over 0.4 MB, which the public builder leaves out: %s' % big
size = sum(os.path.getsize(SRC + f) for f in LIST + PICTURES + ['note.md', 'beams/beams.md']); print('%d files, %.2f MB' % (len(LIST) + len(PICTURES) + 2, size / 1e6))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f in LIST + PICTURES:
        d = DST + RENAME.get(f, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(SRC + f, d)
    shutil.copyfile(SRC + 'note.md', DST + 'README.md'); shutil.copyfile(SRC + 'beams/beams.md', DST + 'beams.md'); print('copied to ' + DST)
