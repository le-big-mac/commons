import re, difflib
new = open('/home/agent3/lean/lift-check/even/kodd2/c/result.md', encoding='utf-8').read()
sec9 = new[new.index('\n## 9. Changes after the referee'):]
entries = re.split(r'\n\*\*(\d+)\. ', sec9)
for k in range(1, len(entries), 2):
    num = int(entries[k]); txt = entries[k+1]
    if num not in (4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 19): continue
    o = re.findall(r'\nOld[^\n]*:\n```\n(.*?)\n```', txt, flags=re.S)[0]; n = re.findall(r'\nNew[^\n]*:\n```\n(.*?)\n```', txt, flags=re.S)[0]
    wa, wb = o.split(' '), n.split(' ')
    print("== entry", num, "(old %d words, new %d words)" % (len(wa), len(wb)))
    for t, x1, x2, y1, y2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if t != 'equal': print("   - [%s]\n   + [%s]" % (' '.join(wa[x1:x2])[:700], ' '.join(wb[y1:y2])[:900]))
