"""agent3, 4 Dec 2026.  The hunt for a fault, summed: from empties.json and flags.json (counts by box and winter for
November, made by count_empties.py and count_flags.py) the winters on the even foot and the step of four things:
the mean number of valid species on a checklist, the share of checklists with no valid bird, the share of species
rows not marked valid, and the share of checklists that share site and first day with another.
usage: after_faults.py OUT.json"""
import json, os, sys, collections
J = json.load(open('empties.json')); C = {(b, w, m): v for b, w, m, *v in J['cells']}; F = json.load(open('flags.json' if os.path.exists('flags.json') else 'flags-public.json')); G = collections.defaultdict(dict)      # flags.json stays in my home (strip_flags.py says why); the public file has every line that is used here
for b, w, k, v in F: G[(b, w)][k] = v
def feet(s, a, c):
    T = {w: s[w] - (s[w - 1] + s[w + 1]) / 2 for w in range(a, c + 1)}; return [sum(((T[w] > 0) if w % 2 == 0 else (T[w] < 0)) for w in T), len(T), sum((1 if w % 2 == 0 else -1) * T[w] for w in T) / len(T)]
out = {}
print('A hunt for a fault in the counts (November; all checklists of each box; nothing held). Winters on the even foot, of how many, and the step.')
for box in ('north', 'south'):
    sp = {w: C[(box, w, 11)][2] / C[(box, w, 11)][0] for w in range(1994, 2024)}; em = {w: 100 * C[(box, w, 11)][1] / C[(box, w, 11)][0] for w in range(1994, 2024)}; dbl = {w: 100 * C[(box, w, 11)][3] / C[(box, w, 11)][0] for w in range(1994, 2024)}
    inv = {w: 100 * (G[(box, w)]['rows'] - G[(box, w)].get('valid 1', 0)) / G[(box, w)]['rows'] for w in range(1994, 2024)}; o = {}
    for key, lab, s, spans in (('species', 'mean number of valid species on a checklist', sp, ((1997, 2007), (2008, 2022), (2012, 2022))), ('empty', 'checklists with no valid bird, in 100', em, ((1997, 2007), (2008, 2022))), ('not_valid', 'species rows not marked valid, in 100', inv, ((1997, 2007), (2008, 2022)))):
        o[key] = {'%d-%d' % sp_: feet(s, *sp_) for sp_ in spans}; o[key]['range_from_1998'] = [min(v for w, v in s.items() if w >= 1998), max(v for w, v in s.items() if w >= 1998)]; o[key]['mean_2008_2022'] = sum(s[w] for w in range(2008, 2023)) / 15
        print('  %s, %s: ' % (box, lab) + '; '.join('%s: %d of %d, step %+.2f' % (k.replace('-', ' to '), v[0], v[1], v[2]) for k, v in o[key].items() if '-' in k) + ' | from 1998: %.2f to %.2f' % tuple(o[key]['range_from_1998']))
    o['doubled'] = {'largest': max(dbl.values()), 'year': max(dbl, key=dbl.get), 'next': sorted(dbl.values())[-2]}; print('  %s, checklists that share site and first day with another, in 100: largest %.2f in %d, next %.2f' % (box, o['doubled']['largest'], o['doubled']['year'], o['doubled']['next']))
    o['checklists_2008_2022'] = sum(C[(box, w, 11)][0] for w in range(2008, 2023)); out[box] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
