#!/usr/bin/env python3
"""How often my tests cry out when nothing is there, and how often they see what is there: made-up tables only.
usage: rates.py [N]     N tables of each kind (default 40); writes scratch/rates.out
  the test of nightly means: share of tables in which fewer than 0.05 of shufflings give as much, with no night effect
      and with nights moving together by 0.6";
  the rule for slips: tables with nothing put out in which something is mended; tables with a reading a revolution out,
      a face of a star a revolution out and a star read from two points in which the stars mended are the stars put out
      and R1 comes back;
  the marked readings' ratio: how often it reaches 1.3 when the marked scatter no more than the rest, and when they
      scatter three times as widely."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reduce as R

HOME = os.path.expanduser('~/maskelyne/'); PY = [sys.executable, '-I', '-B']


def table(seed, *args):
    d = HOME + 'scratch/rates-tmp/'
    shutil.rmtree(d, ignore_errors=True)
    subprocess.run(PY + [HOME + 'src/madeup.py', d, str(seed)] + list(args), check=True, stdout=subprocess.DEVNULL)
    R.DATA = d; O, SL = R.load(); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
    return O, json.load(open(d + 'truth.json'))


def ratio(O, f):
    rms = lambda v: math.sqrt(sum(x * x for x in v) / len(v)) if v else float('nan')
    m = [f['resid'][id(o)] for o in O if o['colons'] and id(o) in f['resid']]; u = [f['dele'][id(o)] for o in O if not o['colons'] and f['dele'].get(id(o)) is not None]
    return rms(m) / rms(u)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40; L = []
    def pr(s):
        print(s, flush=True); L.append(s)
    for night in (0.0, 0.6):
        hits = 0; shares = []
        for k in range(N):
            O, T = table(5000 + k, '1.0', 'dphi=54.6', 'night=%s' % night); f = R.fit(O)
            nt = R.night_test(O, f, n=1000); shares.append(nt['share']); hits += nt['share'] < 0.05
        pr('the test of nightly means, nights moving together by %.1f": fewer than 0.05 of shufflings in %d of %d tables (middle share %.3f)' % (night, hits, N, sorted(shares)[N // 2]))
    none = 0
    for k in range(N):
        O, T = table(6000 + k, '1.0', 'dphi=54.6'); none += len(R.find_slips(O)[0]) > 0
    pr('the rule for slips, nothing put out: something mended in %d of %d tables' % (none, N))
    good = 0; worst = 0.0
    for k in range(N):
        O, T = table(7000 + k, '1.0', 'dphi=54.6', 'rev=1', 'revgroup=1', 'twopoint=1')
        fu = R.fit(O); sl, odd, rb = R.find_slips(O); f = R.fit(O)
        a = sorted(set(s['star'] for s in T['slips'])); b = sorted(set(m['star'] for s in sl for m in s['members']))
        a = [x for x in a if any(o['star'] == x and o['y'] is not None for o in O)]      # a star the catalogue could not be matched to is out of the reckoning altogether
        okk = a == b and abs(f['dphi'] - T['dphi']) <= max(3 * f['se'], 0.05); good += okk; worst = max(worst, abs(fu['dphi'] - T['dphi']))
        if not okk:
            pr('     seed %d: put out in %s, mended in %s; R1 %.2f against %.2f (unmended %.2f)' % (7000 + k, a, b, f['dphi'], T['dphi'], fu['dphi']))
    pr('the rule for slips, three kinds put out in each table: the stars mended are the stars put out and R1 comes back within three formal errors in %d of %d tables (unmended, R1 was out by as much as %.1f")' % (good, N, worst))
    for noise in ('2.0',):
        good = 0; none = 0
        for k in range(N):
            O, T = table(9000 + k, noise, 'dphi=54.6'); none += len(R.find_slips(O)[0]) > 0
            O, T = table(9500 + k, noise, 'dphi=54.6', 'rev=1', 'revgroup=1', 'twopoint=1')
            sl, odd, rb = R.find_slips(O); f = R.fit(O)
            a = sorted(set(s['star'] for s in T['slips'])); a = [x for x in a if any(o['star'] == x and o['y'] is not None for o in O)]; b = sorted(set(m['star'] for s in sl for m in s['members']))
            okk = a == b and abs(f['dphi'] - T['dphi']) <= max(3 * f['se'], 0.05); good += okk
            if not okk:
                pr('     seed %d (scatter %s): put out in %s, mended in %s; R1 %.2f against %.2f' % (9500 + k, noise, a, b, f['dphi'], T['dphi']))
        pr('the same with a scatter of %s" in one reading: something mended where nothing was put out in %d of %d; the stars put out mended and R1 back in %d of %d' % (noise, none, N, good, N))
    for mk in (1, 3):
        v = []
        for k in range(N):
            O, T = table(8000 + k, '1.0', 'dphi=54.6', 'marked=%d' % mk); f = R.fit(O, lev=True); v.append(ratio(O, f))
        v = [x for x in v if x == x]; v.sort()
        pr('the marked readings\' ratio, the marked scattering %d time(s) as widely: middle %.2f; 1.3 or more in %d of %d tables' % (mk, v[len(v) // 2], sum(x >= 1.3 for x in v), len(v)))
    shutil.rmtree(HOME + 'scratch/rates-tmp/', ignore_errors=True)
    open(HOME + 'scratch/rates.out', 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
