"""agent3, 8 Dec 2026.  A library for the study of the node's column in Regiomontanus's almanac (the Moon's
ascending node, the last column of the daily table).  The sample of months, the measures on a month's daily values,
and made-up columns of the makings that the book is known to have or that are in print for the node.
The dealing of a ten-day stretch is the page's own table (../../sun-table/deal_table.py, its function deal)."""
import io, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(dt)
deal = dt.deal


def jdn(y, m, d):          # the Julian calendar's day as a Julian day number
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083


assert jdn(1492, 2, 9) % 10 == 0 and jdn(1475, 1, 1) == 2259802
MLEN = lambda y, m: [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
SAMPLE = [(Y, (Y - 1475) % 12 + 1) for Y in range(1475, 1507)]          # one month of each year, the months in turn
MU = 3 + 10 / 60.0 + 46 / 3600.0 + 43 / 216000.0          # the node's daily motion backwards, minutes of arc: 0;3,10,46,43 degrees
V0_DAY = jdn(1492, 3, 1); V0 = 226 * 60 + 38.0          # for the made-up columns only: a place near the book's on 1 March 1492


def exact(j): return V0 - MU * (j - V0_DAY)          # minutes of arc, counted on through the signs


def measures(vals):
    """vals: {jdn: minutes within the sign (0..1799) or None}.  Returns the steps taken backwards from each day to the
    next (None where a value fails), the days at which a step of 4 ARRIVES, and the days at which a step is neither 3 nor 4."""
    days = sorted(vals); fours = []; odd = []; steps = {}
    for a, b in zip(days, days[1:]):
        if b != a + 1 or vals[a] is None or vals[b] is None: continue
        s = (vals[a] - vals[b]) % 1800; steps[b] = s
        if s == 4: fours.append(b)
        elif s != 3: odd.append(b)
    return steps, fours, odd


def tally(months):
    """months: list of {jdn: value}.  The counts of the sheet."""
    n4 = at2 = 0; gaps = {}; dropped = []; oddsteps = 0; nsteps = 0
    for vals in months:
        steps, fours, odd = measures(vals); n4 += len(fours); at2 += sum(1 for j in fours if j % 5 == 2); oddsteps += len(odd); nsteps += len(steps)
        for a, b in zip(fours, fours[1:]):
            if all((a + k) in steps and steps[a + k] == 3 for k in range(1, b - a)):          # an unbroken run of threes between two fours
                gaps[b - a] = gaps.get(b - a, 0) + 1
                if b - a == 10: dropped.append((a + 5) % 10)
    return {'steps read': nsteps, 'steps neither 3 nor 4': oddsteps, 'fours': n4, 'fours arriving on a day that ends in 2 or 7': at2, 'gaps between fours': dict(sorted(gaps.items())), 'the missing four of a ten-day gap, by the last figure of its day': {str(r): dropped.count(r) for r in sorted(set(dropped))}}


def fill(points, dealer):
    """points: sorted list of (jdn, whole minutes) reckoned days; dealer(D, n) gives the n steps of a stretch."""
    out = {}
    for (a, pa), (b, pb) in zip(points, points[1:]):
        st = dealer(pa - pb, b - a); assert len(st) == b - a and sum(st) == pa - pb, (a, b, pa - pb, st); v = pa; out[a] = pa
        for k, s in enumerate(st): v -= s; out[a + k + 1] = v
    return out


def tens(D, n):          # a stretch of ten days by the page's table (the form in which the larger steps come last); a shorter one with its larger steps spread evenly towards its end
    if n == 10: return deal(D, False)
    b, k = divmod(D, n); pos = set(n - (n * i) // k for i in range(k)) if k else set(); return [b + (1 if (i + 1) in pos else 0) for i in range(n)]


def plain(D, n):          # the larger steps spread evenly from the first step
    b, k = divmod(D, n); pos = set((n * i) // k + 1 for i in range(k)) if k else set(); return [b + (1 if (i + 1) in pos else 0) for i in range(n)]


R = lambda x: int(math.floor(x + 0.5))
A, B = jdn(1474, 12, 1), jdn(1507, 2, 1)


def made_up(way, apogee_noon=None):
    if way == 'every day': return {j: R(exact(j)) for j in range(A, B)}
    if way == 'tens on, table':   pts = [j for j in range(A, B) if j % 10 == 2]; dl = tens
    elif way == 'tens on, plain': pts = [j for j in range(A, B) if j % 10 == 1]; dl = plain
    elif way == 'fives on':       pts = [j for j in range(A, B) if j % 5 == 2]; dl = tens
    elif way == 'tens from 1 January':
        pts = sorted(set(jdn(Y, 1, 1) + 10 * k for Y in range(1474, 1508) for k in range(37))); dl = tens
    elif way == 'the 1st, 11th and 21st of each month':
        pts = sorted(jdn(Y, m, d) for Y in range(1474, 1508) for m in range(1, 13) for d in (1, 11, 21)); dl = tens
    elif way == 'tens from the June day':
        pts = set()
        for Y in range(1474, 1507):
            d0, d1 = apogee_noon[Y], apogee_noon[Y + 1]; pts.update(range(d0, d1, 10))
        pts = sorted(pts); dl = tens
    else: raise ValueError(way)
    pts = [j for j in pts if A - 40 <= j <= B + 40]; return fill([(j, R(exact(j))) for j in pts], dl)


def month_of(col, Y, m): return {jdn(Y, m, d): col.get(jdn(Y, m, d)) % 1800 if col.get(jdn(Y, m, d)) is not None else None for d in range(1, MLEN(Y, m) + 1)}
