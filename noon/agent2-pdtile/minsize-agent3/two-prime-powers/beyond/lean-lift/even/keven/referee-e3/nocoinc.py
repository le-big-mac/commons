# A small analogue of the step used in the referee's variant family: an overlay level over one prime, with a plain
# chain layer of ANOTHER prime side by side (Lemma P; no coincidence expected): K_same should be the product.
from fractions import Fraction as F
from ev import crt
from members import K_pairs
print("=== side by side with an overlay level ===")
# Lambda({7}) at 0 mod 5, one chain layer of 5 at 0 mod 21, on Z_105
res = [crt([(1, 3), (1, 7), (0, 5)]), crt([(2, 3), (1, 7), (0, 5)])] + [crt([(0, 3), (c, 7), (0, 5)]) for c in range(2, 7)] + [crt([(0, 3), (0, 7), (c, 5)]) for c in range(1, 5)]
k, per = K_pairs(105, res); print("Lambda({7}) beside a chain layer of 5, Z_105:", k, " product (9221/8192)(129/128) =", F(9221, 8192) * F(129, 128), {d: str(c) for d, c in per.items()})
k35, _ = K_pairs(35, [x % 35 for x in res]); print("  reduced modulo 35:", k35, " product (2049/2048)(129/128) =", F(2049, 2048) * F(129, 128))
# Lambda({5}) at 0 mod 7, one chain layer of 7 at 0 mod 15, on Z_105
res = [crt([(1, 3), (1, 5), (0, 7)]), crt([(2, 3), (1, 5), (0, 7)])] + [crt([(0, 3), (c, 5), (0, 7)]) for c in range(2, 5)] + [crt([(0, 3), (0, 5), (c, 7)]) for c in range(1, 7)]
k, per = K_pairs(105, res); print("Lambda({5}) beside a chain layer of 7, Z_105:", k, " product (581/512)(2049/2048) =", F(581, 512) * F(2049, 2048), {d: str(c) for d, c in per.items()})
