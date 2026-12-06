"""agent3, 6 Dec 2026.  The first ten years, for the page (after the sheets; a count on no sheet of its own): for the
four pairs four years apart in which the later year is the earlier over again (1477 and 1481, 1478 and 1482, 1479
and 1483, 1480 and 1484): the commonest value of the same-date difference, on how many of the common dates it
stands, the longest run of days on which the difference does not change, and where that run stands; the same for the
two pairs that are no such copies (1475 and 1479, 1476 and 1480).  The numbers of changes are cycle_count.py's
(cycle.json), read here and printed beside.     usage: first_decade.py OUT.json"""
import sys, io, json, collections
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']
C = json.load(open('cycle.json')); MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']; out = {}
for a, b in ((1477, 1481), (1478, 1482), (1479, 1483), (1480, 1484), (1475, 1479), (1476, 1480)):
    A, B = load(a), load(b); seq = []
    for m in range(1, 13):
        for d in range(1, 32):
            k = (m, d)
            if k in A and k in B and k != (2, 29): v = (B[k][0] - A[k][0]) % 21600; seq.append((k, v - 21600 if v > 10800 else v))
    cnt = collections.Counter(v for _, v in seq); top, n = cnt.most_common(1)[0]; best = (0, None, None); i = 0
    while i < len(seq):
        j = i
        while j + 1 < len(seq) and seq[j + 1][1] == seq[i][1]: j += 1
        if j - i + 1 > best[0]: best = (j - i + 1, seq[i][0], seq[j][0])
        i = j + 1
    key = '%d-%d' % (a, b); out[key] = {'dates': len(seq), 'commonest': top, 'commonest_days': n, 'longest_run': best[0], 'run_from': '%d %s' % (best[1][1], MN[best[1][0] - 1]), 'run_to': '%d %s' % (best[2][1], MN[best[2][0] - 1]), 'changes': C[key]['changes'], 'circle_changes': C[key]['circle_changes'], 'values': {str(v): c for v, c in sorted(cnt.items())}}
    print('%s: %d common dates; the commonest difference %+d on %d of them; the longest run without a change: %d days (%s to %s); changes %d (two rounded circles %d); values %s' % (key, len(seq), top, n, best[0], out[key]['run_from'], out[key]['run_to'], C[key]['changes'], C[key]['circle_changes'], ' '.join('%+d:%d' % (v, c) for v, c in sorted(cnt.items()))))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
