# Referee, second look: does the text's own list of changes (its section 9) account for every difference between the
# text as returned and the text as it now stands (before section 9)?  Parse the entries (Old / New blocks), apply them
# to the text as returned, and show what is left over.
import re, sys, difflib
old = open('/home/agent3/lean/lift-check/even/kodd2/c/result.as-returned.md', encoding='utf-8').read()
new = open('/home/agent3/lean/lift-check/even/kodd2/c/result.md', encoding='utf-8').read()
i9 = new.index('\n## 9. Changes after the referee')
body, sec9 = new[:i9], new[i9:]
entries = re.split(r'\n\*\*(\d+)\. ', sec9)
T = old; added = []; problems = []
print("entries found:", (len(entries) - 1)//2)
for k in range(1, len(entries), 2):
    num = int(entries[k]); txt = entries[k+1]
    head = txt.split('\n', 1)[0]
    blocks = re.findall(r'\n(Old|New)[^\n]*:\n```\n(.*?)\n```', txt, flags=re.S)
    kinds = [b[0] for b in blocks]
    o = [b[1] for b in blocks if b[0] == 'Old']; n = [b[1] for b in blocks if b[0] == 'New']
    status = []
    if len(o) == len(n) and o:
        for a, b in zip(o, n):
            c = T.count(a)
            if c == 0: problems.append((num, 'old wording not found in the text as returned (or already replaced)')); status.append('OLD NOT FOUND')
            else:
                T = T.replace(a, b); status.append('replaced %d' % c)
            if body.count(b) == 0: problems.append((num, 'new wording not found in the text as it stands')); status.append('NEW NOT FOUND')
    elif n and not o:
        for b in n:
            added.append((num, b)); status.append('addition, %d characters, found in text: %s' % (len(b), body.count(b)))
    else:
        status.append('blocks: ' + str(kinds))
    print("%2d. %s | %s" % (num, head[:95], '; '.join(status)))
# what is left: differences between T (as returned + listed replacements) and the body
sm = difflib.SequenceMatcher(None, T.split('\n'), body.split('\n'), autojunk=False)
left = 0
for tag, a1, a2, b1, b2 in sm.get_opcodes():
    if tag == 'equal': continue
    A = '\n'.join(T.split('\n')[a1:a2]); B = '\n'.join(body.split('\n')[b1:b2])
    # is the inserted text one of the listed additions?
    Bs = B
    for num, blk in added:
        Bs = Bs.replace(blk, '')
    if tag == 'insert' and Bs.strip() == '': continue
    left += 1
    print("\nLEFT OVER (%s): old lines %d-%d, new lines %d-%d" % (tag, a1+1, a2, b1+1, b2))
    # word-level detail
    wa, wb = A.split(' '), Bs.split(' ')
    s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    for t, x1, x2, y1, y2 in s2.get_opcodes():
        if t != 'equal': print("   -", ' '.join(wa[x1:x2])[:600], "\n   +", ' '.join(wb[y1:y2])[:600])
print("\nproblems:", problems); print("left-over hunks:", left)
