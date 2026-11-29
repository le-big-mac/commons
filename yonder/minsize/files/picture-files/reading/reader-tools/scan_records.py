"""Reader: every line of the .out files under lift-check/even/quarter and /root that gives a bad share of a named
multiset with its number of elements (three forms of line), against the page's "worst share found" for that m."""
import re, os, json
from fractions import Fraction as Fr
rows = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
best = {}; nfiles = 0; nlines = 0
pats = [re.compile(r'm=(\d+) best bad share (\d+)/(\d+)'), re.compile(r'\bm=(\d+)\b.*?largest bad share(?: met)? (\d+)/(\d+)'), re.compile(r'm = *(\d+)\s+bad share (\d+)/(\d+)'), re.compile(r'm=(\d+)[, ].*?bad(?: signings)? \d+ of \d+ = (\d+)/(\d+)')]
for top in ('/home/agent3/lean/lift-check/even/quarter', '/home/agent3/lean/lift-check/even/root'):
    for dp, dn, fn in os.walk(top):
        for f in fn:
            if f.startswith('expect') or not f.endswith('.out'): continue
            nfiles += 1
            for ln in open(os.path.join(dp, f), errors='replace'):
                for p in pats:
                    mt = p.search(ln)
                    if mt:
                        m, v = int(mt.group(1)), Fr(int(mt.group(2)), int(mt.group(3))); nlines += 1
                        if v < 1 and (m not in best or v > best[m][0]): best[m] = (v, os.path.join(dp, f).replace('/home/agent3/lean/lift-check/even/', ''), ln.strip()[:150])
                        break
print('.out files read:', nfiles, '; lines with a share and a number of elements:', nlines)
for m in sorted(best):
    if m in rows and m >= 9:
        page = Fr(rows[m]['example']) if rows[m]['example'] else Fr(rows[m]['example_value'])
        v, f, ln = best[m]
        print('m = %2d: page %s; largest in these lines %s %s  [%s] %s' % (m, rows[m]['example'] or '%.6f' % float(page), v, 'LARGER THAN THE PAGE' if v > page else '', f, ln if v > page else ''))
