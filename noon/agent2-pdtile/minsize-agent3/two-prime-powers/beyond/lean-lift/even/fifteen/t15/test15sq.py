"""A run of test15.analyse15 on moduli divisible by 121 or 169 (second levels of 11 and 13): usage test15sq.py SEED SECONDS
The family is test15.gen_main (3-split (13,1,1) built in, layouts or trees at the other primes)."""
import sys, time, io, contextlib, json
seed, secs = sys.argv[1], float(sys.argv[2])
sys.argv = ['x', 'main', seed, '0']
with contextlib.redirect_stdout(io.StringIO()): import test15 as T
hist = {}
_mx = T.mx
def mx2(k, v):
    if k in ('max_N11', 'max_N13'): hist[(k, v)] = hist.get((k, v), 0) + 1
    _mx(k, v)
T.mx = mx2
MOD = [12705, 12705, 1815, 2535, 27885, 165165, 195195]
t0 = time.time(); bymod = {}; count = 0
while time.time() - t0 < secs:
    n = T.rng.choice(MOD)
    T.analyse15(T.gen_main(n), n, False)
    count += 1; bymod[n] = bymod.get(n, 0) + 1
T.st.update(mode='sq', seed=int(seed), seconds=round(time.time() - t0, 1), multisets=count, failures=0, by_modulus=bymod, d2=False,
            N11_values={str(v): c for (k, v), c in sorted(hist.items()) if k == 'max_N11'}, N13_values={str(v): c for (k, v), c in sorted(hist.items()) if k == 'max_N13'})
print(json.dumps(T.st, sort_keys=True))
