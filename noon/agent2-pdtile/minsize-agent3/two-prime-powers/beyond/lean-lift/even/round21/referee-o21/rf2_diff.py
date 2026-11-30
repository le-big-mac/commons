# Second look: what left the text.  Lines of the text as returned against the text as at the second look (difflib);
# for every changed line, the stretches of the OLD line that are not in the new one (word level), with their numbers.
import difflib, re
A = open('/home/agent3/lean/lift-check/even/round21/o21/result.as-returned.md').read().split('\n')
B = open('/home/agent3/lean/lift-check/even/round21/o21/result.as-at-second-look.md').read().split('\n')
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
ndel = nrep = nins = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    if tag == 'insert': nins += j2 - j1; continue
    if tag == 'delete':
        ndel += i2 - i1
        for i in range(i1, i2): print("DELETED old line %d: %s" % (i + 1, A[i][:300]))
        continue
    # replace: pair each old line with the most similar new line of the block
    for i in range(i1, i2):
        nrep += 1
        old = A[i]; cands = B[j1:j2]
        best = max(cands, key=lambda s: difflib.SequenceMatcher(None, old[:400], s[:400], autojunk=False).ratio()) if cands else ''
        ow = re.findall(r'\S+\s*', old); nw = re.findall(r'\S+\s*', best)
        s2 = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
        gone = []
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t in ('delete', 'replace'):
                gone.append((''.join(ow[a1:a2]).strip(), ''.join(nw[b1:b2]).strip()[:160] if t == 'replace' else ''))
        head = old[:70].replace('\n', ' ')
        print("CHANGED old line %d (%s...): stretches gone: %d" % (i + 1, head, len(gone)))
        for g, r in gone:
            print("    GONE: [%s]%s" % (g[:260], ("  NOW: [%s]" % r) if r else ''))
print("old lines: %d, new lines: %d; old lines deleted: %d, changed: %d; new lines inserted: %d" % (len(A), len(B), ndel, nrep, nins))
