"""box_arrivals.py BOXDIR BOX.tsv -- a check of the box against the paper's own news columns.  In the recognised words of pages 2 and 3 of every
issue the heading "... DAYS LATER FROM EUROPE" is looked for (the machine garbles it: "LATER FROM EUROPE" is enough, with what stands before
it), and "ARRIVAL OF THE" with a steamer's name.  Each such issue is set beside the box of that morning: did Liverpool's date move that
day, and if not, how many issues later did it move?  And the other way: each day the box moved, with or without such a heading.  Prints
both lists and the counts.  The headings are the machine's reading and are not complete: a heading it could not read is not found."""
import csv, datetime, glob, os, re, sys
B = sys.argv[1]; R = sorted(csv.DictReader(open(sys.argv[2], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE), key=lambda r: r['date'])
HEAD = re.compile(r'(?i)([A-Za-z*\-]{2,12}\s+)?DAYS?\s+LATER\s+FROM\s+EUROPE'); SHIP = re.compile(r'(?i)ARR[A-Z]VAL\s+OF\s+THE\s+(?:STEAM\w*\s+)?(HIBERNIA|CAMBRIA|BRITANNIA|CALEDONIA|ACADIA|GREAT\s+WESTERN|GREAT\s+BRITAIN)')
found = {}
for r in R:
    hits = []
    for pg in (2, 3):
        f = os.path.join(B, r['date'], 'p%02d.txt' % pg)
        if not os.path.exists(f): continue
        t = open(f, encoding='utf-8', errors='replace').read()
        for m in HEAD.finditer(t):
            if m.group(0) == m.group(0).upper(): hits.append('p%d "%s"' % (pg, re.sub(r'\s+', ' ', m.group(0))))          # the heading is in capitals; the phrase in running text is not counted
        for m in SHIP.finditer(t): hits.append('p%d "%s"' % (pg, re.sub(r'\s+', ' ', m.group(0))))
    if hits: found[r['date']] = hits
moved = {b['date']: (a['liverpool'], b['liverpool']) for a, b in zip(R, R[1:]) if a['liverpool'] != b['liverpool']}; days = [r['date'] for r in R]
print('issues with page 2 in hand: %d of %d' % (sum(1 for r in R if os.path.exists(os.path.join(B, r['date'], 'p02.txt'))), len(R)))
print('A. Issues with a heading of news from Europe, and the box that morning')
same = later = never = 0
for d in sorted(found):
    i = days.index(d); nxt = next((x for x in days[i:] if x in moved), None); lag = days.index(nxt) - i if nxt else None
    if lag == 0: same += 1; say = 'the box moved the same morning (%s -> %s)' % moved[d]
    elif lag is not None and lag <= 8: later += 1; say = 'the box moved %d issue%s later, on %s (%s -> %s)' % (lag, '' if lag == 1 else 's', nxt, moved[nxt][0], moved[nxt][1])
    else: never += 1; say = 'the box did not move within eight issues'
    print('  %s: %s | %s' % (d, '; '.join(found[d][:3]), say))
print('  %d such issues: the box moved the same morning on %d, later on %d, not within eight issues on %d' % (len(found), same, later, never))
print('B. Each move of the box, and whether that issue has such a heading')
for d in sorted(moved): print('  %s: %s -> %s | %s' % (d, moved[d][0], moved[d][1], '; '.join(found[d][:2]) if d in found else 'no heading found'))
print('  %d moves; a heading found on %d of them' % (len(moved), sum(1 for d in moved if d in found)))
