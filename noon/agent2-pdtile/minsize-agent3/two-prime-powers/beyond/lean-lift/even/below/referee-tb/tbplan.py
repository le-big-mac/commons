# tbplan.py : with NP(m) = floor(0.0046355 * 2^m) + 1 for m = 26..38 (the plan's, as the text tells it): how much higher is X(m)?
import tbrules as R
import tbrun as V
T, _ = V.base(); res = V.recursion(T); X0 = [res[m]['X'] for m in range(26, 39, 2)]
T, _ = V.base()
for m in range(26, 40, 2):
    T.NP[m] = (46355 * 2 ** m) // 10 ** 7 + 1
print('NP:', [T.NP[m] for m in range(26, 40, 2)], 'above J by', [T.NP[m] - R.jnp(m) for m in range(26, 40, 2)])
res = V.recursion(T); X = [res[m]['X'] for m in range(26, 39, 2)]
print('X higher by:', [a - b for a, b in zip(X, X0)], 'all close:', all(x * x * m < 4 ** m for x, m in zip(X, range(26, 39, 2))))
