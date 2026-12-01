# Second look: which lines of the text as returned changed, and which number tokens changed in them.
# usage: numdiff.py OLD NEW
import sys, re, difflib

old = open(sys.argv[1], encoding='utf-8').read().split('\n')
new = open(sys.argv[2], encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
tok = re.compile(r'\S+')
num = re.compile(r'\d')
same = 0
changed = []
deleted = []
inserted = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        same += i2 - i1
    elif tag == 'insert':
        inserted += j2 - j1
    elif tag == 'delete':
        deleted += list(range(i1, i2))
    else:
        # pair old lines with the most similar new lines of the block
        used = set()
        for i in range(i1, i2):
            best, bj = 0.0, None
            for j in range(j1, j2):
                if j in used:
                    continue
                # cheap similarity: common prefix length / length
                a, b = old[i], new[j]
                k = 0
                m = min(len(a), len(b), 80)
                while k < m and a[k] == b[k]:
                    k += 1
                r = k / max(1, m)
                if r > best:
                    best, bj = r, j
            if bj is not None and best > 0.2:
                used.add(bj)
                changed.append((i, bj))
            else:
                deleted.append(i)
        inserted += (j2 - j1) - len(used)
print('lines as returned: %d; unchanged: %d; changed in place: %d; deleted: %d; lines of the new text that are new: %d (of %d)'
      % (len(old), same, len(changed), len(deleted), inserted, len(new)))
for i in deleted:
    print('DELETED old line %d: %s' % (i + 1, old[i][:160]))
for i, j in changed:
    a = tok.findall(old[i])
    b = tok.findall(new[j])
    s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
    rem, add = [], []
    remw = addw = 0
    for tag, a1, a2, b1, b2 in s2.get_opcodes():
        if tag == 'equal':
            continue
        remw += a2 - a1
        addw += b2 - b1
        rem += [t for t in a[a1:a2] if num.search(t)]
        add += [t for t in b[b1:b2] if num.search(t)]
    print('CHANGED old %d -> new %d [%s]: words removed %d, added %d' % (i + 1, j + 1, old[i][:70], remw, addw))
    print('     number tokens removed: %s' % ' '.join(rem[:80]))
    if len(add) <= 60:
        print('     number tokens added:   %s' % ' '.join(add))
    else:
        print('     number tokens added:   %d tokens (a long addition)' % len(add))
