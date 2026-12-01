# Referee's second look: what was DELETED from the text as returned (word level), line by line.
import difflib, re, sys
a = open('../r886/result.as-returned.md', encoding='utf-8').read().split('\n')
b = open('../r886/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
nchanged = 0
ndeleted_lines = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    if tag == 'insert':
        continue
    if tag == 'delete':
        for i in range(i1, i2):
            if a[i].strip():
                ndeleted_lines += 1
                print("LINE DELETED %d: %s" % (i + 1, a[i][:200]))
        continue
    # replace: pair the old lines with the most similar new lines
    news = b[j1:j2]
    for i in range(i1, i2):
        old = a[i]
        if not old.strip():
            continue
        best = max(news, key=lambda x: difflib.SequenceMatcher(None, old[:400], x[:400], autojunk=False).ratio()) if news else ''
        wo = re.findall(r'\S+', old)
        wn = re.findall(r'\S+', best)
        s2 = difflib.SequenceMatcher(None, wo, wn, autojunk=False)
        dels = []
        for t, x1, x2, y1, y2 in s2.get_opcodes():
            if t in ('delete', 'replace'):
                dels.append((' '.join(wo[x1:x2]), ' '.join(wn[y1:y2]) if t == 'replace' else ''))
        nchanged += 1
        print("old line %d (%s...): %d stretches deleted or replaced" % (i + 1, old[:50], len(dels)))
        for d, r in dels:
            print("     - [%s]" % d[:300])
            if r:
                print("     + [%s]" % r[:300])
print("old lines changed:", nchanged, "; old lines deleted whole:", ndeleted_lines, "; lines:", len(a), "->", len(b))
