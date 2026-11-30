p = 'part3.md'; s = open(p).read()
old = "III \\\\ F_0 counted over all 2^20 signings"; assert old in s; s = s.replace(old, "III \\ F_0 counted over all 2^20 signings")
old = "`test_n20.py`, `test_rows20.py`, `test_pairs20.py`, `test_small20.py`; `mix20.py` (the search)."
new = "`test_n20.py`, `test_rows20.py`, `test_pairs20.py`, `test_l1715.py`, `test_small20.py`, `built1152.py`; `mix20.py` (the search)."
assert old in s; s = s.replace(old, new); open(p, 'w').write(s)
p = 'part6.md'; s = open(p).read()
old = "the bound 2178 would survive 2178 − 1024 − 120 = 1034 at the prime 7."
new = "the bound 2178 would survive any number up to 2178 − 1024 − 120 = 1034 at the prime 7."
assert old in s; open(p, 'w').write(s.replace(old, new)); print('three small fixes')
