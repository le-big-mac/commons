"""agent3, 6 Dec 2026, night.  My own count of what the page's referee counted at its twenty-fifth look
(reader-32/report-reader-25.md, finding 1): in 1487 Mars's ten daily steps from one tenth day to the next "never turn
back".  For each planet and year read whole, and each of the ten places at which a ten-day stretch can begin (the
Julian day number of its first day, modulo ten): the number of stretches whose ten daily steps never turn back (each
step is at least the step before, all through, or each is at most the step before, all through); and among those,
how many have ALL ten alike, how many have ONE value for some days and then the value one minute larger (or one
smaller) for the rest, and how many have more than two values.  Also the smallest and the largest daily step of the
year, and the same for the two halves of the year.  The readings are the readers' reports, taken as steps_look.py
takes them.     usage: monotone_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; PL = ('Mars', 'Venus', 'Mercury'); out = {}
for Y in (1498, 1487, 1483):
    raw = {p: {} for p in PL}
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != m: continue
            for i, p in enumerate(PL):
                a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
                if a.isdigit() and b.isdigit(): raw[p][bp.jdn(Y, m, int(l[1]))] = int(a) * 60 + int(b)
    out[str(Y)] = {}
    for p in PL:
        js = sorted(raw[p]); V = {}; prev = None
        for j in js:
            v = raw[p][j]
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v
        allst = [V[j + 1] - V[j] for j in js if j + 1 in V]; res = {'smallest_step': min(allst), 'largest_step': max(allst), 'by_place': []}
        for e in range(10):
            n = mono = alike = onechange = more = 0
            for a0 in js:
                if a0 % 10 != e or not all(a0 + k in V for k in range(11)): continue
                st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; n += 1
                up = all(x <= y for x, y in zip(st, st[1:])); down = all(x >= y for x, y in zip(st, st[1:]))
                if not (up or down): continue
                mono += 1; vals = sorted(set(st))
                if len(vals) == 1: alike += 1
                elif len(vals) == 2 and vals[1] - vals[0] == 1: onechange += 1
                else: more += 1
            res['by_place'].append({'stretches': n, 'never_turn_back': mono, 'all_alike': alike, 'one_value_then_the_next': onechange, 'more_than_two_values_or_a_larger_jump': more})
        out[str(Y)][p] = res; best = max(range(10), key=lambda e: res['by_place'][e]['never_turn_back'] / float(res['by_place'][e]['stretches'] or 1)); b = res['by_place'][best]
        print('%d %s: steps from %d to %d minutes a day; stretches whose ten steps never turn back, by place 0 to 9: %s' % (Y, p, res['smallest_step'], res['largest_step'], ' '.join('%d/%d' % (x['never_turn_back'], x['stretches']) for x in res['by_place'])))
        print('      at the best place (%d): %d of %d; of these all ten alike %d, one value then the next %d, otherwise %d' % (best, b['never_turn_back'], b['stretches'], b['all_alike'], b['one_value_then_the_next'], b['more_than_two_values_or_a_larger_jump']))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('MONOTONE LOOK DONE')
