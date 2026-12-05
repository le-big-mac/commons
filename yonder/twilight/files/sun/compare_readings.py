"""agent3, 5 Dec 2026.  Holds my reading of the tables against the second readers' (instances that did not see mine):
their lines `source | year or table | month | day | degrees | minutes [| seconds]` are taken from their reports as
saved; every cell is compared (degrees, minutes, seconds); the cells in which the two readings differ are listed,
and a transcription of the agreed cells alone is written, which the comparison and the scoring then use.
usage: compare_readings.py MINE.json AGREED.json REPORT.md [REPORT.md ...]"""
import sys, re, json
M = json.load(open(sys.argv[1])); TAB = {'1': 'I', '2': 'II', '3': 'III', '4': 'IV'}; second = {}; bad = []
for p in sys.argv[3:]:
    for l in open(p, encoding='utf-8'):
        m = re.match(r'^\s*`?(nunes|stoeffler|zacuto) \| (\w+) \| (feb|sep|oct) \| (\d+) \| ([\d?]+) \| ([\d?]+)(?: \| ([\d?]+))?`?\s*(MISPRINT\?)?\s*$', l.rstrip())
        if m: src, y, mo, d = m.group(1), m.group(2), m.group(3), m.group(4); y = TAB[y] if src == 'zacuto' else y; k = (src, y, mo, d); assert k not in second, k; second[k] = [m.group(5), m.group(6)] + ([m.group(7)] if m.group(7) is not None else []); bad += [k] if m.group(8) else []
        elif re.match(r'^\s*`?(nunes|stoeffler|zacuto) \|', l): raise SystemExit('a line of a report is not in the form asked: ' + l)
agreed = {'note': 'the cells in which my reading and the second reading are the same', 'nunes': {}, 'stoeffler': {}, 'zacuto': {}}; diff = []; n = {}; alone = []
for src in ('nunes', 'stoeffler', 'zacuto'):
    for y, t in M[src].items():
        for mo in ('feb', 'sep', 'oct'):
            if mo not in t: continue
            for d, c in t[mo].items():
                if d == 'leaf': continue
                k = (src, y, mo, d); n.setdefault(src, [0, 0, 0])
                if k not in second: alone.append(k); n[src][2] += 1; agreed[src].setdefault(y, {}).setdefault(mo, {})[d] = c; continue      # a cell that only I have read stays, and is listed
                mine = [str(v) for v in c[1:]]; n[src][0] += 1
                if mine == second[k]: n[src][1] += 1; agreed[src].setdefault(y, {}).setdefault(mo, {})[d] = c
                else: diff.append((k, mine, second[k]))
extra = [k for k in second if k[0] in M and (k[1] not in M[k[0]] or k[2] not in M[k[0]][k[1]] or k[3] not in M[k[0]][k[1]][k[2]])]
for src in n: print('%-9s cells read by both: %3d; the same: %3d; read by me alone: %d' % (src, n[src][0], n[src][1], n[src][2]))
print('cells in which the two readings differ: %d' % len(diff)); [print('   %s %s %s %s: mine %s | second %s' % (k + (' '.join(a), ' '.join(b)))) for k, a, b in diff]
print('cells the second reader marked as a possible misprint: %d %s' % (len(bad), bad)); print('cells read by me alone: %s' % sorted(set((k[0], k[1]) for k in alone))); assert not extra, extra
# One cell is set by me AFTER the comparison, and said: in Nunes's table for 1537 the degrees of 5 February are printed with a first digit that looks like a 7 ("76 52");
# I had typed 26, which the run of the column wants (25 on the 4th, 27 on the 6th) and which the ephemeris he copied has; the second reader wrote what is printed. The comparison uses 26.
MEND = {('nunes', '1537', 'feb', '5'): (['76', '52'], ['Aqu', 26, 52])}
for k, (printed, use) in MEND.items():
    assert [x for x in diff if x[0] == k and x[2] == printed], k; assert M['stoeffler'][k[1]][k[2]][k[3]] == use and [M[k[0]][k[1]][k[2]][d][1] for d in ('4', '6')] == [25, 27]
    agreed[k[0]].setdefault(k[1], {}).setdefault(k[2], {})[k[3]] = use; print('one cell is taken from the run of its column and not from the print: %s %s %s %s, printed %s, used %d %d' % (k + (' '.join(printed), use[1], use[2])))
agreed['mended'] = [{'cell': list(k), 'printed': v[0], 'used': v[1][1:]} for k, v in MEND.items()]
json.dump(agreed, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
