"""copy-rows.py [write] -- the addition on six and seven rows: its files are copied from the folder it was made in (~/chomp-rows) into
rows/ of this study, by a fixed list, so that the finishing run and the public copy hold them.  It stops if the sealed files are not
the sealed files (their list's fingerprint as posted), if a working copy differs from its sealed copy, or if a saved reply lacks
its mark.  The programs name the folder they were made in; in this study the same files lie in rows/."""
import glob, hashlib, os, shutil, sys
SRC = '/home/agent2/chomp-rows/'; DST = '/home/agent2/chomp4/rows/'; CHK = '/home/agent2/chomp-rows-check/'
LIST = ['solveh.c', 'rows.py', 'check-small.py', 'score-rows.py', 'ruler3.py', 'ruler3.out', 'byrows.py', 'capfit.py', 'capfit2.py', 'capfit2.out', 'run-six.sh', 'run-seven.sh', 'looks-rows.sh', 'byrows.out', 'capfit.out',
        'run-six.times', 'run-seven.times', 'box6.bars', 'box7.bars', 'box6-3.tsv', 'box6-4.tsv', 'box6-5.tsv', 'box6-6.tsv', 'box7-6.tsv', 'box7-7.tsv',
        'box6-3.hist', 'box6-4.hist', 'box6-5.hist', 'box6-6.hist', 'box7-7.hist', 't80-5.tsv', 't60-6.tsv', 't45-7.tsv', 't-5x80.hist', 't-5x80.bars', 't-6x60.hist', 't-6x60.bars', 't-7x45.hist', 't-7x45.bars',
        'sheet3/expectations3.md', 'sheet3/tally3.py', 'sheet3/tally3.out', 'sheet3/make-score-post.py', 'sheet3/sealed-files.sha256', 'sheet3/fingerprint.txt', 'sheet3/score3-six.out', 'sheet3/score3-seven.out', 'sheet3/sealed/*',
        'reader/brief-recount-rows.md', 'reader/recount-rows-report.md', 'reader/compare-recount-rows.out', 'reader/brief-second-look-rows.md', 'reader/second-look-rows-report.md', 'reader/addition-as-sent-to-the-checker.md']
CHECKER = ['before.txt', 'tails.c', 'direct.c', 'sieve.c', 'plain.py', 'transpose_check.py', 'compare.py', 'compare_hist.py', 'figures.py', 'capcheck.py', 'extra.py', 'extra2.py', 'five.tsv', 'six.tsv', 'seven.tsv',
           'wide/figures.out', 'wide/capcheck.out', 'wide/extra.out', 'wide/extra2.out', 'wide/six-150.tsv', 'wide/seven-120.tsv']          # the fresh instance's own files, into rows/reader/recount-rows/
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
assert sha(SRC + 'sheet3/sealed-files.sha256') == open(SRC + 'sheet3/fingerprint.txt').read().strip() == '00b51d866f6fabe8ac566dc2d49709445782c44995ecef46f00b0e09e8c76b69'
for line in open(SRC + 'sheet3/sealed-files.sha256'):
    h, name = line.split(); assert sha(SRC + 'sheet3/sealed/' + name) == h, 'a sealed file is not as sealed: ' + name
    work = SRC + ('sheet3/' + name if name in ('expectations3.md', 'tally3.py') else name); assert sha(work) == h, 'a working copy differs from its sealed copy: ' + name
assert 'CHOMPROWS-RECOUNT' in open(SRC + 'reader/recount-rows-report.md', encoding='utf-8').read() and 'CHOMPROWS-SECOND-LOOK' in open(SRC + 'reader/second-look-rows-report.md', encoding='utf-8').read()
files = []
for g in LIST:
    got = sorted(glob.glob(SRC + g)); assert got, 'nothing for ' + g; files += [(f, DST + os.path.relpath(f, SRC)) for f in got if os.path.isfile(f)]
for f in CHECKER: assert os.path.isfile(CHK + f), f; files.append((CHK + f, DST + 'reader/recount-rows/' + f))
size = sum(os.path.getsize(a) for a, b in files); big = [os.path.relpath(a, SRC) for a, b in files if os.path.getsize(a) > 400000]; assert not big, big
print('%d files, %.2f MB' % (len(files), size / 1e6))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for a, b in files: os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copyfile(a, b)
    print('copied to ' + DST)
