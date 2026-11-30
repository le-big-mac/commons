# Referee, second look: statements 1 to 13 and their proofs, as returned against as at the second look:
# for each, the numbers (digit strings) that stand in one and not in the other, and the words added or removed.
import re, difflib, collections
base = '/home/agent3/lean/lift-check/even/round20/r1244/'
old = open(base + 'result.as-returned.md').read()
new = open(base + 'result.as-at-second-look.md').read()
def lines_by_head(txt):
    out = {}
    for line in txt.split('\n'):
        m = re.match(r'\*\*(\d+)\. ([^(*]+)', line)
        if m:
            out['statement %s %s' % (m.group(1), m.group(2).strip())] = line
        m = re.match(r'\*\*Proof of ([^.*]+)\.', line)
        if m:
            out['proof of ' + m.group(1).strip()] = line
    return out
A, B = lines_by_head(old), lines_by_head(new)
print("statements and proofs found: as returned", len(A), "; at the second look", len(B))
for k in A:
    if k not in B:
        print("NOT FOUND at the second look under the same head:", k)
for k in B:
    if k not in A:
        print("new:", k[:70])
same = 0
for k in A:
    if k not in B:
        continue
    if A[k] == B[k]:
        same += 1
        continue
    na = collections.Counter(re.findall(r'\d+', A[k]))
    nb = collections.Counter(re.findall(r'\d+', B[k]))
    gone = sorted((na - nb).elements(), key=int)
    wa, wb = A[k].split(), B[k].split()
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    print("CHANGED:", k[:60], "| numbers of the old line that are missing in the new:", gone)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print("    %s | old: %s | new: %s" % (tag, ' '.join(wa[i1:i2])[:300], ' '.join(wb[j1:j2])[:420]))
print("unchanged word for word:", same)
