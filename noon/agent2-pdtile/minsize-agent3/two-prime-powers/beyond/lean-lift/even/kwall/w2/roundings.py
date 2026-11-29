"""After the referee's report: the hypothetical sums of statement 8 to seven places, from the exact fractions of sums_w2.py."""
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    from sums_w2 import *
w15 = Fr(2053, 524288)
h1 = U2 - w15 + Fr(257, 131072); h2 = h1 - many + many_s; h3 = U2 - many + many_s; hb = U2 - w15 + Fr(3073, 1048576)
for lab, x in (("(h1)", h1), ("(h1) and (h3)", h2), ("(h3)", h3), ("(beta) lowered to 3073/1048576", hb), ("U_2", U2), ("U_2 with Proposition 4", U2 - Fr(5, 524288)), ("U_2 - U_1*", U2 - U1)):
    print(f"{lab}: {float(x):.9f}   rounded up to six places: {up(x)}   rounded down: {int(float(x) * 10**6) / 10**6}")
