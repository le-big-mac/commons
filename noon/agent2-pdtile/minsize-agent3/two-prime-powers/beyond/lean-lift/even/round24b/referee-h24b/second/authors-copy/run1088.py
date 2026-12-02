# Referee h24b: the author's check function (an unchanged copy of h24lib.py, tabh24.py, cnt24copy.py) on my multiset of my1088.py
import sys, io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import h24lib
B = [0, 0, 1, 126, 626, 640, 640, 876, 1126, 1376, 1876, 1885, 1885, 2001, 2251, 2501, 3001, 3130, 3130, 3376, 3770, 3770, 3876, 4126]
try:
    o = h24lib.check(B, 4375)
    print("the author's check passed:", {k: o[k] for k in ("case", "i", "NP", "A", "tpp", "high")})
except AssertionError as e:
    print("the author's check FAILS with:", str(e)[:300])
