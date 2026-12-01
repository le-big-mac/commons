# Referee, second look: which lines of parts 1 and 2 of the text as returned changed, and how (word level)
import difflib, re
old = open('../r1066/result.as-returned.md').read().split('\n')
new = open('../r1066/result.as-at-second-look.md').read().split('\n')
newset = set(new)
def part(lines, a, b):
    i = next(k for k, l in enumerate(lines) if l.startswith(a)); j = next(k for k, l in enumerate(lines) if l.startswith(b))
    return lines[i:j]
o12 = part(old, '## 1. What is claimed', '## 3. The tests')
n12 = part(new, '## 1. What is claimed', '## 3. The tests')
changed = [l for l in o12 if l.strip() and l not in newset]
print("lines of parts 1 and 2 as returned: %d not empty; %d of them do not stand verbatim in the revised text" % (sum(1 for l in o12 if l.strip()), len(changed)))
numre = re.compile(r'\d[\d,]*')
for l in changed:
    best = max(n12, key=lambda m: difflib.SequenceMatcher(None, l[:300], m[:300]).quick_ratio())
    a = l.split(' '); b = best.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    rem = []; add = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('replace', 'delete'): rem.append(' '.join(a[i1:i2]))
        if tag in ('replace', 'insert'): add.append(' '.join(b[j1:j2]))
    print("\n== as returned: %s ..." % l[:70])
    for r in rem: print("   REMOVED: %s" % r[:400])
    for r in add: print("   ADDED:   %s" % r[:260])
