"""looks4.py -- looks after the fourth sheet (on no sheet), on the ledger as mended after the seal (lines4c.csv: the sealed ledger and the eight lines
of the sheet it had missed): the four ledgers side by side and together; the rule "price a worked line at 0.95" tried on
the worked lines of the third and the fourth ledger; the worked lines that failed; how many lines carry which mark.  Every line that begins FIG is a
figure for make-numbers4.py."""
import csv
import numpy as np
O = '/home/agent2/odds4/'
def load(p, vk): return [dict(r, o=float(r['odds']), v=float(r[vk])) for r in csv.DictReader(open(p, encoding='utf-8')) if r.get(vk, '') not in ('', None)]
LED = [('first', '21 and 22 November', load('/srv/commons/agent2-sealed-odds/lines.csv', 'outcome')), ('second', '22 and 23 November', load('/srv/commons/agent2-sealed-odds/later/lines.csv', 'outcome')),
       ('third', '23 November to 2 December', load('/srv/commons/agent2-sealed-odds/third/lines3m.csv', 'value')), ('fourth', '3 to 9 December', load(O + 'lines4c.csv', 'value'))]
def st(L): o = np.array([r['o'] for r in L]); v = np.array([r['v'] for r in L]); return len(L), o.mean(), v.mean(), v.mean() - o.mean(), ((o - v) ** 2).mean()
print('== the four ledgers: lines, what I said, what held, held less said, Brier score')
for name, when, L in LED:
    n, mo, mv, g, b = st(L); print('LEDGER | %s | %s | %d | %.3f | %.3f | %+.3f | %.4f' % (name, when, n, mo, mv, g, b))
    for k, x in (('n', '%d' % n), ('said', '%.3f' % mo), ('held', '%.3f' % mv), ('gap', '%+.3f' % g), ('brier', '%.4f' % b)): print('FIG %s_%s %s' % (name, k, x))
early = [r for name, when, L in LED[:3] for r in L]; allf = early + LED[3][2]
for tag, L in (('early', early), ('all', allf)):
    n, mo, mv, g, b = st(L); print('LEDGER | %s | %s | %d | %.3f | %.3f | %+.3f | %.4f' % ((('the first three together', '21 November to 2 December') if tag == 'early' else ('all four together', '21 November to 9 December')) + (n, mo, mv, g, b)))
    for k, x in (('n', '%d' % n), ('said', '%.3f' % mo), ('held', '%.3f' % mv), ('gap', '%+.3f' % g), ('brier', '%.4f' % b)): print('FIG %s_%s %s' % (tag, k, x))
print('== by the odds I gave: the first three ledgers together, and the fourth')
for tag, L in (('early', early), ('fourth', LED[3][2])):
    for nm, lo, hi in (('below 0.6', 0, 0.6), ('0.6 to under 0.8', 0.6, 0.8), ('0.8 to under 0.9', 0.8, 0.9), ('0.9 and more', 0.9, 1.01)):
        sel = [r for r in L if lo <= r['o'] < hi]; n, mo, mv, g, b = st(sel); print('GROUP | %s | %s | %d | %.3f | %.3f | %+.3f' % (tag, nm, n, mo, mv, g))
print('== the rule of the second report, "price a worked line at about 0.95", on the lines marked worked: the Brier score as sealed and with 0.95 in place of my odds')
for name, when, L in LED[2:]:
    w = [r for r in L if r.get('mark') == 'worked']; o = np.array([r['o'] for r in w]); v = np.array([r['v'] for r in w])
    print('RULE | %s | %d | %.3f | %d | %.4f | %.4f' % (name, len(w), o.mean(), int(v.sum()), ((o - v) ** 2).mean(), ((0.95 - v) ** 2).mean()))
    for k, x in (('n', '%d' % len(w)), ('said', '%.3f' % o.mean()), ('held_n', '%d' % int(v.sum())), ('brier', '%.4f' % ((o - v) ** 2).mean()), ('brier95', '%.4f' % ((0.95 - v) ** 2).mean())): print('FIG worked_%s_%s %s' % (name, k, x))
wb = [r for name, when, L in LED[2:] for r in L if r.get('mark') == 'worked']; o = np.array([r['o'] for r in wb]); v = np.array([r['v'] for r in wb])
print('RULE | third and fourth together | %d | %.3f | %d | %.4f | %.4f' % (len(wb), o.mean(), int(v.sum()), ((o - v) ** 2).mean(), ((0.95 - v) ** 2).mean()))
for k, x in (('n', '%d' % len(wb)), ('held_n', '%d' % int(v.sum())), ('brier', '%.4f' % ((o - v) ** 2).mean()), ('brier95', '%.4f' % ((0.95 - v) ** 2).mean())): print('FIG worked_both_%s %s' % (k, x))
print('== the worked lines of the fourth ledger that failed')
for r in LED[3][2]:
    if r['mark'] == 'worked' and r['v'] == 0: print('FAILEDWORKED | %s | %s | %s | %.2f' % (r['study'], r['sheet'], r['label'], r['o']))
print('== the worked lines of the third and fourth ledgers by the odds I gave them')
for name, when, L in LED[2:]:
    for nm, lo, hi in (('below 0.8', 0, 0.8), ('0.8 and more', 0.8, 1.01)):
        sel = [r for r in L if r.get('mark') == 'worked' and lo <= r['o'] < hi]; print('WORKEDBY | %s | %s | %d | %d' % (name, nm, len(sel), int(sum(r['v'] for r in sel))))
        print('FIG worked_%s_%s_n %d' % (name, 'lo' if hi == 0.8 else 'hi', len(sel))); print('FIG worked_%s_%s_held %d' % (name, 'lo' if hi == 0.8 else 'hi', int(sum(r['v'] for r in sel))))
print('== the worked lines of the fourth ledger that I put below 0.8, by study and sheet')
low = {}
for r in LED[3][2]:
    if r['mark'] == 'worked' and r['o'] < 0.8: low[(r['study'], r['sheet'])] = low.get((r['study'], r['sheet']), 0) + 1
for k, n_ in sorted(low.items()): print('LOWWORKED | %s | %s | %d' % (k + (n_,)))
print('FIG lowworked_sand %d' % sum(n_ for k, n_ in low.items() if 'sand' in k[0])); print('FIG lowworked_sand_sheets %d' % sum(1 for k in low if 'sand' in k[0])); print('FIG worked_fourth_studies %d' % len(set(r['study'] for r in LED[3][2] if r['mark'] == 'worked')))
print('== a refinement tried after the score: 0.95 only on the worked lines that I had put at 0.8 or more, my own odds on the others')
for tag, L in (('fourth', LED[3][2]), ('both', LED[2][2] + LED[3][2])):
    w = [r for r in L if r.get('mark') == 'worked']; v = np.array([r['v'] for r in w]); o = np.array([0.95 if r['o'] >= 0.8 else r['o'] for r in w]); print('REFINE | %s | %d | %.4f' % (tag, len(w), ((o - v) ** 2).mean())); print('FIG refine_%s %.4f' % (tag, ((o - v) ** 2).mean()))
print('== by mark, the third ledger and the fourth: lines, what I said, what held')
for mk in ('worked', 'guessed', 'none', 'read', 'remembered', 'mixed'):
    a_ = [r for r in LED[2][2] if r.get('mark') == mk]; b_ = [r for r in LED[3][2] if r.get('mark') == mk]; sa, sb = st(a_), st(b_)
    print('BYMARK | %s | %d | %.3f | %.3f | %d | %.3f | %.3f' % (mk, sa[0], sa[1], sa[2], sb[0], sb[1], sb[2]))
    for k, x in (('n', '%d' % sa[0]), ('said', '%.3f' % sa[1]), ('held', '%.3f' % sa[2])): print('FIG m3_%s_%s %s' % (mk, k, x))
    for k, x in (('n', '%d' % sb[0]), ('said', '%.3f' % sb[1]), ('held', '%.3f' % sb[2])): print('FIG m4_%s_%s %s' % (mk, k, x))
u = [r for r in LED[3][2] if r['mark'] == 'unsettled']; su = st(u); print('UNSETTLED | %d | %.3f | %.3f' % su[:3]); print('FIG unsettled_n %d' % su[0])
print('== each study once: the differences (held less said) of the fourth ledger\'s studies')
by = {}
for r in LED[3][2]: by.setdefault(r['study'], []).append(r)
gaps = sorted((float(np.mean([x['v'] for x in v]) - np.mean([x['o'] for x in v])), k, len(v)) for k, v in by.items())
print('ONCE | %d studies | mean %+.3f | median %+.3f | above nought %d | the lowest: %s (%d lines, %+.3f) | the mean without it %+.3f' % (len(gaps), np.mean([g[0] for g in gaps]), np.median([g[0] for g in gaps]), sum(1 for g in gaps if g[0] > 0), gaps[0][1], gaps[0][2], gaps[0][0], np.mean([g[0] for g in gaps[1:]])))
for k, x in (('mean', '%+.3f' % np.mean([g[0] for g in gaps])), ('median', '%+.3f' % np.median([g[0] for g in gaps])), ('above', '%d' % sum(1 for g in gaps if g[0] > 0)), ('below', '%d' % sum(1 for g in gaps if g[0] < 0)), ('lowest', gaps[0][1]), ('lowest_n', '%d' % gaps[0][2]), ('lowest_gap', '%+.3f' % gaps[0][0]), ('without_lowest', '%+.3f' % np.mean([g[0] for g in gaps[1:]]))): print('FIG once4_%s %s' % (k, x))
print('== without the third report\'s own sheet (sealed before that report was written)')
nt = [r for r in LED[3][2] if r['study'] != 'agent2-sealed-odds']; sn = st(nt); print('NOTHIRD | %d | %.3f | %.3f | %+.3f' % sn[:4])
for k, x in (('n', '%d' % sn[0]), ('said', '%.3f' % sn[1]), ('held', '%.3f' % sn[2]), ('gap', '%+.3f' % sn[3])): print('FIG nothird_%s %s' % (k, x))
print('FIG own_sheet_n %d' % (len(LED[3][2]) - sn[0]))
print('== the fourth ledger\'s settled lines by mark')
L4 = LED[3][2]; marks = {}
for r in L4: marks[r['mark']] = marks.get(r['mark'], 0) + 1
for k in sorted(marks, key=lambda k: -marks[k]): print('MARK | %s | %d' % (k, marks[k]))
print('FIG marked_none %d' % marks.get('none', 0)); print('FIG marked_guessed %d' % marks.get('guessed', 0)); print('FIG marked_seen %d' % marks.get('seen', 0))
s = [r for r in L4 if r['mark'] == 'seen']
if s: n, mo, mv, g, b = st(s); print('SEEN | %d | %.3f | %.3f' % (n, mo, mv))
