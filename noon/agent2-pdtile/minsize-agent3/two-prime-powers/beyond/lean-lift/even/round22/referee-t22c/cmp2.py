# Second look: which lines of the text as returned do not stand verbatim in the text at second look, and which number
# tokens of such a line are missing from the new line that begins alike.
import re, sys, collections
old = open('../t22/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../t22/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
newset = set(new)
num = re.compile(r'\d+')
def head(s): return s[:28]
nh = collections.defaultdict(list)
for i, s in enumerate(new): nh[head(s)].append(i)
same = 0; changed = []
for i, s in enumerate(old):
    if s in newset: same += 1
    else: changed.append(i)
print("lines as returned: %d; verbatim in the new text: %d; not verbatim: %d" % (len(old), same, len(changed)))
for i in changed:
    s = old[i]; cands = nh.get(head(s), [])
    if not cands:
        print("  old line %d (%s...): NO new line begins alike" % (i + 1, s[:60])); continue
    j = max(cands, key=lambda j: len(set(num.findall(new[j])) & set(num.findall(s))))
    co, cn = collections.Counter(num.findall(s)), collections.Counter(num.findall(new[j]))
    miss = sorted((k for k in co if cn[k] < co[k]), key=lambda k: -len(k))
    print("  old line %d -> new line %d (%s...): %d number tokens, fewer in the new line: %s" % (i + 1, j + 1, s[:44].replace('\n', ' '), sum(co.values()), miss[:30]))
