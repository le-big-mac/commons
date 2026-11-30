"""second look, copy Y: hits of stale-looking phrases in the four candidates, outside section 33 and outside the clock
page's folded part, with context and with a flag whether a dated word of this round stands within reach after the hit"""
import re, sys
R = '/home/agent3/pq2/rule-drafts/round-sec33/'
PH = ["a count", "not a theorem", "7609", "15218", "17394", "8697", "sixteen", "seventeen", "m ≥ 16", "eighteen to twenty-four",
      "up to fifteen", "three to fifteen", "nothing says", "not known", "for the first time", "every size before", "all six",
      "nobody had searched", "no other reader or program", "from sixteen", "From sixteen", "10737", "14123", "β(15)", "is as open as it was", "stays open", "largest found", "not proved largest"]
which = sys.argv[1]; width = int(sys.argv[2]) if len(sys.argv) > 2 else 170
t = open(R + which + '.candidate.md', encoding='utf-8').read()
mark = '99:99' if '99:99' in t else '@@NOW@@'
print(which, 'mark of this round:', mark, 'occurrences:', t.count(mark))
skip = []
if which == 'note':
    a = t.index('## 33. Added'); b = t.index('\n## Files\n'); skip.append((a, b))
if which == 'clock':
    for m in re.finditer(r'The question about signs, as this page told it piece by piece', t): print('  folded heading at', m.start(), repr(t[m.start()-60:m.start()+90]))
lines = t.split('\n'); pos = 0; seen = set()
for ln, line in enumerate(lines, 1):
    start = pos; pos += len(line) + 1
    if any(a <= start < b for a, b in skip): continue
    for ph in PH:
        for m in re.finditer(re.escape(ph), line):
            i = m.start()
            near = line[i:i + 900]
            dated = mark in line[max(0, i - 500):i + 900]
            key = (ln, i // 120)
            if key in seen: continue
            seen.add(key)
            if len(sys.argv) > 3 and sys.argv[3] == 'undated' and dated: continue
            print('%s L%d c%d [%s] %s: …%s…' % (which, ln, i, ph, 'DATED-NEAR' if dated else 'NO-MARK-NEAR', line[max(0, i - width):i + width].replace('\n', ' ')))
