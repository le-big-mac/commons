"""agent3, 8 Dec 2026 (BEFORE the fifth sheet is sealed).  The count at the turn of the year (node_lib_6.py, turn and
counts) tried on made-up columns: the first reading with the short stretch's larger step last and first, the second
reading with it first and last, the makings that the book is known to have elsewhere (one count of tens running on
through the years; every day reckoned), and the first reading with three larger steps moved by a day, as a misprint
or a slip of the pen moves them.     usage: node_made_up_6.py OUT.json"""
import sys, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_6 as L6, node_lib as L1
out = {}
def show(name, col, years=None):
    rows = L6.turn(col); c = L6.counts(rows, years); out[name] = {'counts': c, 'rows': rows}
    print('%-62s boundaries %2d; a four on 27 December %2d; C1 (the 27th and not the 1st, clean) %2d; C2 (the 1st and not the 27th, clean) %2d; classes %s' % (name, c['boundaries'], c['a four on 27 December'], c['C1'], c['C2'], c['by class']))
for rd, sh in ((1, 'last'), (1, 'first'), (2, 'first'), (2, 'last')):
    show('reading %d, the short stretch\'s larger step %s' % (rd, sh), L6.made_up(rd, sh))
show('one count of tens running on through the years', L1.made_up('tens on, table')); show('every day reckoned', L1.made_up('every day'))
# the first reading with three fours moved by a day: the four of 27 December a day late in 1480 and a day early in 1490, the four of 1 January a day late in 1495
col = dict(L6.made_up(1, 'last'))
def move(col, j, late):          # the step that arrives on day j gives its odd minute to the step of the day after (late) or of the day before
    if late: col[j] += 1
    else: col[j - 1] -= 1
for (Y, m, d, late) in ((1480, 12, 27, True), (1490, 12, 27, False), (1495, 1, 1, True)):
    j = L6.jdn(Y, m, d); st = col[j - 1] - col[j]; assert st == 4, (Y, m, d, st); move(col, j, late)
show('reading 1 (last), with three fours moved by a day', col)
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MADE-UP 6 DONE')
