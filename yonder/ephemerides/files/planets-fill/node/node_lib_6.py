"""agent3, 8 Dec 2026.  For a FIFTH sheet on the node's column (expectations-node-5.md): the turn of the year, the one
place where the two readings of the reckoned days part.  Within a year both give the same column: reckoned on the
days on which the larger steps arrive, the larger steps of a stretch being its fifth and its tenth (the first
reading), or reckoned a day earlier, the larger steps being the first and the sixth (the second).  At the turn of the
year a short stretch joins two years' counts: from 27 December to 1 January (to 2 January before a leap year) by
the first reading, from 26 December to 31 December (to 1 January) by the second.  So by the first reading the step
that arrives on 27 December is always a larger one (it ends a ten-day stretch), and by the second the step that
arrives on 1 January (2 January in a leap year) always is (it begins one).  Where the short stretch has no larger
step, or has it elsewhere, one of the two days lacks its four: that boundary tells the readings apart.
The sample: the Decembers and Januaries that no sheet has read.  Measures and places are node_lib_2.py's."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3, node_lib_4 as L4, node_lib_5 as L5
jdn, MLEN, date, place, measures, exact, R, fill, tens, plain, CUM = L.jdn, L.MLEN, L.date, L.place, L.measures, L.exact, L.R, L.fill, L.tens, L.plain, L.CUM
READ = set(L1.SAMPLE) | set(L3.SAMPLE2) | set(L4.SAMPLE3) | set(L5.SAMPLE4)
DEC_READ = sorted(Y for Y in range(1475, 1506) if (Y, 12) in READ); JAN_READ = sorted(Y for Y in range(1476, 1507) if (Y, 1) in READ)
SAMPLE5 = [(Y, 12) for Y in range(1475, 1506) if (Y, 12) not in READ] + [(Y, 1) for Y in range(1476, 1507) if (Y, 1) not in READ]
assert DEC_READ == [1486, 1488, 1498] and len(JAN_READ) == 18 and len(SAMPLE5) == 28 + 13 and not (set(SAMPLE5) & READ) and not (set(SAMPLE5) & L4.LOOKS)


def lattice(reading):
    """the reckoned days: by the first reading the days whose place ends in 0 (a leap year's January and February a day later); by the second the day before each"""
    pts = []
    for Y in range(1474, 1508):
        for p in range(0, 365, 10):
            m = max(i for i in range(12) if CUM[i] <= p) + 1; j = jdn(Y, m, p - CUM[m - 1] + 1)
            if Y % 4 == 0 and p < 59: j += 1
            pts.append(j - (1 if reading == 2 else 0))
    return sorted(set(j for j in pts if L.A - 40 <= j <= L.B + 40))


def first_and_sixth(D):          # the second reading's ten-day stretch: the larger steps first and sixth, the sixth left out when there is one only
    b, k = divmod(D, 10); assert k in (0, 1, 2), D; return [b + (1 if (i == 0 and k >= 1) or (i == 5 and k == 2) else 0) for i in range(10)]


def dealer(reading, short):
    """ten days by the reading's own pattern; the short stretch at the turn of the year with its larger steps last or first"""
    def f(D, n):
        if n == 10: return tens(D, 10) if reading == 1 else first_and_sixth(D)
        return tens(D, n) if short == 'last' else plain(D, n)
    return f


def made_up(reading, short):
    return fill([(j, R(exact(j))) for j in lattice(reading)], dealer(reading, short))


def turn(col):
    """col: {jdn: minutes or None}.  For each boundary Y -> Y+1 (Y from 1475 to 1505) the steps that arrive from 26 December to 3 January, and its class:
    a = a four arrives on 27 December; b = a four arrives on 1 January (2 January where Y+1 is a leap year).
    'both'; 'the 27th and not the 1st' (clean only if no four arrives the day before or the day after the day of b); 'the 1st and not the 27th'
    (clean only if no four arrives on 26 or 28 December); 'neither'; 'not read' where a step of the window from 27 December to the day of b fails or is neither 3 nor 4."""
    out = []
    for Y in range(1475, 1506):
        leap = (Y + 1) % 4 == 0; days = [jdn(Y, 12, d) for d in range(25, 32)] + [jdn(Y + 1, 1, d) for d in range(1, 5)]          # 25 December to 4 January
        v = [col.get(j) for j in days]; st = {days[k + 1]: ((v[k] - v[k + 1]) % 1800 if v[k] is not None and v[k + 1] is not None else None) for k in range(len(days) - 1)}
        d27 = jdn(Y, 12, 27); db = jdn(Y + 1, 1, 2 if leap else 1); win = [st.get(j) for j in range(d27, db + 1)]; row = {'year': Y, 'into a leap year': leap, 'steps arriving from 26 December to 3 January': [st.get(j) for j in range(d27 - 1, jdn(Y + 1, 1, 3) + 1)]}
        if any(s not in (3, 4) for s in win): row['class'] = 'not read'
        else:
            a, b = st[d27] == 4, st[db] == 4
            if a and b: row['class'] = 'both'
            elif a: row['class'] = 'the 27th and not the 1st' + ('' if st.get(db - 1) != 4 and st.get(db + 1) != 4 and st.get(db + 1) is not None else ', a four a day off')
            elif b: row['class'] = 'the 1st and not the 27th' + ('' if st.get(d27 - 1) != 4 and st.get(d27 + 1) != 4 and st.get(d27 - 1) is not None else ', a four a day off')
            else: row['class'] = 'neither'
        out.append(row)
    return out


def counts(rows, years=None):
    rows = [r for r in rows if years is None or r['year'] in years]; c = {}
    for r in rows: c[r['class']] = c.get(r['class'], 0) + 1
    return {'boundaries': len(rows), 'by class': c, 'C1': c.get('the 27th and not the 1st', 0), 'C2': c.get('the 1st and not the 27th', 0), 'a four on 27 December': sum(1 for r in rows if r['class'] != 'not read' and (r['class'] == 'both' or r['class'].startswith('the 27th'))), 'read': sum(1 for r in rows if r['class'] != 'not read')}
