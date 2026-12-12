#!/usr/bin/env python
"""Made-up stations with known answers, written in the weather service's
file form.  Usage: python -I make_fakes.py FAKE_DIR
Writes FAKE_DIR/kl/tageswerte_KL_9xxxx_..._hist.zip and
FAKE_DIR/expected.tsv (what the table ought to say)."""
import sys
import os
import math
import zipfile
import datetime

import numpy as np

W = 2 * math.pi / 365
MLEN = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
HEADER = ('STATIONS_ID;MESS_DATUM;QN_3;  FX;  FM;QN_4; RSK;RSKF; SDK;SHK_TAG;'
          '  NM; VPM;  PM; TMK; UPM; TXK; TNK; TGK;eor')
HEADER_SHUFFLED = ('STATIONS_ID;MESS_DATUM;QN_3;  FX;  FM;QN_4; TNK; RSK;RSKF;'
                   ' TXK; SDK;SHK_TAG;  NM; VPM;  PM; UPM; TGK; TMK;eor')


def doy(month, day):
    """Day number counted my own way here: by a table of all 365 dates."""
    return DATES.index((month, day))


DATES = [(m + 1, d + 1) for m in range(12) for d in range(MLEN[m])]
assert len(DATES) == 365 and DATES[171] == (6, 21) and DATES[354] == (12, 21)
assert DATES[13] == (1, 14) and DATES[364] == (12, 31)


def wave(crest, amp, mean=8.0):
    d = np.arange(365)
    return mean + amp * np.cos(W * (d - crest))


class Station:
    def __init__(self, sid, y0, y1, header=HEADER, eol='\r\n', dec=4):
        self.sid, self.y0, self.y1 = sid, y0, y1
        self.header, self.eol, self.dec = header, eol, dec
        # year -> array (3, 365); nan means: written as -999
        self.val = {y: np.full((3, 365), np.nan) for y in range(y0, y1 + 1)}
        self.absent = {y: set() for y in range(y0, y1 + 1)}   # rows left out
        self.no_year = set()                                  # whole years
        self.feb29 = {}       # year -> value written for 29 Feb (else -999)

    def fill(self, years, k, arr):
        for y in years:
            self.val[y][k] = arr

    def write(self, kl_dir):
        cols = [c.strip() for c in self.header.split(';')]
        lines = [self.header]
        day = datetime.date(self.y0, 1, 1)
        end = datetime.date(self.y1, 12, 31)
        one = datetime.timedelta(days=1)
        while day <= end:
            y = day.year
            if y in self.no_year:
                day += one
                continue
            if (day.month, day.day) == (2, 29):
                v3 = [self.feb29.get(y, float('nan'))] * 3
            else:
                di = doy(day.month, day.day)
                if di in self.absent[y]:
                    day += one
                    continue
                v3 = list(self.val[y][:, di])
            vals = dict(zip(('TMK', 'TXK', 'TNK'), v3))
            out = []
            for c in cols:
                if c == 'STATIONS_ID':
                    out.append('%11d' % int(self.sid))
                elif c == 'MESS_DATUM':
                    out.append(day.strftime('%Y%m%d'))
                elif c == 'eor':
                    out.append('eor')
                elif c in vals and not math.isnan(vals[c]):
                    out.append('%*.*f' % (self.dec + 6, self.dec, vals[c]))
                elif c == 'QN_3':
                    out.append('    5')
                elif c == 'FX':
                    out.append('   7.0')     # a real-looking other column
                else:
                    out.append('-999')
            lines.append(';'.join(out))
            day += one
        text = self.eol.join(lines) + self.eol
        name = 'tageswerte_KL_%s_%d0101_%d1231_hist.zip' % (self.sid, self.y0,
                                                           self.y1)
        with zipfile.ZipFile(os.path.join(kl_dir, name), 'w',
                             zipfile.ZIP_DEFLATED) as z:
            z.writestr('Metadaten_Geographie_%s.txt' % self.sid,
                       'Stations_id;Stationshoehe\r\n')
            z.writestr('produkt_klima_tag_%d0101_%d1231_%s.txt'
                       % (self.y0, self.y1, self.sid),
                       text.encode('latin-1'))


def two_wave_extremes(c0, A1, crest1, A2, crest2):
    """Highest and lowest point of c0 + A1 cos(W(t-crest1))
    + A2 cos(2W(t-crest2)), by the roots of a quartic (not by a grid)."""
    p = A1 * np.exp(-1j * W * crest1) / 2
    q = A2 * np.exp(-2j * W * crest2) / 2
    roots = np.roots([2 * q, p, 0, -np.conj(p), -2 * np.conj(q)])
    best = []
    for z in roots:
        if abs(abs(z) - 1) < 1e-6:
            t = (np.angle(z) / W) % 365
            f = (c0 + A1 * math.cos(W * (t - crest1))
                 + A2 * math.cos(2 * W * (t - crest2)))
            best.append((f, t))
    best.sort()
    return best[-1][1], best[0][1]


def lag(t, ref):
    return (t - ref + 182.5) % 365 - 182.5


def main(fake_dir):
    kl = os.path.join(fake_dir, 'kl')
    os.makedirs(kl, exist_ok=True)
    rng = np.random.default_rng(20261212)
    P2 = range(1991, 2021)
    P1 = range(1961, 1991)
    exp = []     # id years summer winter onewave halfrange smax smin s6190 o6190 tol

    def std_fill(s):
        """mean: crest 200.3, amp 9.5; highest: crest 190, amp 11;
        lowest: crest 210.5, amp 8; 1961-90 mean: crest 185.25, amp 9."""
        s.fill(P2, 0, wave(200.3, 9.5))
        s.fill(P2, 1, wave(190.0, 11.0, 12.0))
        s.fill(P2, 2, wave(210.5, 8.0, 4.0))
        s.fill(P1, 0, wave(185.25, 9.0))
        s.fill(P1, 1, wave(180.0, 11.0, 12.0))
        s.fill(P1, 2, wave(190.0, 8.0, 4.0))
        # years outside both periods: a wild other wave that must not count
        for y in list(range(s.y0, 1961)) + list(range(2021, s.y1 + 1)):
            for k in range(3):
                s.val[y][k] = wave(20.0, 30.0, 50.0)

    # trough of a pure wave with crest c is at c + 182.5
    std = dict(summer=29.30, winter=lag(200.3 + 182.5, 354), onewave=29.30,
               halfrange=9.5, smax=19.00, smin=39.50, s6190=14.25,
               o6190=14.25)

    # 90001: pure waves, nothing lacking, 29 February written with 99.9
    s = Station('90001', 1955, 2025)
    std_fill(s)
    for y in range(1955, 2026):
        s.feb29[y] = 99.9
    s.write(kl)
    exp.append(('90001', 30, std['summer'], std['winter'], std['onewave'],
                std['halfrange'], std['smax'], std['smin'], std['s6190'],
                std['o6190'], 0.006))

    # 90002: the limits of counting, values written -999
    #   mean 1991-2020: every year lacks exactly 10 days (and 29 Feb is -999)
    #   highest: every year lacks 11 days                 -> does not qualify
    #   lowest: 1991 and 1992 lack 11 days               -> 28 years, qualifies
    #   mean 1961-90: 1961, 1962, 1963 lack 11 days       -> 27, does not
    s = Station('90002', 1955, 2025)
    std_fill(s)
    for y in P2:
        s.val[y][0, rng.choice(365, 10, replace=False)] = np.nan
        s.val[y][1, rng.choice(365, 11, replace=False)] = np.nan
    for y in (1991, 1992):
        s.val[y][2] = wave(20.0, 30.0, 300.0)     # wild, must be thrown out
        s.val[y][2, rng.choice(365, 11, replace=False)] = np.nan
    for y in (1961, 1962, 1963):
        s.val[y][0, rng.choice(365, 11, replace=False)] = np.nan
    s.write(kl)
    exp.append(('90002', 30, std['summer'], std['winter'], std['onewave'],
                std['halfrange'], None, std['smin'], None, None, 0.006))

    # 90003: rows ABSENT from the file instead of -999
    #   every year 10 rows absent; 1995 has 11 absent and wild values;
    #   1996 is wholly absent  -> 28 years, same answers
    s = Station('90003', 1961, 2020, eol='\n')
    std_fill(s)
    for y in P2:
        s.absent[y] = set(int(i) for i in rng.choice(365, 10, replace=False))
    for k in range(3):
        s.val[1995][k] = wave(20.0, 30.0, 300.0)
    s.absent[1995] = set(int(i) for i in rng.choice(365, 11, replace=False))
    s.no_year.add(1996)
    s.write(kl)
    exp.append(('90003', 28, std['summer'], std['winter'], std['onewave'],
                std['halfrange'], std['smax'], std['smin'], std['s6190'],
                std['o6190'], 0.006))

    # 90004: as 90003, and 1997 lacks 11 as well -> 27 years: NOT in the table
    s = Station('90004', 1961, 2020)
    std_fill(s)
    s.absent[1995] = set(int(i) for i in rng.choice(365, 11, replace=False))
    s.no_year.add(1996)
    s.val[1997][0, rng.choice(365, 11, replace=False)] = np.nan
    s.write(kl)

    # 90005: two waves; the warmest day is NOT the yearly wave's crest
    c0, A1, c1, A2, c2 = 9.0, 9.0, 197.0, 1.5, 40.0
    d = np.arange(365)
    two = c0 + A1 * np.cos(W * (d - c1)) + A2 * np.cos(2 * W * (d - c2))
    hi, lo = two_wave_extremes(c0, A1, c1, A2, c2)
    s = Station('90005', 1991, 2020, dec=6)
    for k in range(3):
        s.fill(P2, k, two)
    s.write(kl)
    # (all three temperatures carry the same curve here, so summer_max and
    #  summer_min are the same summer lag; my first sheet had the winter
    #  lag in the summer_min place by a slip of mine, and the test said so)
    exp.append(('90005', 30, lag(hi, 171), lag(lo, 354), 26.0, 9.0,
                lag(hi, 171), lag(hi, 171), None, None, 0.006))
    print('90005: warmest day %.4f, coldest day %.4f (by the quartic)'
          % (hi, lo))

    # 90006: a day lacking in one year is left out of that day's mean.
    #   wave everywhere; the year 2000 is 30 degrees warmer but lacks days
    #   100..109.  The curve must be wave+1 except on days 100..109 (wave).
    s = Station('90006', 1991, 2020)
    for k in range(3):
        s.fill(P2, k, wave(200.3, 9.5))
        s.val[2000][k] = wave(200.3, 9.5) + 30.0
        s.val[2000][k, 100:110] = np.nan
    s.write(kl)
    # (checked on the curve itself in test_fakes.py)

    # 90007: noise; one decimal as in the real files
    s = Station('90007', 1991, 2020, dec=1)
    for y in P2:
        for k in range(3):
            s.val[y][k] = wave(200.3, 9.5) + rng.normal(0, 4.0, 365)
    s.write(kl)
    exp.append(('90007', 30, 29.30, lag(200.3 + 182.5, 354), 29.30, 9.5,
                29.30, 29.30, None, None, 3.0))

    # 90008..90010: the turn of the year; columns in another order
    for sid, trough, hdr in (('90008', 13.0, HEADER_SHUFFLED),
                             ('90009', 360.0, HEADER),
                             ('90010', 350.0, HEADER)):
        crest = (trough + 182.5) % 365
        s = Station(sid, 1991, 2020, header=hdr)
        s.fill(P2, 0, wave(crest, 9.5))
        s.fill(P2, 1, wave(crest + 5, 9.5))
        s.fill(P2, 2, wave(crest - 5, 9.5))
        s.write(kl)
        exp.append((sid, 30, lag(crest, 171), lag(trough, 354),
                    lag(crest, 171), 9.5, lag(crest + 5, 171),
                    lag(crest - 5, 171), None, None, 0.006))

    with open(os.path.join(fake_dir, 'expected.tsv'), 'w') as f:
        f.write('id\tyears\tsummer\twinter\tonewave\thalfrange\tsummer_max'
                '\tsummer_min\tsummer_6190\tonewave_6190\ttolerance\n')
        for e in exp:
            f.write('\t'.join('' if x is None else
                              (x if isinstance(x, str) else
                               str(x) if isinstance(x, int) else '%.4f' % x)
                              for x in e) + '\n')
    print('wrote %d made-up stations' % len(os.listdir(kl)))


if __name__ == '__main__':
    main(sys.argv[1])
