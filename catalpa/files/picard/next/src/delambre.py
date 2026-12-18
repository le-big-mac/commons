#!/usr/bin/env python3
"""Delambre's Tables IV and V (Base du systeme metrique, vol. 3, 1810, pp. 248-252 and 266), from the two typings.
usage: delambre.py check     the typed tables held to themselves and to each other (no figure of Picard's)
       delambre.py real      Picard's lines beside Delambre's (refuses until the seal stands)
TABLE V: for each station its distance to the meridian of Dunkirk (toises; + is WEST by his own words: "si ces
distances ont le signe +, c'est-a-dire si elles sont ouest") and to the perpendicular of Dunkirk (toises, southward),
its longitude and latitude. TABLE IV: at each station ("horizon") the azimuth of each neighbour, counted from the
SOUTH through the WEST (0 to 360).
A cell with a question mark in one typing is taken from the other; if both have one, the cell is unread."""
import os, re, sys, math
H = os.path.expanduser('~/picard/next/'); P0 = os.path.expanduser('~/picard/')
R_TOISES = 6375000.0 / 1.949036      # a round radius, only for the convergence of meridians and the small spherical terms


def cells(f):
    return [[c.strip() for c in l.rstrip('\n').split('|')] for l in open(f, encoding='utf-8') if l.startswith('ROW')]


def merge(a, b):
    out = []
    assert len(a) == len(b), (len(a), len(b))
    for ra, rb in zip(a, b):
        row = []
        for ca, cb in zip(ra, rb):
            row.append(ca if '?' not in ca else (cb if '?' not in cb else ca))
        out.append(row)
    return out


def num(s):
    s = s.replace(',', '.').replace('t', '.').strip()
    return None if '?' in s else float(s)


def dms(s):
    if '?' in s: return None
    neg = s.strip().startswith('-'); p = s.replace('+', '').replace('-', '').replace(',', '.').split()
    v = float(p[0]) + float(p[1]) / 60 + (float(p[2]) / 3600 if len(p) > 2 else 0)
    return -v if neg else v


def norm_name(n):
    n = n.lower().replace('é', 'e').replace('è', 'e').replace('ê', 'e').replace('.', '').replace(',', ' ').strip()
    n = re.sub(r'\s+', ' ', n)
    M = {'villersbretonn': 'villersbretonneux', 'st-christophe': 'saint-christophe', 'st-martin': 'saint-martin', 'montlheri signal': 'montlheri', 'bellassise': 'belleassise',
         'ob rue paradis': 'obs rue de paradis', 'rue de paradis': 'obs rue de paradis', 'la chapelle': 'chapelle', 'jonquieres': 'jonquieres'}
    return M.get(n, n)


def table5():
    T = merge(cells(H + 'type/typed/t358a.txt'), cells(H + 'type/typed/t358b.txt')); S = {}
    for r in T:
        # ROW | no | name | to the meridian | to the perpendicular | diff of parallels | longitude (min sec) | time | latitude (d m s)
        lo = r[6].replace('+', '').replace('-', '').replace(',', '.').split(); lon = None if '?' in r[6] else (float(lo[0]) + float(lo[1]) / 60) / 60 * (-1 if r[6].strip().startswith('-') else 1) if len(lo) == 2 else None
        S[norm_name(r[2])] = dict(no=int(r[1]), name=r[2], w=num(r[3]), s=num(r[4]), dpar=num(r[5]), lon_w=lon, lat=dms(r[8].replace('9 2', '9.2') if r[1] == '1' else r[8]))
    return S


def table4():
    A = {}
    for pg in ('340', '341', '342', '343', '344'):
        for r in merge(cells(H + 'type/typed/t%sa.txt' % pg), cells(H + 'type/typed/t%sb.txt' % pg)):
            # ROW | no | station | a small figure | neighbour | azimuth d m s
            A[(norm_name(r[2]), norm_name(r[4]))] = dms(r[5])
    return A


def plane_dist(S, a, b): return math.hypot(S[a]['w'] - S[b]['w'], S[a]['s'] - S[b]['s'])


def azimuth(S, a, b):
    """azimuth of b seen from a, from the south through the west: the plane's bearing, and the convergence of the
    meridian of a on the meridian of Dunkirk (its size; the sign is found from the tables themselves in check())"""
    grid = math.degrees(math.atan2(S[b]['w'] - S[a]['w'], S[b]['s'] - S[a]['s'])) % 360
    conv = math.degrees(S[a]['w'] / R_TOISES * math.tan(math.radians(S[a]['lat'])))
    return grid, conv


def az_misfits(S, A, k, flip=()):
    S2 = {n: dict(v) for n, v in S.items()}
    for n in flip: S2[n]['w'] = -S2[n]['w']
    rows = []
    for (a, b), az in sorted(A.items()):
        if a in S2 and b in S2 and az is not None:
            g, c = azimuth(S2, a, b); d = ((az - (g + k * c) + 180) % 360 - 180) * 3600; rows.append((abs(d), d, a, b, az, plane_dist(S2, a, b)))
    return rows


def check():
    S = table5(); A = table4()
    print('TABLE V: %d stations; TABLE IV: %d azimuths' % (len(S), len(A)))
    print('\n1. Table V held to itself: the time is the longitude over 15; the difference of parallels is never less than the distance to the perpendicular')
    bad = 0
    for l in open(H + 'type/typed/t358a.txt', encoding='utf-8'):
        if not l.startswith('ROW'): continue
        r = [c.strip() for c in l.split('|')]
        if r[1] == '1' or '?' in r[6] + r[7]: continue
        lo = r[6].replace('+', '').replace('-', '').split(); ti = r[7].replace('+', '').replace('-', '').split()
        if len(lo) != 2 or len(ti) != 2: print('   odd cells in row', r[1], r[2], r[6], r[7]); bad += 1; continue
        ls = float(lo[0]) * 60 + float(lo[1]); ts = float(ti[0]) * 60 + float(ti[1])
        if abs(ls / 15 - ts) > 0.15: print('   row %s %s: longitude %s gives %.2f s of time, printed %s' % (r[1], r[2], r[6], ls / 15, r[7])); bad += 1
        if num(r[5]) < num(r[4]) - 0.05: print('   row %s %s: difference of parallels below the distance' % (r[1], r[2])); bad += 1
    print('   rows that do not agree with themselves: %d' % bad)
    print('\n2. Table V held to its own latitudes and longitudes: each station\'s distance to the meridian and to the perpendicular, from Dunkirk\'s latitude')
    d0 = S['dunkerque']['lat']; worst = (0, '')
    for k, v in sorted(S.items(), key=lambda kv: kv[1]['no']):
        if v['lon_w'] is None: continue
        w_calc = math.radians(v['lon_w']) * math.cos(math.radians(v['lat'])) * R_TOISES    # rough: a sphere
        if abs(w_calc - v['w']) > 60: print('   %-18s to the meridian %.1f, from its longitude about %.0f' % (v['name'], v['w'], w_calc))
        worst = max(worst, (abs(w_calc - v['w']), v['name']))
    print('   (a sphere of round radius: agreement within %.0f toises everywhere, worst at %s; this only catches a gross misreading)' % worst)
    print('\n3. Table IV held to Table V: each printed azimuth beside the bearing in the plane of Table V with the convergence of meridians')
    # (a) signs: in a two-tone scan a plus can lose its upright stroke; a station whose sign as typed is contradicted by
    #     its azimuths is found by turning its sign and counting the azimuths that then fit within 2 minutes
    flips = []
    for n in sorted(S):
        if n == 'dunkerque' or S[n]['w'] is None: continue
        r0 = [r for r in az_misfits(S, A, -1, flips) if n in (r[2], r[3])]; r1 = [r for r in az_misfits(S, A, -1, flips + [n]) if n in (r[2], r[3])]
        if r0 and sum(1 for r in r1 if r[0] < 120) > sum(1 for r in r0 if r[0] < 120):
            flips.append(n); print('   SIGN TURNED: %s is typed %+.1f; with the other sign %d of its %d azimuths fit within 2 minutes, with the typed sign %d' % (S[n]['name'], S[n]['w'], sum(1 for r in r1 if r[0] < 120), len(r1), sum(1 for r in r0 if r[0] < 120)))
    for n in flips: S[n]['w'] = -S[n]['w']
    # (b) the sign of the convergence, from the tables themselves
    best = min((sorted(r[0] for r in az_misfits(S, A, k))[len(az_misfits(S, A, k)) // 2], k) for k in (1, -1)); k = best[1]
    rows = sorted(az_misfits(S, A, k), reverse=True)
    print('   the convergence enters with the sign %+d (found from the tables: the other sign gives a middle misfit of %.0f")' % (k, sorted(r[0] for r in az_misfits(S, A, -k))[len(rows) // 2]))
    print('   azimuths with both ends in Table V: %d; printed less reckoned: middle size %.1f", 9 in 10 within %.1f", largest %.1f"' % (len(rows), sorted(r[0] for r in rows)[len(rows) // 2], sorted(r[0] for r in rows)[int(len(rows) * 0.9)], rows[0][0]))
    for r in rows[:6]: print('      %-18s -> %-18s printed %9.4f  less reckoned %+7.1f"   (%.0f toises: %.2f toises across)' % (r[2], r[3], r[4], r[1], r[5], r[5] * math.radians(abs(r[1]) / 3600)))
    mine = ('brie', 'montlheri', 'malvoisine', 'dammartin', 'saint-christophe', 'clermont', 'jonquieres', 'coivrel', 'sourdon', 'amiens')
    print('   the azimuths between two of the ten stations that bear the names of Picard\'s marks:')
    for r in sorted(rows, key=lambda r: (r[2], r[3])):
        if r[2] in mine and r[3] in mine: print('      %-16s -> %-16s printed %9.4f  less reckoned %+6.1f"  (%.2f toises across in %.0f)' % (r[2], r[3], r[4], r[1], r[5] * math.radians(abs(r[1]) / 3600), r[5]))
    unread = [(a, b) for (a, b), az in A.items() if az is None]
    print('   unread azimuths (a question mark in both typings): %s' % ', '.join('%s->%s' % ab for ab in unread))
    print('\n4. The stations of Table V that bear the names of Picard\'s marks: ' + ', '.join(S[k]['name'] for k in ('brie', 'montlheri', 'malvoisine', 'dammartin', 'saint-christophe', 'clermont', 'jonquieres', 'coivrel', 'sourdon', 'amiens')))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if mode == 'check': check()
    elif mode == 'real':
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import compareD; compareD.main()
    else: raise SystemExit(__doc__)
