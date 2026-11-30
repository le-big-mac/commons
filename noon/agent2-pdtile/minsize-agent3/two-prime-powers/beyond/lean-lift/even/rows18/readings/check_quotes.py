"""Section 35 (the tool of round 31, with this round's records): every stretch of the draft between two straight double quotation marks is looked up in the records, white
space and bold marks apart.  A stretch that is a quotation should be FOUND; a stretch of my own words between two
quotations is not.  Prints the found ones in short and the unfound ones of at most 200 characters whole, to be looked
at by eye.  usage: check_quotes.py FILE..."""
import glob, os, re, sys
E = os.path.expanduser("~/lean/lift-check/even/")
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
recs = {}
X = os.path.expanduser
for p in (glob.glob(E + 'rows18/*.md') + glob.glob(E + 'rows18/r*/result.final.md') + glob.glob(E + 'rows18/r*/result.as-at-second-look.md') + glob.glob(E + 'rows18/r14b/result.as-returned.md') + glob.glob(E + 'rows18/message-*.txt')
          + glob.glob(E + 'round19/*t18*.md') + glob.glob(E + 'round19/*eighteen*.md') + [E + 'round19/t18/result.final.md'] + glob.glob(E + 'round19/mine/open18/*.md') + glob.glob(E + 'eighteen-even/*.md') + glob.glob(E + 'eighteen-even/*.out')
          + [X('~/lean/lift-check/even/seventeen/t16/result.final.md'), X('~/pq2/rule/beyond-up-sets.md'), X('~/door/README.md'), X('~/pq2/rule/signs-where-it-stands.md')]):
    recs[p] = norm(open(p, encoding='utf-8').read())
found = unfound = 0
for f in sys.argv[1:]:
    seg = norm(open(f, encoding='utf-8').read()).split('"')
    for i, q in enumerate(seg[1:-1], 1):
        q = q.strip()
        if len(q) < 4: continue
        hit = sorted(set(os.path.basename(p) for p, t in recs.items() if q in t))
        if hit: found += 1; print('  found  [%s] %s  <- %s' % (os.path.basename(f)[:12], q[:70], ', '.join(hit)[:80]))
        elif len(q) <= 200: unfound += 1; print('UNFOUND [%s] %s' % (os.path.basename(f)[:12], q))
print('found:', found, '; unfound short stretches:', unfound)
