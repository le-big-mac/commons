"""shape.py -- the SHAPE of a creak's pitch over time, from the measuring program's frames.

A door that is pushed starts from rest, moves, and comes to rest.  If the rate of slips follows the speed, a stretch of creak that
lasts from the start of a push to its end begins low, is higher in its middle, and ends low: a HUMP.  If the rate had nothing to do
with the speed, a stretch would as often be a CUP (high at both ends, lower in the middle) as a hump.

A STRETCH is a run of counted frames with no gap longer than GAP, at least MIN_STRETCH long.  For each stretch:
    a = the median rate of its first EDGE frames, b = of its last EDGE frames, c = the median rate of its middle half
    ends = log2( sqrt(a*b) / c )       below 0: the ends are lower than the middle (a hump); above 0: higher (a cup);
                                       near 0: flat, or a steady climb or fall (whose ends average out on a logarithmic scale)
    HUMP if ends <= -TILT, CUP if ends >= +TILT, else NEITHER.   glide = log2(b / a): above 0 the stretch ends higher than it began."""
import numpy as np
import track
GAP = 0.03; MIN_STRETCH = 0.20; EDGE = 3; TILT = 0.10

def stretches(fr, m):
    """lists of frame indices: runs of counted frames, gaps of at most GAP bridged, each at least MIN_STRETCH long"""
    idx = np.where(m)[0]; out = []; cur = []
    for i in idx:
        if cur and (fr[i, 0] - fr[cur[-1], 0]) > GAP + track.HOP * 1.01: out.append(cur); cur = []
        cur.append(int(i))
    if cur: out.append(cur)
    return [s for s in out if fr[s[-1], 0] - fr[s[0], 0] >= MIN_STRETCH - 1e-9]

def describe(fr, s):
    r = fr[s, 1]; n = len(r); a = float(np.median(r[:EDGE])); b = float(np.median(r[-EDGE:])); c = float(np.median(r[n // 4:max(n // 4 + 1, n - n // 4)]))
    ends = float(np.log2(np.sqrt(a * b) / c)); kind = 'hump' if ends <= -TILT else 'cup' if ends >= TILT else 'neither'
    return dict(start=float(fr[s[0], 0]), seconds=float(fr[s[-1], 0] - fr[s[0], 0]), a=a, b=b, c=c, ends=ends, glide=float(np.log2(b / a)), kind=kind)

def shapes(x, sr):
    fr = track.frames(x, sr); m = track.counted(fr); return [describe(fr, s) for s in stretches(fr, m)]
