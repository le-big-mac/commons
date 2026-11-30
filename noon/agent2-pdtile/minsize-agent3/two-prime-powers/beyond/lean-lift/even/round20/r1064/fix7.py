s = open('part7.md').read()
old = "(1) Three processes of mine ran at once several times, each time for about a second: short runs (`t_s.py named`, `fix1.py`, the first run of `an.py` beside nothing, then one-second runs) started while two long runs were going; the brief allows two."
new = "(1) Twice a third process of mine ran for about a second beside two long runs (the first run of `t_s.py named`, and the text edit `fix1.py`); the brief allows two."
assert s.count(old) == 1; open('part7.md', 'w').write(s.replace(old, new)); print('fixed')
