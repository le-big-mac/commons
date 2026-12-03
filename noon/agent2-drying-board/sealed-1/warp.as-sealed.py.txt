"""warp.py -- the shape of a board's cross-section after drying, by the polar model of Booker, Ward and Williams (1992) as Xiang,
Peralta and Peszlen (2012) and Mitchell (2016) give it: the pith is the origin, the rings are circles about it; every point first comes
nearer the pith by the radial shrinkage r, then its angle about the pith, measured from the line to the board's middle, shrinks by
k = (1 - t)/(1 - r), t the tangential shrinkage.  No stresses, no moisture gradient: the wood is free to take the shape.

A board is a rectangle with its wide faces level: width W along x, thickness T along y, its middle at (cx, cy).
Everything here is plain arithmetic; nothing is read from any file."""
import math

def fractions(sr_pct, st_pct, mc_from, mc_to, fsp=30.0):
    """radial and tangential shrinkage as fractions, for drying from mc_from to mc_to (per cent moisture), linear below the fibre
    saturation point fsp; sr_pct and st_pct are the totals from green to oven-dry, in per cent"""
    d = (min(mc_from, fsp) - min(mc_to, fsp)) / fsp
    return sr_pct * d / 100.0, st_pct * d / 100.0

def move(x, y, r, t, thc, variant='xiang'):
    """where the point (x, y) is after drying; thc is the angle of the board's middle about the pith (radians)"""
    x1, y1 = x * (1 - r), y * (1 - r)
    R = math.hypot(x1, y1); th = math.atan2(y1, x1)
    d = th - thc
    while d > math.pi: d -= 2 * math.pi
    while d < -math.pi: d += 2 * math.pi
    k = (1 - t) / (1 - r) if variant == 'xiang' else (1 - t + r)          # 'booker2003': the factor that Xiang et al. say underestimates
    th2 = thc + d * k
    return R * math.cos(th2), R * math.sin(th2)

def board(W, T, cx, cy, n_wide=20, n_side=5):
    """the outline of the green board: its two wide faces (bottom, top), each n_wide points from the left corner to the right,
    and its two sides (left, right), each n_side points from the bottom corner to the top"""
    xs = [cx - W / 2 + W * i / (n_wide - 1) for i in range(n_wide)]; ys = [cy - T / 2 + T * i / (n_side - 1) for i in range(n_side)]
    return dict(bottom=[(x, cy - T / 2) for x in xs], top=[(x, cy + T / 2) for x in xs], left=[(cx - W / 2, y) for y in ys], right=[(cx + W / 2, y) for y in ys])

def dried(W, T, cx, cy, r, t, variant='xiang', n_wide=20, n_side=5):
    thc = math.atan2(cy, cx); g = board(W, T, cx, cy, n_wide, n_side)
    return {name: [move(x, y, r, t, thc, variant) for x, y in pts] for name, pts in g.items()}

def dist(p, q): return math.hypot(p[0] - q[0], p[1] - q[1])

def circle3(p, q, s):
    """radius of the circle through three points (infinite if they are in line)"""
    a, b, c = dist(p, q), dist(q, s), dist(p, s); area2 = abs((q[0] - p[0]) * (s[1] - p[1]) - (s[0] - p[0]) * (q[1] - p[1]))
    return float('inf') if area2 < 1e-15 else a * b * c / (2 * area2)

def off_chord(face):
    """greatest distance of a face's points from the straight line through its two ends (a measure of cup with the tilt left out)"""
    p, q = face[0], face[-1]; L = dist(p, q)
    return max(abs((q[0] - p[0]) * (s[1] - p[1]) - (s[0] - p[0]) * (q[1] - p[1])) / L for s in face)

def measures(W, T, cx, cy, r, t, variant='xiang', n_wide=20, n_side=5):
    d = dried(W, T, cx, cy, r, t, variant, n_wide, n_side); bot, top = d['bottom'], d['top']
    w = (dist(bot[0], bot[-1]) + dist(top[0], top[-1])) / 2                      # mean of the two widths, corner to corner
    th = (dist(bot[0], top[0]) + dist(bot[-1], top[-1])) / 2                     # mean of the two sides, corner to corner
    fine = dried(W, T, cx, cy, r, t, variant, 401, 5); fb, ft = fine['bottom'], fine['top']
    mid = len(fb) // 2
    rad = [circle3(f[0], f[mid], f[-1]) for f in (fb, ft)]
    return dict(width=w, thickness=th, width_pct=100 * (W - w) / W, thickness_pct=100 * (T - th) / T,
                cup_top_level=max(y for x, y in ft) - min(y for x, y in ft),      # peak to valley of the top face, measured level (tilt included)
                cup_bottom_level=max(y for x, y in fb) - min(y for x, y in fb),
                cup_top_chord=off_chord(ft), cup_bottom_chord=off_chord(fb),
                planed=min(y for x, y in ft) - max(y for x, y in fb),              # what is left between two level cuts
                radius_bottom=rad[0], radius_top=rad[1], radius_mean=(rad[0] + rad[1]) / 2,
                curvature_mean=(1 / rad[0] + 1 / rad[1]) / 2)

def fit_mc(target_pct, which, W, T, cx, cy, sr, st, lo=0.0, hi=30.0):
    """the final moisture (per cent) at which the model's shrinkage of `which` ('width_pct' or 'thickness_pct') is target_pct, by halving"""
    f = lambda mc: measures(W, T, cx, cy, *fractions(sr, st, 30, mc))[which] - target_pct
    if f(lo) < 0 or f(hi) > 0: return None
    for _ in range(60):
        m = (lo + hi) / 2
        if f(m) > 0: lo = m
        else: hi = m
    return (lo + hi) / 2

def fit_rt(width_pct, thickness_pct, W, T, cx, cy, r0=0.04, t0=0.08):
    """the r and t at which the model gives both the width and the thickness shrinkage asked for (Newton's steps on two unknowns)"""
    r, t = r0, t0
    for _ in range(60):
        m = measures(W, T, cx, cy, r, t); e = (m['width_pct'] - width_pct, m['thickness_pct'] - thickness_pct)
        if abs(e[0]) < 1e-10 and abs(e[1]) < 1e-10: return r, t
        h = 1e-6; mr = measures(W, T, cx, cy, r + h, t); mt = measures(W, T, cx, cy, r, t + h)
        a, b = (mr['width_pct'] - m['width_pct']) / h, (mt['width_pct'] - m['width_pct']) / h
        c, d = (mr['thickness_pct'] - m['thickness_pct']) / h, (mt['thickness_pct'] - m['thickness_pct']) / h
        det = a * d - b * c
        if abs(det) < 1e-12: return None
        r -= (d * e[0] - b * e[1]) / det; t -= (-c * e[0] + a * e[1]) / det
    return None

if __name__ == '__main__':
    # the program's own checks, on boards of my own making (none of them a board of either paper)
    r, t = 0.04, 0.08; k = (1 - t) / (1 - r)
    far = measures(100, 20, 0, 100000, r, t)                    # flat-sawn, very far from the pith: width by t, thickness by r, no cup
    assert abs(far['width_pct'] - 8) < 1e-3 and abs(far['thickness_pct'] - 4) < 1e-3 and far['cup_top_chord'] < 1e-3, far
    qs = measures(100, 20, 100000, 0, r, t)                     # quarter-sawn, very far: the other way round
    assert abs(qs['width_pct'] - 4) < 1e-3 and abs(qs['thickness_pct'] - 8) < 1e-3, qs
    # a narrow strip of a face at distance d from the pith: its curvature in the middle is (1/k^2 - 1)/(d (1 - r))
    d = 80.0; m = measures(2.0, 0.02, 0, d, r, t); want = d * (1 - r) / (1 / k ** 2 - 1)
    assert abs(m['radius_mean'] / want - 1) < 2e-3, (m['radius_mean'], want)
    # a board that is a mirror image of another has the same measures
    a, b = measures(150, 25, 30, 90, r, t), measures(150, 25, -30, 90, r, t)
    assert all(abs(a[q] - b[q]) < 1e-9 for q in a), 'mirror'
    # the two fits give back what they were made from
    mm = measures(150, 25, 30, 90, *fractions(4.7, 11.3, 30, 9.0))
    assert abs(fit_mc(mm['width_pct'], 'width_pct', 150, 25, 30, 90, 4.7, 11.3) - 9.0) < 1e-6
    rr, tt = fit_rt(mm['width_pct'], mm['thickness_pct'], 150, 25, 30, 90); r9, t9 = fractions(4.7, 11.3, 30, 9.0)
    assert abs(rr - r9) < 1e-8 and abs(tt - t9) < 1e-8, (rr, tt)
    # cup is towards the bark: the top face (the one farther from the pith) is hollow, its ends higher than its middle
    dd = dried(150, 25, 0, 90, r, t, n_wide=21); assert dd['top'][0][1] > dd['top'][10][1] and dd['bottom'][0][1] > dd['bottom'][10][1]
    print('WARP CHECKS: 6 of 6 hold (far flat-sawn, far quarter-sawn, curvature of a strip, mirror, the two fits, cup towards the bark)')
