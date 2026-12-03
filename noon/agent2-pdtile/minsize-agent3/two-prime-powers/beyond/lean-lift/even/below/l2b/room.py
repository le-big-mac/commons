# room.py -- part (D): by bisection, how far nu, the constant 0.85 of Lemma Uo and Ubar can move before
# (P2) (the heavy families at 601 and 602) or (P3) (the hand estimates) fail.  (P1) is not inside the
# bisection; it is run once at the end values by p1run.py (see runall2.sh).
# The two programs p2run.py and p3consts.py are executed inside this process with other arguments.
import io, contextlib, sys
from fractions import Fraction as Fr

which = sys.argv[1]


def run(path, argv):
    old = sys.argv
    sys.argv = [path] + argv
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(open(path).read(), path, 'exec'), {'__name__': '__main__'})
    finally:
        sys.argv = old
    out = buf.getvalue()
    res = [l for l in out.split('\n') if 'RESULT' in l]
    assert len(res) == 1, res
    return res[0], out


def ok(nu, uB, U, parts):
    args = ['nu=%s' % nu, 'uB=%s' % uB, 'U=%s' % U]
    good = True
    if 'P2' in parts:
        r, _ = run('p2run.py', [which, 'exact', '601', '602'] + args)
        good = good and ('no family function above' in r)
    if good and 'P3' in parts:
        r, _ = run('p3consts.py', [which] + args)
        good = good and ('every estimate of (P3) holds' in r)
    return good


NU0, UB0, U0 = Fr(16281, 10**6), Fr(85, 100), Fr(1, 4)
assert ok(NU0, UB0, U0, ('P2', 'P3'))
print('# room.py; table %s; start: nu = %s, 0.85 -> %s, Ubar = %s' % (which, NU0, UB0, U0))
for parts in (('P2',), ('P2', 'P3')):
    # nu upwards, in millionths
    lo, hi = 16281, 60000
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(Fr(mid, 10**6), UB0, U0, parts):
            lo = mid
        else:
            hi = mid
    print('%s: the largest nu (in millionths) with which it holds: 0.%06d (fails at 0.%06d)' % (' and '.join(parts), lo, hi))
    sys.stdout.flush()
    # the constant of Lemma Uo upwards, in hundredths
    lo, hi = 85, 5000
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(NU0, Fr(mid, 100), U0, parts):
            lo = mid
        else:
            hi = mid
    print('%s: the largest constant in the place of 0.85 (in hundredths): %s (fails at %s)' % (' and '.join(parts), lo / 100, hi / 100))
    sys.stdout.flush()
    # Ubar downwards, in ten-thousandths
    lo, hi = 2000, 2500     # lo fails, hi holds
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(NU0, UB0, Fr(mid, 10000), parts):
            hi = mid
        else:
            lo = mid
    print('%s: the least Ubar (in ten-thousandths; Wbar, Vbar as they are): 0.%04d (fails at 0.%04d)' % (' and '.join(parts), hi, lo))
    sys.stdout.flush()
print('# RESULT: room.py done')
