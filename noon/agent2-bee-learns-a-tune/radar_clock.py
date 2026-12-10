"""radar_clock.py READ-BY-EYE.tsv DIR OUT.json -- the number of each fix of the radar videos, read by program, and its clock time.
radar_track.py keeps, for each fix of a video, the blue of the text row's left part ("Frame No->153--Capture at ...").  This reads the number after
"No->": its digits stand in cells of one width, up to the dash that follows; each cell is held against the digits of the fixes whose numbers I read by eye
(READ-BY-EYE.tsv: every tenth fix and the last) and takes the label of the nearest (fewest unlike pixels).
Checks, each printed: (1) the reader against the eye, leaving out, for each fix read by eye, that fix's own digits; (2) the numbers of a video never
fall; (3) the clock: one turn of the radar, in seconds, from the first and last clock time of each video, and how far the other clock times read by
eye lie from the line (they are printed to the second).  Writes for each fix its number and its seconds after the video's first fix."""
import json, sys
import numpy as np
by_eye = {}
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    v, fix, frame, clock = line.rstrip('\n').split('\t'); h, m, s = map(int, clock.split(':')); by_eye.setdefault(v, {})[int(fix)] = (int(frame), 3600 * h + 60 * m + s)
X0, WIDE = 132, 11          # the number's digits stand in cells 11 pixels wide from 132 pixels into the kept part of the row (all digits of this print are as wide)
def digits(mask):
    """the cells of the number: from the first cell on, until a cell that holds a dash or nothing (ink in fewer than 8 rows)"""
    out = []
    for k in range(4):
        g = mask[:, X0 + WIDE * k: X0 + WIDE * (k + 1)]; ys = np.nonzero(g.any(axis=1))[0]
        if len(ys) < 8: break          # a digit has ink in ten rows or more; a dash in two or three (and a stray pixel or two of the video's noise)
        out.append((g.copy(), int(g.sum())))
    return out
V = {}; labelled = []          # (video, fix, place in the number, bitmap, digit)
for v in sorted(by_eye):
    M = np.load('%s/track-%s-text.npz' % (sys.argv[2], v))['masks']; V[v] = [digits(m) for m in M]
    for fix, (frame, _) in by_eye[v].items():
        ds = V[v][fix - 1]; assert len(ds) == len(str(frame)), (v, fix, frame, len(ds))
        for k, ((g, w), ch) in enumerate(zip(ds, str(frame))): labelled.append((v, fix, k, g, int(ch)))
print('digits read by eye: %d, of each kind: %s' % (len(labelled), ' '.join('%d:%d' % (d, sum(1 for l in labelled if l[4] == d)) for d in range(10))))
assert all(sum(1 for l in labelled if l[4] == d) >= 3 for d in range(10))
def read(g, leave=None):
    best = min(((int((g != t).sum()), d) for (v, fix, k, t, d) in labelled if (v, fix) != leave)); return best[1], best[0]
# (1) the reader against the eye, each fix's own digits left out
wrong = 0; worst = 0
for v, fix, k, g, d in labelled:
    r, dist = read(g, leave=(v, fix)); wrong += r != d; worst = max(worst, dist)
print('(1) the reader against the eye, each fix\'s own digits left out: %d of %d digits read otherwise; the farthest a digit lay from its nearest: %d pixels' % (wrong, len(labelled), worst)); print('FIG clock_digits_by_eye %d' % len(labelled)); print('FIG clock_digits_read_otherwise %d' % wrong)
OUT = {}
for v in sorted(V):
    nums = []; far = 0
    for ds in V[v]:
        s = ''
        for g, w in ds: r, dist = read(g); s += str(r); far = max(far, dist)
        nums.append(int(s))
    falls = sum(1 for a, b in zip(nums, nums[1:]) if b < a); same = sum(1 for a, b in zip(nums, nums[1:]) if b == a); eye = by_eye[v]; assert all(nums[f - 1] == eye[f][0] for f in eye)
    f0, f1 = min(eye), max(eye); turn = (eye[f1][1] - eye[f0][1]) / (eye[f1][0] - eye[f0][0]); off = max(abs(eye[f0][1] + (eye[f][0] - eye[f0][0]) * turn - eye[f][1]) for f in eye)
    secs = [round((n - nums[0]) * turn, 1) for n in nums]; OUT[v] = {'numbers': nums, 'seconds': secs, 'turn': turn, 'first_clock': eye[f0][1]}
    jumps = [(a, b) for a, b in zip(nums, nums[1:]) if b - a > 3]
    print('%s: %d fixes, numbers %d to %d; (2) the number falls %d times and stays %d times; the farthest a digit lay from its nearest: %d pixels; (3) one turn of the radar %.3f s; the %d clock times read by eye lie within %.1f s of the line; gaps of more than three turns: %s' % (v, len(nums), nums[0], nums[-1], falls, same, far, turn, len(eye), off, ', '.join('%d to %d' % j for j in jumps) or 'none'))
    print('FIG %s_fixes %d' % (v, len(nums))); print('FIG %s_falls %d' % (v, falls)); print('FIG %s_turn %.2f' % (v, turn)); print('FIG %s_clock_off %.1f' % (v, off)); print('FIG %s_same %d' % (v, same))
json.dump(OUT, open(sys.argv[3], 'w'))
