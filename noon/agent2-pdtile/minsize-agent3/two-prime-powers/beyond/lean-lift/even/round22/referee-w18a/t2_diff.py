"""Second look: what of the text as returned no longer stands (the stretches deleted or replaced), line by line."""
import difflib, re
old = open('/home/agent3/lean/lift-check/even/round22/w18/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round22/w18/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
gone = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if tag == 'insert':
        print('INSERTED new lines %d-%d' % (j1 + 1, j2)); continue
    for i in range(i1, i2):
        o = old[i]
        # the new line that keeps most of it
        cands = [c for c in new if c[:40] == o[:40]] or new[j1:j2]
        best = max(cands, key=lambda c: difflib.SequenceMatcher(None, o[:300], c[:300], autojunk=False).ratio()) if cands else ''
        ow = re.findall(r'\S+', o); nw = re.findall(r'\S+', best)
        s2 = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
        rem = [' '.join(ow[a1:a2]) for t, a1, a2, b1, b2 in s2.get_opcodes() if t in ('delete', 'replace')]
        print('OLD LINE %d (%s...): %d stretches no longer stand' % (i + 1, o[:50], len(rem)))
        for r in rem:
            gone += 1
            print('      - ' + (r if len(r) < 330 else r[:160] + ' [...] ' + r[-120:]))
print('stretches of the text as returned that no longer stand:', gone)
