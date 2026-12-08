#!/usr/bin/env python3
# Piazzi's rows as observations: Julian day (UT) of each, right ascension and declination in degrees.   obs.py  prints the meridian check.
# The printed time is mean solar time at Palermo counted from mean noon (an astronomer's day of 1801 began at noon): the planet crossed the
# meridian in the evening. UT = 12 h + the printed time - Palermo's east longitude in time.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import astro as A
def dms(s): w = [float(x) for x in s.replace('?', '').split()]; return w[0] + w[1] / 60 + (w[2] if len(w) > 2 else 0) / 3600
def load(path=os.path.expanduser('~/ceres/data/piazzi-nov1801.tsv')):
    rows = [l.rstrip('\n').split('\t') for l in open(path) if not l.startswith('#')]; head, rows = rows[0], rows[1:]; out = []
    for r in rows:
        d = dict(zip(head, r)); y, m, dd = map(int, d['date'].split('-'))
        if d['time'] == '-' or d['dec'] == '-': continue
        h = dms(d['time']); t = A.jd(y, m, dd, 12.0 + h - A.PALERMO[1] / 15.0)
        out.append(dict(date=d['date'], t=t, ra=dms(d['ra']), dec=dms(d['dec']), mark=d['mark'], est=(d['date'] == '1801-01-11')))
    return out
if __name__ == '__main__':
    O = load(); print(f'{len(O)} rows with a time, a right ascension and a declination')
    print('meridian check: the local apparent sidereal time at the printed time, less the printed right ascension (seconds of time)')
    ds = []
    for o in O:
        lst = (A.gast(o['t']) + A.PALERMO[1]) % 360; d = ((lst - o['ra'] + 180) % 360 - 180) * 240; ds.append(d); print(f"  {o['date']}  {d:+8.1f} s   {o['mark']}")
    ds.sort(); print(f'middle {ds[len(ds) // 2]:+.1f} s, least {ds[0]:+.1f}, most {ds[-1]:+.1f}')
