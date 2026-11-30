"""agent3, 30 November 2026.  After an author's last replacements (the round on the open rows): for every replacement of the
referees' second looks (Old -> New) say how often the Old stood in the text as at the second look, whether it still stands in the
final text, and whether the New stands there.  The label of a pair is the nearest line above it that names it (it carries REQUIRED
or OFFERED, or begins with a name like O1a).  As round19/mine/check_last.py, for reports whose pairs are headed otherwise.
usage: check_last_rows.py FINAL AS_AT_SECOND_LOOK REPORT-2.md [REPORT-2.md ...]"""
import re, sys
fin = open(sys.argv[1], encoding='utf-8').read(); was = open(sys.argv[2], encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
F, W = flat(fin), flat(was); bad = 0; n = 0
for rep in sys.argv[3:]:
    t = open(rep, encoding='utf-8').read()
    for m in re.finditer(r'Old: (`+)(.*?)\1[ \t]*\n\s*(?:- )?New: (`+)(.*?)\3[ \t]*(?:\n|$)', t, re.S):
        above = [l for l in t[:m.start()].split('\n') if re.search(r'REQUIRED|OFFERED', l) or re.match(r'\*{0,2}[RO]\d+[a-z]?\b', l)]
        label = above[-1].strip()[:44] if above else '?'
        kind = 'REQUIRED' if 'REQUIRED' in label else 'OFFERED'
        old, new = flat(m.group(2)), flat(m.group(4)); n += 1
        ok = F.count(new) >= 1 and (F.count(old) == 0 or old in new)
        if kind == 'REQUIRED' and not ok: bad += 1
        print('%-22s | %-46s | old at second look: %d | old now: %d | new now: %d %s' % (rep.split('report-referee-')[1][:-3], label, W.count(old), F.count(old), F.count(new), '' if ok else ('   <-- NOT MADE AS GIVEN' if kind == 'REQUIRED' else '   (not word for word)')))
print('pairs read: %d; required replacements not made as given: %d' % (n, bad))
