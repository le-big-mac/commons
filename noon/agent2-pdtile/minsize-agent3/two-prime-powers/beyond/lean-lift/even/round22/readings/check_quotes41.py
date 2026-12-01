"""Section 41: every stretch between two straight double quotation marks in the files named is looked up in the records
of the round (white space and bold marks apart).  A stretch that is a quotation should be FOUND; a stretch of my own
words between two quotations is not.  Prints the unfound ones of at most 220 characters whole, to be looked at by eye.
usage: check_quotes41.py FILE..."""
import glob, os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/round22/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
recs = {}
for p in glob.glob(E + '*/result.final.md') + glob.glob(E + 'report-referee-*.md') + glob.glob(E + 'score-*.md') + glob.glob(E + 'brief-twenty-two-*.md') + [E + 'plan/plan22.md', E + 'searches-in-print.md']:
    recs[p] = norm(open(p, encoding='utf-8').read())
found = unfound = 0
for f in sys.argv[1:]:
    seg = norm(open(f, encoding='utf-8').read()).split('"')
    for i, q in enumerate(seg[1:-1], 1):
        q = q.strip()
        if len(q) < 4: continue
        hit = sorted(set(p[len(E):] for p, t in recs.items() if q in t))
        if hit: found += 1
        elif len(q) <= 220: unfound += 1; print('UNFOUND [%s] %s' % (os.path.basename(f)[:16], q))
print('found:', found, '; unfound short stretches:', unfound)
