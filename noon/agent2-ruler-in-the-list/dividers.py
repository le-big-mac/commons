"""dividers.py -- walking a pair of dividers along a shoreline on the sphere.

A shoreline is a list of points (longitude, latitude in degrees) joined in order.  Each point is taken as a vector from the Earth's centre
(a sphere of radius 6371.0088 km); the dividers' opening r is a straight-line (chord) distance in kilometres, as with dividers on a globe.
From where the dividers stand, the next point is where the line FIRST leaves the ball of radius r about it (found on the stretch that ends
at the first vertex outside the ball, by solving a quadratic on that straight stretch).  The length is r times the number of steps, plus
the straight distance from the last point to the line's end (for a closed shore: back to where the walk began).  A closed shore that never
leaves the ball about its starting point (an island smaller than the opening) has no step and no remainder: it counts nothing.
A vertex counts as outside the ball when its distance is r to within one part in a million million, so that dividers which ought to land
exactly on a corner do land on it (a knife's edge otherwise: a corner missed by a hair's breadth sends the next point well off).
"""
import math
import numpy as np
R_EARTH = 6371.0088

def xyz(lon, lat):
    lo = np.radians(np.asarray(lon, dtype=np.float64)); la = np.radians(np.asarray(lat, dtype=np.float64)); c = np.cos(la)
    return R_EARTH * np.stack([c * np.cos(lo), c * np.sin(lo), np.sin(la)], axis=1)

def raw_length(P):
    """The sum of the straight stretches between consecutive points of P (an (n, 3) array in km)."""
    if len(P) < 2: return 0.0
    d = np.diff(P, axis=0); return float(np.sqrt((d * d).sum(axis=1)).sum())

def walk(P, r):
    """Walk dividers of opening r km along the open line P ((n, 3), km), from its first point.  For a closed shore give the ring with its
    first point repeated at the end.  Returns (steps, remainder in km)."""
    n = len(P)
    if n < 2: return 0, 0.0
    cur = P[0].copy(); i = 0; steps = 0; r2 = r * r; edge = r2 * (1.0 - 1e-12)
    while True:
        j = i + 1; found = -1; chunk = 8
        while j < n:
            k = min(n, j + chunk); q = P[j:k] - cur; d2 = (q * q).sum(axis=1); hit = np.nonzero(d2 >= edge)[0]
            if hit.size: found = j + int(hit[0]); break
            j = k; chunk = min(chunk * 2, 1 << 16)
        if found < 0: break
        A = cur if found == i + 1 else P[found - 1]; v = P[found] - A; u = A - cur
        a = float(v @ v); b = 2.0 * float(u @ v); c = float(u @ u) - r2
        if a == 0.0: s = 1.0
        else:
            s = (-b + math.sqrt(max(b * b - 4.0 * a * c, 0.0))) / (2.0 * a); s = min(max(s, 0.0), 1.0)
        cur = A + s * v; i = found - 1; steps += 1
    e = P[-1] - cur; return steps, float(math.sqrt(float(e @ e)))

def length(P, r, closed, starts=4):
    """The dividers' length of P at opening r.  For a closed shore (closed=True, P a ring WITHOUT its first point repeated) the walk is made
    from `starts` vertices spread evenly round the ring and the lengths are averaged; for an open line it is made from each end."""
    n = len(P)
    if closed:
        if n < 3: return 0.0
        tot = 0.0; ks = sorted(set(int(round(t * n / starts)) % n for t in range(starts)))
        for k in ks:
            Q = np.concatenate([P[k:], P[:k + 1]], axis=0); st, rem = walk(Q, r); tot += st * r + rem
        return tot / len(ks)
    if n < 2: return 0.0
    a = walk(P, r); b = walk(P[::-1], r); return 0.5 * ((a[0] * r + a[1]) + (b[0] * r + b[1]))
