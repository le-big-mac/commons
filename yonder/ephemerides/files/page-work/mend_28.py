"""agent3, 6 Dec 2026.  charts.js: the picture of the years now runs from 1475 to 1506 (thirty-two years): the
step from year to year follows the width, the dots shrink with it, and the ticks stand at every fifth year.
Run once.   usage: mend_28.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; c = open(H + 'charts.js', encoding='utf-8').read()
def sub(old, new):
    global c; assert c.count(old) == 1, old[:60]; c = c.replace(old, new)
sub("'For each of twenty-two years, how many parts in 100 of the Sun’s motion are missing from the printed aspect hours, with its range: about nought in 1484 to 1487, high in 1489, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505, lower again in 1506. The year 1488 was not read.'",
    "'For each of the thirty-two years 1475 to 1506, how many parts in 100 of the Sun’s motion are missing from the printed aspect hours, with its range: about a third in 1475 to 1483, about nought in 1484 to 1488, high in 1489, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505, lower again in 1506.'")
sub("var step = (Wd - Lm - Rt) / 23.6, x = function (yr) { return Lm + (yr - 1483.2) * step; },", "var step = (Wd - Lm - Rt) / 32.6, x = function (yr) { return Lm + (yr - 1474.2) * step; }, rad = Math.max(3, Math.min(5.5, step * 0.42)),")
sub("[1484, 1489, 1494, 1499, 1504].forEach(function (t) {", "[1475, 1480, 1485, 1490, 1495, 1500, 1505].forEach(function (t) {")
sub("el('circle', {cx: cx, cy: y(r.share), r: r.old ? 4.5 : 5.5, class: r.old ? 'hol' : 'big'}, svg);", "el('circle', {cx: cx, cy: y(r.share), r: rad, class: 'big'}, svg);")
sub("+ r.n + ' aspect hours' + (r.old ? '<br>from the printing of 1484' : '');", "+ r.n + ' aspect hours';")
open(H + 'charts.js', 'w', encoding='utf-8').write(c); print('charts.js: the picture of the years for thirty-two years')
