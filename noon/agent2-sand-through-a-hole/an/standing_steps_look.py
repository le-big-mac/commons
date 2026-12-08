"""standing_steps_look.py RUNS-FOLDER : what sheet 11's lines do not read.  The lines use the sums over the steps in which the bin was
running (within a quarter of a time unit of a disc's passing).  Here, for the four sets: what share of the steps that is, and the pressure
over the hole (the scorer's 32 squares) by the sums over EVERY step, standing under arches included, with its ratio between the fillings;
and beside the contacts' pressure what the discs' own motion carries through a level cut there (mass times the square of the falling
speed), which no line reads.  And, after the plain reader saw on the page that the whole bottom of the stiff-rolling bin carries more
under 4,000 discs than they weigh: the weight of the discs in the bin (the mean of the run's samples from 30 time units on) beside the
bottom's whole force by every step and by the running steps."""
import sys, glob, math, re, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MID = 20.0
def one(c):
    out = []
    for p in sorted(glob.glob(R + c + '/s*.stress')):
        h = open(p).readline(); m = re.search(r'every step (\d+), steps with the bin running (\d+)', h); st = np.loadtxt(p)
        cx, cy = st[:, 0] + 0.5, st[:, 1] + 0.5; hole = (np.abs(cx - MID) < 4) & (cy > 1) & (cy < 5)
        bo = np.loadtxt(p[:-7] + '.bottom'); S = np.loadtxt(p[:-7] + '.samples'); S = S[S[:, 0] >= 30.0]
        out.append([int(m.group(2)) / int(m.group(1)), st[hole, 2].mean(), st[hole, 6].mean(), st[hole, 9].mean(), S[:, 7].mean(), bo[:, 1].sum() / S[:, 7].mean(), bo[:, 2].sum() / S[:, 7].mean()])
    return np.array(out)
def ms(v): return v.mean(), v.std(ddof=1) / math.sqrt(len(v))
for c, name in (('F-free', 'free rolling'), ('F-stiff', 'rolling resisted everywhere'), ('F-HMN', 'resisted in the wedges, the mouth and the inner ring'), ('F-W8', 'resisted within 8 of the hole\'s middle')):
    lo, hi = one(c + '-low'), one(c + '-high'); ra = hi[:, 1].mean() / lo[:, 1].mean(); rb = hi[:, 2].mean() / lo[:, 2].mean()
    ea = ra * math.hypot(ms(lo[:, 1])[1] / ms(lo[:, 1])[0], ms(hi[:, 1])[1] / ms(hi[:, 1])[0])
    print('%-8s %s' % (c, name))
    print('     steps with the bin running, of every 100 steps: %.1f (2,000 discs), %.1f (4,000)' % (100 * lo[:, 0].mean(), 100 * hi[:, 0].mean()))
    print('     over the hole by EVERY step: %.2f +- %.2f -> %.2f +- %.2f, times %.3f +- %.3f (by the running steps, as scored: times %.3f)' % (ms(lo[:, 1]) + ms(hi[:, 1]) + (ra, ea, rb)))
    print('     what the discs\' own motion carries there (running steps): %.2f -> %.2f, beside the contacts\' %.2f -> %.2f' % (lo[:, 3].mean(), hi[:, 3].mean(), lo[:, 2].mean(), hi[:, 2].mean()))
    print('     the discs in the bin weigh %.1f -> %.1f; the whole bottom carries, of that weight: by every step %.4f -> %.4f; by the running steps %.4f -> %.4f' % (lo[:, 4].mean(), hi[:, 4].mean(), lo[:, 5].mean(), hi[:, 5].mean(), lo[:, 6].mean(), hi[:, 6].mean()))
    for key, col in (('running', 0), ('every', 1), ('scored', 2), ('motion', 3), ('weight', 4), ('bottomevery', 5), ('bottomrunning', 6)):
        a, b = ms(lo[:, col]), ms(hi[:, col]); r = b[0] / a[0]; print('FIG steps %s %s %.7f %.7f %.7f %.7f %.7f %.7f' % (c, key, a[0], a[1], b[0], b[1], r, r * math.hypot(a[1] / a[0], b[1] / b[0])))
