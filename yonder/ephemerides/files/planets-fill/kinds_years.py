"""agent3, 7 Dec 2026.  The kinds of two_kinds_look.py for ANY years read whole (the same six kinds, by the same
rules: alike, one-odd, spread, sorted, many, other), for Mars's ten-day stretches from the place ending in 3; with
the runs; and, for each of the ten places at which a ten-day stretch can begin, how many stretches of the year are
"spread" and in how many the ten steps never turn back.  Written before the sheet on 1485 and 1486 was sealed, and
tried on the six years known (it must give two_kinds_look.py's counts again).
usage: kinds_years.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}


def kind_of(st):
    vals = sorted(set(st)); mono = all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:]))
    if len(vals) == 1: return 'alike'
    if len(vals) == 2 and vals[1] - vals[0] == 1 and min(st.count(vals[0]), st.count(vals[1])) == 1: return 'one-odd'
    if len(vals) == 2 and vals[1] - vals[0] == 1: return 'sorted' if mono else 'spread'
    return 'many' if mono else 'other'


for Y in [int(a) for a in sys.argv[2:]]:
    raw = {}; lab = {}; unread = 0
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != mth: continue
            if l[2].strip().isdigit() and l[3].strip().isdigit(): j = bp.jdn(Y, mth, int(l[1])); raw[j] = int(l[2]) * 60 + int(l[3]); lab[j] = '%d.%d' % (int(l[1]), mth)
            else: unread += 1
    V = {}; prev = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    rows = []; byp = [{'stretches': 0, 'spread': 0, 'never_turn_back': 0} for e in range(10)]
    for a0 in sorted(V):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; k = kind_of(st); b = byp[a0 % 10]; b['stretches'] += 1; b['spread'] += (k == 'spread'); b['never_turn_back'] += (all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:])))
        if a0 % 10 == 3: rows.append({'from': lab[a0], 'gain': sum(st), 'steps': st, 'kind': k})
    runs = []
    for r in rows:
        if r['kind'] in ('alike', 'one-odd'):
            if runs: runs[-1][2] = r['from']; runs[-1][3] += 1
            continue
        if runs and runs[-1][0] == r['kind']: runs[-1][2] = r['from']; runs[-1][3] += 1
        else: runs.append([r['kind'], r['from'], r['from'], 1])
    cnt = {k: sum(r['kind'] == k for r in rows) for k in ('spread', 'sorted', 'many', 'alike', 'one-odd', 'other')}
    back = [j for j in sorted(V) if j + 1 in V and V[j + 1] < V[j] and abs(V[j + 1] - V[j]) <= 30]; spans = []
    for j in back:
        if spans and j - spans[-1][1] <= 3: spans[-1][1] = j
        else: spans.append([j, j])
    spans = [[lab[a], lab[b + 1] if b + 1 in lab else lab[b]] for a, b in spans if b - a >= 5]
    out[str(Y)] = {'stretches': rows, 'runs': runs, 'count': cnt, 'by_place': byp, 'cells_of_mars_open': unread, 'going_backward': spans}
    print('%d Mars, %d stretches from the place ending in 3: %s; cells of Mars left open: %d; goes backward %s' % (Y, len(rows), ', '.join('%s %d' % kv for kv in cnt.items()), unread, '; '.join('from %s to %s' % (a, b) for a, b in spans) or 'on no run of days'))
    print('   runs (stretches all alike or with one odd minute go with the run before): ' + '; '.join('%s %s to %s (%d)' % (a, b, c, n) for a, b, c, n in runs))
    print('   by place 0 to 9, spread stretches: %s; stretches whose steps never turn back: %s' % (' '.join(str(b['spread']) for b in byp), ' '.join('%d/%d' % (b['never_turn_back'], b['stretches']) for b in byp)))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('KINDS DONE')
