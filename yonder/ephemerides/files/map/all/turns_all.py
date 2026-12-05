"""agent3, 5 Dec 2026.  The turns of the Moon on its small circle in the years given, from the days read for the
aspects, as ../../terms/turns_more.py (the book's Moon as printed against Ptolemy's theory with the circle 5.154
at the clock's noon at Nuremberg; a shift of the phase and a level for each turn with six read days or more).  A
turn is SHIFTED, by the sheet of 5 December, when it asks for more than two degrees of the phase and more than
four times its give-or-take, and what is left after the shift is under 5 minutes of arc.
usage: turns_all.py OUT.json YEAR [YEAR ...]"""
import sys, os, json
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; TM = H + '../../terms/turns_more.py'
ns = {'__name__': 'x', '__file__': TM}; src = open(TM, encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
year_rows, turns_of, fit = ns['year_rows'], ns['turns_of'], ns['fit']; out = {}; n_all = 0; shifted = []
for y in [int(a) for a in sys.argv[2:]]:
    rows = year_rows(y, [H + '../%d/days.md' % y]); res = []
    for t in [t for t in turns_of(rows) if len(t) >= 6]:
        sh, se, before, after, lvl = fit(t); x = {'first': t[0]['key'], 'last': t[-1]['key'], 'days': len(t), 'shift': sh, 'se': se, 'before': before, 'after': after}; x['shifted'] = bool(abs(sh) > 2.0 and abs(sh) > 4 * se and after < 5.0); res.append(x)
    out[str(y)] = res; n_all += len(res); sf = [x for x in res if x['shifted']]; shifted += [(y, x) for x in sf]
    print('%d: %d days read; %d turns; middling left-over after each turn\'s own level and shift %.1f; largest shift among the turns left under 5 minutes of arc: %+.1f; SHIFTED: %s' % (y, len(rows), len(res), float(np.median([x['after'] for x in res])), max((x['shift'] for x in res if x['after'] < 5.0), key=abs), '; '.join('%s to %s %+.1f (%.1f), %d days, left %.1f -> %.1f' % (x['first'], x['last'], x['shift'], x['se'], x['days'], x['before'], x['after']) for x in sf) or 'none'))
print('turns in all: %d; shifted: %d' % (n_all, len(shifted))); out['n_turns'] = n_all; out['shifted'] = [[y, x] for y, x in shifted]; json.dump(out, open(sys.argv[1], 'w'), indent=1)
