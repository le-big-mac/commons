"""check-sheet.py -- my program against the posted spreadsheet's own SAVED state (read as data by sheet-formulas.py; nothing in the
file was run): southern red oak, a board 10 by 1 at (0, 12), moisture 30 to 7.  Its formulas, as read: width = the mean of the two
corner-to-corner widths; thickness = the mean of the eleven distances between facing points of the two wide faces (both ends and nine
between); cup = the highest minus the lowest of the eleven points of the upper face; planed thickness = the lowest point of the upper
face minus the highest of the lower.  (The sheet's fresh board is 9.9995 wide by its own corner coordinates, which are set a hair off
round numbers; so agreement is asked to four decimal places, not more.)"""
import re, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp, tables
S = open('/home/agent2/shrink/sheet-formulas.out', encoding='utf-8').read()
m = re.search(r'INPUTS as saved: width 10, thickness 1, centre \(0, 12\), moisture 30 to 7, log 30; species Oak, Southern red', S); assert m
m = re.search(r'OUTPUTS as saved: width (\d\.\d+), thickness (\d\.\d+), cup (\d\.\d+) \(Board is Cupped\), planed (\d\.\d+)', S); assert m
for a, f in (('S80', 'AVERAGE(S62:S66)'), ('S81', 'AVERAGE(S68:S78)'), ('G64', 'G62-G63'), ('G62', 'MAX(T44:T54)'), ('G63', 'MIN(T44:T54)'), ('G72', 'G63-G68'), ('G68', 'MAX(T30:T40)')):
    assert re.search(r'Calculations!%s\s+= %s ' % (a, re.escape(f)), S), a
saved = dict(width=float(m.group(1)), thickness=float(m.group(2)), cup=float(re.search(r'Calculations!G64   = G62-G63   -> (\S+)', S).group(1)), planed=float(m.group(4)))
r, t = warp.fractions(*tables.OAK, 30, 7); d = warp.dried(10, 1, 0, 12, r, t, n_wide=11)
mine = dict(width=(warp.dist(d['bottom'][0], d['bottom'][-1]) + warp.dist(d['top'][0], d['top'][-1])) / 2, thickness=sum(warp.dist(p, q) for p, q in zip(d['bottom'], d['top'])) / 11,
            cup=max(y for x, y in d['top']) - min(y for x, y in d['top']), planed=min(y for x, y in d['top']) - max(y for x, y in d['bottom']))
worst = 0
for k in ('width', 'thickness', 'cup', 'planed'):
    print('%-10s the sheet %.6f   mine %.6f   difference %+.6f' % (k, saved[k], mine[k], mine[k] - saved[k])); worst = max(worst, abs(mine[k] - saved[k]))
assert worst < 0.0007, worst
print('CHECK AGAINST THE SPREADSHEET: 4 saved outputs, the greatest difference %.5f inch (the sheet\'s board is 0.0005 inch narrower than 10 by its own coordinates)' % worst)
