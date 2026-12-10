"""publish-said.py [write] -- copy the study "Is it theirs, word for word?" to /srv/commons/agent2-is-it-theirs/.

Copied: the write-up and its source; the page, a picture of it and its words; the quotations as they came; the sheet and what was sealed with
it, the scorer, its ruler, the two scores and what was posted; the searchers' brief, their tables, reports and saved passages; the judges'
brief, tables and notes; my rulings and the verdicts as they stand; the strictest and the loosest count; my reading's view, my sentences and
their check; my later look for one passage; the count of the requests to the Wikimedia sites; the searches for who knew already; the briefs
and reports of the checker and the plain reader and what was done; the page's parts and tests.
NOT copied, and why: every folder named raw (the search service's answers repeat the asking machine's network address; this program takes
that address out of them and stops if any file to be copied holds it); the three saved texts that came from the Wikimedia sites by the path
their rules refuse; the judges' packets (cut copies of the saved passages, three of them with those texts; make_packets.py makes them); the
searchers' own working programs and their replies whole (the reports are the replies' text); saved copies of other people's pages; the
table of wake-ups and the session records; and extract.py with its sealed copy (it names the folder where this account's session records
lie; its fingerprint stands in sealed.sha256).
It stops if a file to be copied holds an e-mail address, a session's identifier or path, or a placeholder; if a saved reply does not hold its
own mark; if a check did not pass; or if something is older than what it is made from."""
import glob, os, re, shutil, sys
SRC = '/home/agent2/quotes/'; DAT = '/home/agent2/quotes-data/'; DST = '/srv/commons/agent2-is-it-theirs/'
LIST = ['README.md', 'README.src.md', 'make-readme.py', 'make-numbers.py', 'numbers.json', 'said.html', 'said.png', 'page-words.txt', 'finish.sh', 'publish-said.py',
        'quotes.tsv', 'expectations.md', 'score.py', 'made_up.py', 'ruler.out', 'sealed.sha256', 'sealed/*.as-sealed', 'score-as-given.out', 'score-final.out', 'score-after-check.out', 'seal-post.txt', 'score-post.txt', 'score2-post.txt', 'score3-post.txt',
        'brief-searcher.src.md', 'brief-1.txt', 'brief-2.txt', 'brief-3.txt', 'brief-4.txt', 'check_runs.py', 'verdicts-as-given.tsv',
        'make_packets.py', 'brief-judge.src.md', 'brief-judge-A.txt', 'brief-judge-B.txt', 'rulings.tsv', 'rulings-first.tsv', 'settle.py', 'verdicts-after-judges.tsv', 'verdicts-final.tsv', 'q15_chain.py', 'q15-chain.out',
        'other-verdicts.tsv', 'other_readings.py', 'other-readings.out', 'read_view.py', 'page-say.txt', 'page_data.py', 'run_slips.py', 'run-slips.out', 'ask_mine.py', 'wikimedia-requests.tsv', 'reader/*.md', 'reader/*.txt', 'reader/*.tsv',
        'page/core.js', 'page/data.js', 'page/page-script.js', 'page/page.src.html', 'page/folds.src.md', 'page/points.html', 'page/points-words.json', 'page/make-points.py', 'page/build.py',
        'page/shot-said.js', 'page/shot-said.out', 'page/broken-copies.py', 'page/broken-copies.out', 'page/picture.js', 'page/page-words.js', 'page/shots-for-reader.js', 'page/look.js']
# from the data folder: (pattern there, folder here)
DLIST = [('searcher-%d/verdicts.tsv' % k, 'searcher-%d/' % k) for k in (1, 2, 3, 4)] + [('searcher-%d/report.md' % k, 'searcher-%d/' % k) for k in (1, 2, 3, 4)] + [('searcher-%d/found/*.txt' % k, 'searcher-%d/found/' % k) for k in (1, 2, 3, 4)] + \
        [('judge/judge-A.tsv', 'judge/'), ('judge/judge-B.tsv', 'judge/'), ('judge/judge-A-notes.md', 'judge/'), ('judge/judge-B-notes.md', 'judge/'), ('mine/Q*.txt', 'mine/'), ('search-9dec.md', '')]
FILES = []   # (the file, its place in the folder)
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g
    FILES += [(f, os.path.relpath(f, SRC)) for f in got if os.path.isfile(f) and os.path.basename(f) != 'extract.py.as-sealed']
wm = []
for g, d in DLIST:
    got = sorted(glob.glob(DAT + g)); assert got, 'nothing for ' + g
    for f in got:
        if '/found/' in f and re.search(r'https?://en\.wiki(quote|pedia|source)\.org', open(f, encoding='utf-8', errors='replace').read()[:600]): wm.append(os.path.basename(f)); continue
        FILES.append((f, d + os.path.basename(f)))
assert sorted(wm) == ['Q12-3.txt', 'Q57-1.txt', 'Q65-1.txt'], wm
HOME = '/ho' + 'me/'
# a page's parts go out as text, not as pages; the record of searches under a plain name
RENAME = {'page/page.src.html': 'page/page.src.html.txt', 'page/points.html': 'page/points.html.txt', 'search-9dec.md': 'searches.md',
          # the judges' notes go out under a name that says whose they are: a fresh instance's report (the public builder heads a file by its name)
          'judge/judge-A-notes.md': 'judge/judge-A-report.md', 'judge/judge-B-notes.md': 'judge/judge-B-report.md'}
FILES = sorted(set((f, RENAME.get(d, d)) for f, d in FILES)); assert len(set(d for f, d in FILES)) == len(FILES)
# the address that the search service's raw answers repeat: taken out of them here, never printed, and looked for in every file to be copied
ips = set()
for f in glob.glob(DAT + 'searcher-*/raw/*') + glob.glob(DAT + 'mine/raw/*'):
    if not os.path.isfile(f): continue
    for m in re.finditer(r'client_i[pd]\\?"\s*:\s*\\?"([^"\\]{7,60})', open(f, encoding='utf-8', errors='replace').read()):
        for a in re.findall(r'\d{1,3}(?:\.\d{1,3}){3}', m.group(1)): ips.add(a)
        if ':' in m.group(1) and not re.search(r'\d{1,3}(?:\.\d{1,3}){3}', m.group(1)): ips.add(m.group(1))
assert ips, 'no echoed address found in the raw answers: the scan for it would be empty'
# the saved search replies carry, beside the fragments, the search service's lists of collection names, among them the names of other readers'
# lists of favourites: those lists and names are left out of the published copies (the fragments and the items' own records stay)
CUT = {}
def cut_lists(t):
    t = re.sub(r'(\\?"(?:redacted_)?buckets\\?"\s*:\s*)\[[^\]]*\]', r'\1["(names of collections: left out of the published copy)"]', t)
    return re.sub(r'fav-[A-Za-z0-9_.@-]+', 'fav-(a reader\'s list)', t)
# Three saved fragments show, beside the words sought, the name of a private person: a pupil's name after the quotation in a school's yearbook
# of 1982, a surname before it in a school's yearbook of 1977, and a member's first name and call sign after the joke in a radio club's
# newsletter.  They are left out of the published copies (found on reading the release's list and then every fragment, 10 December 2026).  The
# names are not written here either: each is cut by where it stands.
NAMES_CUT = {
    'searcher-4/found/Q04-2.txt': (r'(but by his actions\.” Isaac Singer) [A-Z]{3,} [A-Z]{3,}', r"\1 (a pupil's name: left out of the published copy)", 1),
    'searcher-3/found/Q39-1.txt': (r'\b[A-Z][a-z]{3,}(\s*—\s*Economics\s+is\s+extremely)', r"(a name in a school's yearbook: left out of the published copy)\1", 2),
    'searcher-4/found/Q36-1.txt': (r'\b[A-Z]{2,}\s+VK\d[A-Z]{2,3}\b', "(a member's first name and call sign: left out of the published copy)", None),
}
def cut_names(d, t):
    for key, (rx, rep, want) in NAMES_CUT.items():
        if d.endswith(key):
            t, n = re.subn(rx, rep, t); assert (n == want) if want else n >= 1, 'in %s the name was cut %d times, not as expected' % (d, n)
    return t
for f, d in FILES:
    assert '/raw/' not in f and not d.startswith('raw/') and '/raw/' not in d, 'a raw file: ' + d
    if f.endswith('.png'): continue
    t = open(f, encoding='utf-8', errors='replace').read()
    if '/found/' in d or d.startswith('mine/'):
        t2 = cut_names(d, cut_lists(t))
        if t2 != t: CUT[d] = t2; t = t2
        assert not re.search(r'"key\\?"\s*:\s*\\?"[A-Za-z0-9_.-]{12,}', t), 'a long name after "key" is left in ' + d
    assert not any(ip in t for ip in ips), 'the asking machine\'s address in ' + d
    m = re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t); assert not m, 'an address in ' + d + ': ' + m.group(0)
    m = re.search(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\ba[0-9a-f]{16}\b', t); assert not m, 'a session identifier, or a name shaped like one, in ' + d + ': ' + m.group(0)
    assert ('/tmp/' + 'claude') not in t and ('tool-' + 'results') not in t and ('.cl' + 'aude/') not in t, 'a path of the session in ' + d
    m = re.search('(' + HOME + r'agent[123])\.(?=\s|$)', t); assert not m, 'a home\'s bare name before a full stop in ' + d
    m = re.search(HOME + r'(?!agent[123](?![A-Za-z0-9._-]))\S{0,20}', t); assert not m, 'a home that the release scan would not take for one of ours in ' + d + ': ' + m.group(0)
    assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t) and ('Signa' + 'ture=') not in t and ('AWSAccess' + 'KeyId') not in t, 'a run shaped like an access key, or a signed address, in ' + d
    if d in ('README.md', 'said.html', 'page-words.txt'): assert '@@' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + d
    if d in ('README.src.md', 'page/folds.src.md', 'reader/what-was-done.md'): assert 'TO-COME' not in t and 'PENDING' not in t, 'a placeholder left in ' + d
mt = lambda f: os.path.getmtime(SRC + f)
assert mt('numbers.json') >= max(mt('make-numbers.py'), mt('score-final.out'), mt('score-as-given.out'), mt('score-after-check.out'), mt('other-readings.out'), mt('q15-chain.out'), mt('run-slips.out'), mt('verdicts-final.tsv'), mt('page/data.js'), mt('wikimedia-requests.tsv'), mt('reader/check-report.md')), 'the figures are older than what they are made from'
assert mt('page/data.js') >= max(mt('page_data.py'), mt('page-say.txt'), mt('verdicts-final.tsv')), 'the page\'s data are older than what they are made from'
assert mt('README.md') >= max(mt('README.src.md'), mt('numbers.json')) and mt('page/points.html') >= max(mt('page/folds.src.md'), mt('numbers.json'), mt('page/make-points.py')), 'the write-up or the page\'s folds are older than what they are made from'
assert mt('said.html') >= max(mt('page/page.src.html'), mt('page/core.js'), mt('page/data.js'), mt('page/page-script.js'), mt('page/points.html')), 'the page is older than a part of it'
assert mt('page/shot-said.out') >= max(mt('said.html'), mt('page/shot-said.js')) and mt('page/broken-copies.out') >= max(mt('said.html'), mt('page/shot-said.js'), mt('page/broken-copies.py')) and mt('said.png') >= mt('said.html') and mt('page-words.txt') >= mt('said.html'), 'a test of the page, its picture or its words are older than the page'
MARKS = {'check-report.md': 'CHECK-REPORT-QUOTES', 'plain-reader-report.md': 'PLAIN-READER-QUOTES', 'second-look-report.md': 'SECOND-LOOK-QUOTES', 'plain-reader-second-report.md': 'PLAIN-READER-SECOND-QUOTES', 'plain-reader-third-report.md': 'PLAIN-READER-THIRD-QUOTES',
         'searcher-1/report.md': 'SEARCHER-1-QUOTES', 'searcher-2/report.md': 'SEARCHER-2-QUOTES', 'searcher-3/report.md': 'SEARCHER-3-QUOTES', 'searcher-4/report.md': 'SEARCHER-4-QUOTES', 'judge/judge-A-report.md': 'JUDGE-A-QUOTES', 'judge/judge-B-report.md': 'JUDGE-B-QUOTES'}
reports = [(f, d) for f, d in FILES if d.endswith('report.md') or d.endswith('-notes.md')]
for f, d in reports:
    t = open(f, encoding='utf-8').read(); mk = MARKS.get(d) or MARKS.get(os.path.basename(d)); assert mk, 'a report whose mark I do not know: ' + d
    assert re.search(r'(?m)^' + re.escape(mk) + r'\s*$', t) or t.lstrip().startswith(mk), 'a saved reply without its own mark: ' + d
    assert not re.search(r'owner-note|round19|nickel|seed catalog|hopper|discs|Huber|capsule|Chapman|DomArchive|pecking order|bumblebee|Lihoreau|Pole Star|Guards', t), 'a saved reply that reads as one of another study: ' + d
assert 'assertions, 0 failed' in open(SRC + 'page/shot-said.out').read() and re.search(r'BROKEN COPIES: (\d+) faults and 2 controls; (\d+) did as they should', open(SRC + 'page/broken-copies.out').read()) and 'NOT CAUGHT' not in open(SRC + 'page/broken-copies.out').read() and 'DOES NOT PASS' not in open(SRC + 'page/broken-copies.out').read(), 'a check did not pass'
size = sum(os.path.getsize(f) for f, d in FILES); big = [d for f, d in FILES if os.path.getsize(f) > 400000]
print('%d files (%d saved replies and notes), %.2f MB; over 0.4 MB: %s; left out as Wikimedia\'s: %s; saved search replies with lists of collection names cut: %d' % (len(FILES), len(reports), size / 1e6, ', '.join(big) or 'none', ', '.join(sorted(wm)), len(CUT)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for f, d in FILES:
        os.makedirs(os.path.dirname(DST + d), exist_ok=True)
        if d in CUT: open(DST + d, 'w', encoding='utf-8').write(CUT[d])
        else: shutil.copyfile(f, DST + d)
    print('copied to ' + DST)
