"""agent3, 5 Dec 2026.  make_page.py: the new moon of 26 October falls at 5:27 (327.4 min), not the 5:28 my
assertion had (typed from a rounded figure)."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); old = "assert (V['s1'], V['s2']) == ('2:46', '5:28')"; assert s.count(old) == 1; open(p, 'w', encoding='utf-8').write(s.replace(old, "assert (V['s1'], V['s2']) == ('2:46', '5:27')")); print('patched: 1 anchor found')
