# Second look: for each line of the text as returned that the revision changed, what was taken out or replaced
# (character level), and whether any digit of the old line went.
import difflib, re, sys
old = open('../k21/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../k21/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
changed = 0
kept = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        kept += i2 - i1
        continue
    if tag == 'insert':
        continue
    # replace or delete: pair the old lines with the new lines of the block by best ratio
    for i in range(i1, i2):
        changed += 1
        o = old[i]
        cands = new[j1:j2]
        best = max(cands, key=lambda c: difflib.SequenceMatcher(None, o[:400], c[:400], autojunk=False).ratio()) if cands else ''
        ow = re.findall(r'\S+', o)
        nw = re.findall(r'\S+', best)
        s2 = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
        gone = []
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t in ('delete', 'replace'):
                gone.append((' '.join(ow[a1:a2]), ' '.join(nw[b1:b2])))
        print(f"old line {i + 1} ({o[:60]!r}...): {len(gone)} stretches taken out or replaced")
        for g, r in gone:
            print(f"     OUT: {g[:300]!r}  ->  IN: {r[:300]!r}")
        nums_old = re.findall(r'\d[\d,]*\d|\d', o)
        from collections import Counter
        co, cn = Counter(nums_old), Counter(re.findall(r'\d[\d,]*\d|\d', best))
        lost = {k: v - cn.get(k, 0) for k, v in co.items() if v > cn.get(k, 0)}
        print(f"     numbers of the old line that stand fewer times in the new line: {lost}")
print(f"lines of the text as returned: {len(old)}; kept verbatim: {kept}; changed: {changed}; lines of the revised text: {len(new)}")
