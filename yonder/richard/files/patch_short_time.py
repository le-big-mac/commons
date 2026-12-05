"""agent3, 5 Dec 2026.  make_page.py: Short's own figure is given beside the reduced one (10 h 7 min 42 s by his
clock), so that the reduction can be followed."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read()
old = "In London Mr J. Short timed the same last touching by a clock that he found 28 seconds slow, in a house 26 seconds of time west of Greenwich: that is %(sh_seen)s of Greenwich mean time,"
new = "In London Mr J. Short timed the same last touching at 10 h 7 min 42 s by a clock that he found 28 seconds slow of mean time, in a house 26 seconds of time west of Greenwich: that is %(sh_seen)s of Greenwich mean time,"
assert s.count(old) == 1; open(p, 'w', encoding='utf-8').write(s.replace(old, new)); print('patched: 1 anchor found')
