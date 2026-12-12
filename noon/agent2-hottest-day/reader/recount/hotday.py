#!/usr/bin/env python
"""HOTDAY-RECOUNT: an independent program.

Reads the German weather service's daily values (one zip a station), builds
the year's curve of a temperature for a thirty-year period, fits a constant
and two harmonics, and finds the warmest and the coldest day.

Usage:  python -I hotday.py KL_DIR OUT_DIR
Writes OUT_DIR/table.tsv, OUT_DIR/all.tsv, OUT_DIR/diagnostics.tsv,
OUT_DIR/curves.npz
"""
import sys
import os
import re
import math
import zipfile

import numpy as np

NDAYS = 365
MONTH_LEN = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
MONTH_START = tuple(sum(MONTH_LEN[:m]) for m in range(12))
VARS = ('TMK', 'TXK', 'TNK')
PERIODS = (('9120', 1991, 2020), ('6190', 1961, 1990))
MAX_LACK = 10        # a year counts if at most this many of 365 days lack
MIN_YEARS = 28       # a station qualifies with at least this many years
OMEGA = 2.0 * math.pi / NDAYS
DAY_SOLSTICE_SUMMER = 171   # 21 June, days numbered from 0
DAY_SOLSTICE_WINTER = 354   # 21 December
MISSING = -999.0

assert MONTH_START[5] + 21 - 1 == DAY_SOLSTICE_SUMMER
assert MONTH_START[11] + 21 - 1 == DAY_SOLSTICE_WINTER
assert MONTH_START[11] + 31 - 1 == 364


def day_index(month, day):
    """0 for 1 January ... 364 for 31 December; None for 29 February.
    Raises ValueError for a date that cannot be."""
    if not 1 <= month <= 12:
        raise ValueError('month %r' % month)
    if month == 2 and day == 29:
        return None
    if not 1 <= day <= MONTH_LEN[month - 1]:
        raise ValueError('day %r of month %r' % (day, month))
    return MONTH_START[month - 1] + day - 1


def read_station(path):
    """Returns (data, diag).  data: {year: array (3, 365) of TMK, TXK, TNK,
    nan where the value lacks}.  diag: a dict of counts of odd things."""
    diag = dict(lines=0, bad_lines=0, bad_dates=0, feb29=0, duplicates=0,
                out_of_range=0, id_mismatch=0, members=0, unparsable=0,
                out_of_order=0)
    with zipfile.ZipFile(path) as z:
        members = [n for n in z.namelist()
                   if os.path.basename(n).startswith('produkt_klima_tag')]
        diag['members'] = len(members)
        if len(members) != 1:
            raise RuntimeError('%s: %d members begin produkt_klima_tag'
                               % (path, len(members)))
        with z.open(members[0]) as f:
            text = f.read().decode('latin-1')
    lines = text.split('\n')
    header = [h.strip() for h in lines[0].split(';')]
    try:
        i_date = header.index('MESS_DATUM')
        i_var = [header.index(v) for v in VARS]
    except ValueError:
        raise RuntimeError('%s: header lacks a column: %r' % (path, header))
    i_id = header.index('STATIONS_ID') if 'STATIONS_ID' in header else None
    need = max([i_date] + i_var) + 1
    m = re.search(r'_KL_(\d{5})_', os.path.basename(path))
    want_id = int(m.group(1)) if m else None

    data = {}
    seen = {}
    last_date = ''
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        diag['lines'] += 1
        fields = line.split(';')
        if len(fields) < need:
            diag['bad_lines'] += 1
            continue
        if i_id is not None and want_id is not None:
            try:
                if int(fields[i_id]) != want_id:
                    diag['id_mismatch'] += 1
            except ValueError:
                diag['id_mismatch'] += 1
        date = fields[i_date].strip()
        if len(date) != 8 or not date.isdigit():
            diag['bad_dates'] += 1
            continue
        if date <= last_date:
            diag['out_of_order'] += 1
        last_date = date
        year, month, day = int(date[:4]), int(date[4:6]), int(date[6:8])
        try:
            di = day_index(month, day)
        except ValueError:
            diag['bad_dates'] += 1
            continue
        if di is None:
            diag['feb29'] += 1
            continue
        if year not in data:
            data[year] = np.full((len(VARS), NDAYS), np.nan)
            seen[year] = np.zeros(NDAYS, dtype=bool)
        if seen[year][di]:
            diag['duplicates'] += 1
        seen[year][di] = True
        arr = data[year]
        for k, iv in enumerate(i_var):
            try:
                v = float(fields[iv])
            except ValueError:
                diag['unparsable'] += 1
                continue
            if v == MISSING:
                continue
            if not -70.0 <= v <= 60.0:
                diag['out_of_range'] += 1
            arr[k, di] = v
    return data, diag


def design(days):
    days = np.asarray(days, dtype=float)
    return np.column_stack([np.ones_like(days),
                            np.cos(OMEGA * days), np.sin(OMEGA * days),
                            np.cos(2 * OMEGA * days), np.sin(2 * OMEGA * days)])


def curve_value(coef, t):
    c0, a1, b1, a2, b2 = coef
    return (c0 + a1 * np.cos(OMEGA * t) + b1 * np.sin(OMEGA * t)
            + a2 * np.cos(2 * OMEGA * t) + b2 * np.sin(2 * OMEGA * t))


def curve_d1(coef, t):
    c0, a1, b1, a2, b2 = coef
    return (OMEGA * (-a1 * np.sin(OMEGA * t) + b1 * np.cos(OMEGA * t))
            + 2 * OMEGA * (-a2 * np.sin(2 * OMEGA * t)
                           + b2 * np.cos(2 * OMEGA * t)))


def curve_d2(coef, t):
    c0, a1, b1, a2, b2 = coef
    return (-OMEGA ** 2 * (a1 * np.cos(OMEGA * t) + b1 * np.sin(OMEGA * t))
            - 4 * OMEGA ** 2 * (a2 * np.cos(2 * OMEGA * t)
                                + b2 * np.sin(2 * OMEGA * t)))


_GRID = np.arange(0.0, NDAYS, 0.01)


def extreme(coef, sign):
    """Day (0 <= t < 365) where the fitted curve is highest (sign=+1) or
    lowest (sign=-1).  A grid of a hundredth of a day, then Newton's steps
    on the slope."""
    f = curve_value(coef, _GRID) * sign
    t0 = float(_GRID[int(np.argmax(f))])
    t = t0
    for _ in range(30):
        d2 = float(curve_d2(coef, t))
        if d2 == 0.0:
            break
        step = float(curve_d1(coef, t)) / d2
        t -= step
        if abs(step) < 1e-10:
            break
    if not abs(t - t0) <= 0.02:
        t = t0      # Newton wandered off: keep the grid's answer
    return t % NDAYS


def wrap(x):
    """Into [-182.5, 182.5)."""
    return (x + NDAYS / 2.0) % NDAYS - NDAYS / 2.0


def year_curve(data, y0, y1, k):
    """Returns (years that count, curve of 365 or None, days of the curve
    that have no value at all)."""
    counting = []
    for y in range(y0, y1 + 1):
        if y not in data:
            continue
        lack = int(np.isnan(data[y][k]).sum())
        if lack <= MAX_LACK:
            counting.append(y)
    if len(counting) < MIN_YEARS:
        return counting, None, 0
    stack = np.array([data[y][k] for y in counting])
    have = ~np.isnan(stack)
    n = have.sum(axis=0)
    total = np.where(have, stack, 0.0).sum(axis=0)
    curve = np.full(NDAYS, np.nan)
    ok = n > 0
    curve[ok] = total[ok] / n[ok]
    return counting, curve, int((~ok).sum())


def fit_curve(curve):
    ok = np.isfinite(curve)
    days = np.arange(NDAYS)[ok]
    coef, *_ = np.linalg.lstsq(design(days), curve[ok], rcond=None)
    return coef


def measures(coef):
    warm = extreme(coef, +1)
    cold = extreme(coef, -1)
    c0, a1, b1, a2, b2 = coef
    crest = (math.atan2(b1, a1) / OMEGA) % NDAYS
    return dict(warm=warm, cold=cold,
                summer=wrap(warm - DAY_SOLSTICE_SUMMER),
                winter=wrap(cold - DAY_SOLSTICE_WINTER),
                onewave=wrap(crest - DAY_SOLSTICE_SUMMER),
                halfrange=math.hypot(a1, b1),
                half2=math.hypot(a2, b2))


def analyse(data, y0, y1, k):
    counting, curve, empty_days = year_curve(data, y0, y1, k)
    res = dict(years=len(counting), qualifies=curve is not None,
               empty_days=empty_days, curve=curve, coef=None)
    if curve is not None:
        coef = fit_curve(curve)
        res['coef'] = coef
        res.update(measures(coef))
        resid = curve - curve_value(coef, np.arange(NDAYS))
        res['rms'] = float(np.sqrt(np.nanmean(resid ** 2)))
    return res


def station_results(path):
    data, diag = read_station(path)
    out = {}
    for pname, y0, y1 in PERIODS:
        for k, v in enumerate(VARS):
            out[(pname, v)] = analyse(data, y0, y1, k)
    return out, diag


def fmt(x, nd):
    return '' if x is None else '%.*f' % (nd, x)


def main(kl_dir, out_dir):
    names = sorted(n for n in os.listdir(kl_dir)
                   if n.startswith('tageswerte_KL_') and n.endswith('.zip'))
    table = []
    allrows = []
    diags = []
    curves = {}
    for name in names:
        m = re.match(r'tageswerte_KL_(\d{5})_', name)
        sid = m.group(1)
        res, diag = station_results(os.path.join(kl_dir, name))
        diags.append((sid, diag))
        for (pname, v), r in res.items():
            allrows.append((sid, pname, v, r))
            if r['qualifies']:
                curves['%s_%s_%s' % (sid, pname, v)] = r['curve']
        r = res[('9120', 'TMK')]
        if not r['qualifies']:
            continue

        def get(p, v, key):
            q = res[(p, v)]
            return q[key] if q['qualifies'] else None
        table.append([sid, str(r['years']), fmt(r['summer'], 2),
                      fmt(r['winter'], 2), fmt(r['onewave'], 2),
                      fmt(r['halfrange'], 3),
                      fmt(get('9120', 'TXK', 'summer'), 2),
                      fmt(get('9120', 'TNK', 'summer'), 2),
                      fmt(get('6190', 'TMK', 'summer'), 2),
                      fmt(get('6190', 'TMK', 'onewave'), 2)])
    with open(os.path.join(out_dir, 'table.tsv'), 'w') as f:
        f.write('\t'.join(['id', 'years', 'summer', 'winter', 'onewave',
                           'halfrange', 'summer_max', 'summer_min',
                           'summer_6190', 'onewave_6190']) + '\n')
        for row in table:
            f.write('\t'.join(row) + '\n')
    with open(os.path.join(out_dir, 'all.tsv'), 'w') as f:
        f.write('\t'.join(['id', 'period', 'var', 'years', 'qualifies',
                           'empty_days', 'warm', 'cold', 'summer', 'winter',
                           'onewave', 'halfrange', 'half2', 'rms',
                           'c0', 'a1', 'b1', 'a2', 'b2']) + '\n')
        for sid, pname, v, r in allrows:
            row = [sid, pname, v, str(r['years']),
                   '1' if r['qualifies'] else '0', str(r['empty_days'])]
            if r['qualifies']:
                row += ['%.4f' % r[k] for k in
                        ('warm', 'cold', 'summer', 'winter', 'onewave',
                         'halfrange', 'half2', 'rms')]
                row += ['%.6f' % c for c in r['coef']]
            else:
                row += [''] * 13
            f.write('\t'.join(row) + '\n')
    keys = ['members', 'lines', 'bad_lines', 'bad_dates', 'feb29',
            'duplicates', 'out_of_order', 'out_of_range', 'unparsable',
            'id_mismatch']
    with open(os.path.join(out_dir, 'diagnostics.tsv'), 'w') as f:
        f.write('\t'.join(['id'] + keys) + '\n')
        for sid, d in diags:
            f.write('\t'.join([sid] + [str(d[k]) for k in keys]) + '\n')
    np.savez_compressed(os.path.join(out_dir, 'curves.npz'), **curves)
    print('files read: %d; lines in table.tsv: %d' % (len(names), len(table)))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
