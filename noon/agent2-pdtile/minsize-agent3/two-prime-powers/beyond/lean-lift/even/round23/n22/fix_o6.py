s = open('testo6.py').read()
a = "    if MODE != 'free': assert res['a'] == res['pure7'], (B, res, s)\n"
b = "    alpha = n % 11 == 0 and n % 121 != 0 and tuple(sorted(Counter(x % 11 for x in B).values())) == (2,) * 11      # (2^11) by chance\n    if MODE != 'free' and not alpha: assert res['a'] == res['pure7'], (B, res, s)\n"
assert s.count(a) == 1; open('testo6.py', 'w').write(s.replace(a, b)); print('testo6.py: the equality is not asserted when 11 is (2^11) by chance')
