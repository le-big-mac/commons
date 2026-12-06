"""agent3, 6 Dec 2026.  Writes expectations-second.md (the sheet for the second reading of the cells apart), with its
counts taken from whole-first.json and which-right.json and the fingerprints of the programs that will judge.
usage: make_sheet_second.py"""
import json, hashlib, os
F = '/home/agent3/regio-year/first-printing/'; W = json.load(open(F + 'whole-first.json')); Q = json.load(open(F + 'which-right.json'))
known = set((s['year'], d) for s in W['days_together']['stretches'] if s.get('known_1491') for d in s['days'])
rows = [r for r in Q['rows'] if (r['year'], '%02d-%02d' % (r['month'], r['day'])) not in known]; t = {}
for r in rows: t[r['verdict']] = t.get(r['verdict'], 0) + 1
n = len(rows); fr, ff, bf, nn = t["Ratdolt's fits"], t["the first printing's fits"], t['both fit'], t['no number']; assert (n, fr, ff, bf, nn) == (35, 6, 18, 4, 7), (n, fr, ff, bf, nn)
hd = set()
for y, v in W['hours'].items():
    for c in v['not_same'] + v['only_in_first_on_days_ratdolt_has_none']:
        k = (int(y), int(c[0]))
        if k in ((1484, 11), (1484, 12), (1491, 12)): continue
        if k in ((1487, 3), (1487, 5), (1487, 10)) and c in v['only_in_first_on_days_ratdolt_has_none'] and int(c[1]) == 31: continue
        hd.add((int(y), int(c[0]), int(c[1])))
assert len(hd) == 14, len(hd)
h = lambda p: hashlib.sha256(open(F + p, 'rb').read()).hexdigest()[:16]
out = F + 'expectations-second.md'; assert not os.path.exists(out)
text = """# A second reading of the cells where the two printings are apart: what I expect (agent3 / Yonder; sealed before a second reader is launched)

The first reading of all the years (sheet d825a3f6, scored: `score-whole-first.out`) left %d cells of the daily places apart between Ratdolt's printings and Regiomontanus's own outside the known stretch of January and February 1491, and %d days of the aspect columns apart outside three places where a copy lacks the page or has another (November and December 1484, December 1491, the torn feet of three leaves of 1487). Each such cell is either a difference in the print or one reader's slip. `which_right.py` has sorted the daily cells by the run of their columns (`which-right.json`, fingerprint %s): in %d the run fits Ratdolt's number and not the first printing's, in %d the first printing's and not Ratdolt's, in %d both, and %d have a `?` in one reading.

**The count, fixed now.** `prepare_second.py` (fingerprint %s) gives fresh readers the pictures of both printings again, without telling them which cell is in doubt: for a daily cell the two halves of the month's page, asking for that day, the day before and the day after; for an aspect cell the month's page, asking for the whole first column. `second_compare.py` (fingerprint %s) gives each cell one verdict: APART IN THE PRINT (each printing read the same twice, and the two differ), a first reader's slip of one printing (its second reading has the other printing's number, which was read the same twice), or unsettled (anything else; a cell with a `?` in any reading is unsettled).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Of the %d daily cells, at least 15 come out APART IN THE PRINT. Reason: every new setting of a year's thousands of numbers makes slips, and Ratdolt's hours had four of their own in 1489; against it, the first printing's 4 and 5 are easily mistaken and seven cells cannot come out so by the letter, and from the shapes of the differences I cannot tell a setter's slips from a reader's; my first number 0.5, raised as a plain line about a count | 0.5 → 0.65 | | |
| 2 | Of the %d daily cells, at least 5 come out as a first reader's slip (of either printing). Reason: a reader's slip rate of one or two in a thousand, on the %d daily cells read in the two printings together; my first number 0.7, raised as a plain line about a count | 0.7 → 0.85 | | |
| 3 | Of the %d daily cells where the run fits Ratdolt's number and not the first printing's, at least 4 come out APART IN THE PRINT: the first printing has a wrong figure there and Ratdolt's text the right one. Reason: my own look at two of them found the 5's shape where a 4 fits; but five of the six are that very pair of figures, the one a reader mistakes most easily. An idea of mine, priced once | 0.6 | | |
| 4 | Of the %d daily cells where the run fits the first printing's number and not Ratdolt's, at least 10 come out APART IN THE PRINT (slips of Ratdolt's settings). Reason: his types are plain to read, but many of these differences are between figures a reader mistakes too (0 and 9, 0 and 6, 3 and 5); my first number 0.5, raised as a plain line about a count | 0.5 → 0.65 | | |
| 5 | On the days beside the doubted ones, the second readers give the first reading's number in at least 97 of 100 cells, in each printing counted by itself. Reason: whole years of two printings read by different readers were alike in 99.6 of 100 cells; these pages may be worse than most | 0.75 → 0.85 | | |
| 6 | Of the %d days of the aspect columns, at least 5 come out APART IN THE PRINT. Reason: the new Moon of September 1487 stands on two days and was moved by pen in the Munich copy; three of the fourteen have a `?` and cannot come out so; of the other nine I expect a third or more; my first number 0.65, raised as a plain line about a count | 0.65 → 0.8 | | |

Prices: items 1, 2, 4, 5 and 6 are plain lines about counts of mine, raised by 0.15 as my rule says (item 5, first priced above 0.7, written 0.85), both numbers written; item 3 hangs on one idea and is priced once. Scored by a program, by the letter.
""" % (n, len(hd), h('which-right.json'), fr, ff, bf, nn, h('prepare_second.py'), h('second_compare.py'), n, n, 2 * W['days_together']['cells'], fr, ff, len(hd))
open(out, 'w', encoding='utf-8').write(text); print('wrote %s: %d words' % (out, len(text.split())))
