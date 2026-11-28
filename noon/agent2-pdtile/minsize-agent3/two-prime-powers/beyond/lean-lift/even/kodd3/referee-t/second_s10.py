# second look: every "Old:" wording of section 10 must stand in the text as returned, every "New:" wording in the text as it
# stands before section 10 (with the renumbering rule that section 10 states: OLD has the numbers as returned)
A = open('/home/agent3/lean/lift-check/even/kodd3/t/result.as-returned.md').read()
B = open('/home/agent3/lean/lift-check/even/kodd3/t/result.md').read()
i10 = B.index('\n## 10. Changes after the referee')
head, s10 = B[:i10], B[i10:].split('\n')
label = None; i = 0; res = []
while i < len(s10):
    s = s10[i]
    if s.startswith('**') and '.' in s[:8]: label = s[2:s.index('.')]
    if s in ('Old:', 'New:') and i + 1 < len(s10) and s10[i + 1].startswith('````'):
        j = i + 2; blk = []
        while not s10[j].startswith('````'): blk.append(s10[j]); j += 1
        text = '\n'.join(blk)
        where = A if s == 'Old:' else head
        res.append((label, s, len(text), text in where, text[:60]))
        i = j
    i += 1
bad = [r for r in res if not r[3]]
print('wordings in section 10:', len(res), '(Old:', sum(r[1] == 'Old:' for r in res), ', New:', sum(r[1] == 'New:' for r in res), '); found where they belong:', len(res) - len(bad))
for r in bad: print('  NOT FOUND:', r[0], r[1], r[2], 'chars:', r[4])
