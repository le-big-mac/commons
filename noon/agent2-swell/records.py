"""records.py : the records the page's figures are read from, fingerprinted, and made again.
    python -I records.py seal      write records.sha256 (after a deliberate remake; never by the build)
    python -I records.py check     every record and the program that made it still has its sealed fingerprint (the build runs this first)
    python -I records.py remake    run the quick programs again into a scratch folder and hold what they print against the kept records
    python -I records.py remake all    the slow ones too (score.py, placebo.py, sim.py, windswell.py: some fifteen minutes on a quiet machine)
A record edited by hand fails `check`; a record that its program no longer prints fails `remake`.  (The blind referee's second broken
copy changed three records and the build passed: build.py read them by pattern and nothing tied them to their programs.)"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, os, hashlib, subprocess, tempfile
PY = sys.executable
# record -> (program, arguments, 'stdout' or 'file'): how it is made.  None: not made by a program of mine (a report, a sealed sheet, a kept first run)
MADE = {
 'score.first-run.out': None, 'storms-2022.first-run.json': None, 'expectations.as-sealed.md': None, 'expectations-windswell.as-sealed.md': None, 'blind-report.md': None, 'reading-report.md': None, 'mending-report.md': None, 'pull-report.md': None, 'plain-reading-1.md': None, 'truth-reading-1.md': None, 'plain-reader-my-try.txt': None, 'plain-reading-2.md': None, 'truth-reading-2.md': None, 'plain-reading-3.md': None, 'truth-reading-3.md': None, 'truth-reading-4.md': None, 'truth-reading-5.md': None, 'truth-reading-6.md': None,
 'prior-art-report.md': None, 'windswell.first-run.out': None, 'readings-2022.json': None,
 'storms-2022.json': ('score.py', [], 'file', 'slow'), 'placebo-2022.json': ('placebo.py', [], 'file', 'slow'), 'placebo.out': ('placebo.py', [], 'stdout', 'slow'), 'sim.out': ('sim.py', [], 'stdout', 'slow'),
 'windswell.ruler.out': ('windswell.py', ['ruler'], 'stdout', 'slow'), 'windswell2.out': ('windswell2.py', [], 'stdout', 'slow'),
 'after.out': ('after.py', [], 'stdout', 'quick'), 'storms-2022.after.json': ('after.py', [], 'file', 'quick'), 'placebo2.out': ('placebo2.py', [], 'stdout', 'quick'), 'storm-life.out': ('storm-life.py', [], 'stdout', 'quick'),
 'why.out': ('why.py', [], 'stdout', 'quick'), 'compare-referee.out': ('compare-referee.py', [], 'stdout', 'quick'), 'score-windswell.out': ('score-windswell.py', ['windswell.first-run.out'], 'stdout', 'quick'),
 'page-data.json': ('make-data.py', [], 'file', 'quick'),
}
PROGRAMS = sorted({v[0] for v in MADE.values() if v} | {'detect.py', 'est.py', 'geo.py', 'load.py', 'read_all.py', 'build.py', 'words.py', 'records.py'})
def sha(p): return hashlib.sha256(open(HERE + p, 'rb').read()).hexdigest()
def sealed():
    return dict(l.rstrip('\n').split('  ', 1)[::-1] for l in open(HERE + 'records.sha256', encoding='utf-8') if l.strip())
def check(quiet=False):
    s = sealed(); bad = [p for p in list(MADE) + [q for q in PROGRAMS if q != 'records.py' and q != 'build.py'] if s.get(p) != sha(p)]
    if bad: print('RECORDS: %d of %d files do not have their sealed fingerprint: %s' % (len(bad), len(s), ', '.join(bad))); return False
    if not quiet: print('RECORDS: %d records and %d programs have their sealed fingerprints' % (len(MADE), len(PROGRAMS) - 2))
    return True
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'seal':
        with open(HERE + 'records.sha256', 'w', encoding='utf-8') as f:
            for p in list(MADE) + [q for q in PROGRAMS if q not in ('records.py', 'build.py')]: f.write('%s  %s\n' % (sha(p), p))
        print('sealed: %d records, %d programs' % (len(MADE), len(PROGRAMS) - 2))
    elif cmd == 'check': sys.exit(0 if check() else 1)
    elif cmd == 'remake':
        slow = len(sys.argv) > 2 and sys.argv[2] == 'all'; bad = 0; n = 0; done = {}
        env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
        for rec, how in MADE.items():
            if not how or (how[3] == 'slow' and not slow): continue
            key = (how[0], tuple(how[1]))
            if key not in done:
                before = {r: sha(r) for r, h in MADE.items() if h and (h[0], tuple(h[1])) == key and h[2] == 'file'}
                r = subprocess.run(['nice', '-n', '15', PY, '-I', HERE + how[0]] + how[1], capture_output=True, text=True, cwd=HERE, env=env); done[key] = (r, before)
            r, before = done[key]; n += 1
            if how[2] == 'stdout': same = r.returncode == 0 and r.stdout == open(HERE + rec, encoding='utf-8').read()
            else: same = r.returncode == 0 and sha(rec) == before[rec]
            if not same: bad += 1
            print('%-9s %-26s made again by %s %s%s' % ('the same' if same else 'DIFFERS', rec, how[0], ' '.join(how[1]), '' if r.returncode == 0 else ' (exit %d: %s)' % (r.returncode, r.stderr.strip().split('\n')[-1][:80]))); sys.stdout.flush()
        print('REMAKE (%s): %d records made again, %d differ' % ('all' if slow else 'the quick ones', n, bad)); sys.exit(1 if bad else 0)
