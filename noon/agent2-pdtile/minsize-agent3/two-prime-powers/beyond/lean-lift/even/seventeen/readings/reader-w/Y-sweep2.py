"""second look, copy Y: hits of stale-looking phrases in the OLD text of the four candidates (outside the pieces of this
round, outside section 33, outside the clock page's folded part), with the distance to the next piece of this round"""
import re, sys, glob, os
R = '/home/agent3/pq2/rule-drafts/round-sec33/'
PH = ["a count", "not a theorem", "7609", "15218", "17394", "8697", "sixteen", "seventeen", "m ≥ 16", "eighteen to twenty-four",
      "up to fifteen", "three to fifteen", "nothing says", "not known", "for the first time", "every size before", "all six",
      "nobody had searched", "no other reader or program", "from sixteen", "From sixteen", "10737", "14123", "is as open as it was",
      "stays open", "largest found", "not proved largest", "57554", "218838", "835224", "open for each given even", "is open for each"]
which = sys.argv[1]; width = int(sys.argv[2]) if len(sys.argv) > 2 else 170; far = int(sys.argv[3]) if len(sys.argv) > 3 else 0
t = open(R + which + '.candidate.md', encoding='utf-8').read()
new = []
for f in sorted(glob.glob(R + '*.txt')):
    b = os.path.basename(f)
    if not re.match(r'(sec\d\d-|files-entry|front-|signs-|clock-)', b): continue
    p = open(f, encoding='utf-8').read().rstrip('\n')
    if not p.strip(): continue
    k = t.find(p)
    if k >= 0: new.append((k, k + len(p), b))
if which == 'note':
    a = t.index('## 33. Added'); b = t.index('\n## Files\n'); new.append((a, b, 'SECTION 33'))
if which == 'clock':
    for a_, b_ in (("**For three to seventeen marks the worst case is known exactly**", None), ("the worst case exactly from eighteen marks on,", None)):
        k = t.find(a_); new.append((k, k + len(a_), 'REPLACED'))
    ks = [m.start() for m in re.finditer(re.escape('The question about signs, as this page told it piece by piece'), t)]
    print('folded-part heading positions:', ks, [t[k - 80:k + 100].replace('\n', ' ') for k in ks])
new.sort()
print(which, 'pieces found:', [(b, a) for a, e, b in new])
def in_new(i): return any(a <= i < e for a, e, _ in new)
def next_new(i, lineend): 
    c = [a - i for a, e, _ in new if i <= a <= lineend]
    return min(c) if c else None
pos = 0; seen = set()
for ln, line in enumerate(t.split('\n'), 1):
    start = pos; pos += len(line) + 1
    for ph in PH:
        for m in re.finditer(re.escape(ph), line):
            i = start + m.start()
            if in_new(i): continue
            key = (ln, m.start() // 100)
            if key in seen: continue
            seen.add(key)
            d = next_new(i, start + len(line))
            if d is not None and d < far: continue
            print('%s L%d c%d [%s] next piece of this round: %s: …%s…' % (which, ln, m.start(), ph, d, line[max(0, m.start() - width):m.start() + width]))
