# DIFF-F: every occurrence of "referee" in the revised text that is not in the text as returned, with its sentence; and every quotation
# in the revised text that is attributed to the referee, held against the saved report word for word.
import re, sys
old = open('../o23/result.as-returned.md', encoding='utf-8').read()
new = open('../o23/result.as-at-second-look.md', encoding='utf-8').read()
rep = open('../report-referee-o23.md', encoding='utf-8').read()
def norm(s):
    return re.sub(r'\s+', ' ', s.replace('**', '').replace('`', ''))
repn = norm(rep)
oldlines = set(old.split('\n'))
mode = sys.argv[1]
if mode == 'quotes':
    # all stretches between double quotes in new lines that differ from old lines, of at least 4 words
    n = 0; bad = 0
    for ln, line in enumerate(new.split('\n'), 1):
        if line in oldlines:
            continue
        for m in re.finditer(r'"([^"]{12,})"', line):
            q = m.group(1)
            if len(q.split()) < 3:
                continue
            n += 1
            inrep = norm(q).strip() in repn
            inold = norm(q).strip() in norm(old)
            if not inrep:
                bad += 1
                print('line %d: NOT in the report%s: "%s"' % (ln, ' (stands in the text as returned)' if inold else '', q[:300]))
    print('quotations of three words or more in changed or added lines: %d; not found word for word in the saved report: %d' % (n, bad))
else:
    sents = []
    for ln, line in enumerate(new.split('\n'), 1):
        if line in oldlines:
            continue
        for m in re.finditer(r'referee|report', line):
            s = max(0, m.start() - 220); e = min(len(line), m.end() + 260)
            sents.append((ln, m.start(), line[s:e]))
    last = (-1, -1000)
    k = 0
    for ln, pos, s in sents:
        if ln == last[0] and pos - last[1] < 300:
            last = (ln, pos)
            continue
        last = (ln, pos); k += 1
        print('--- line %d, col %d: ...%s...' % (ln, pos, s))
    print('occurrences shown:', k)
