"""agent3, 5 Dec 2026.  conjunction.py: the elongation six hours before conjunction is Mercury's longitude less the
Sun's (Mercury, going backward, stands east of the Sun before conjunction); it was written with the sign turned."""
p = 'conjunction.py'; s = open(p, encoding='utf-8').read()
old = "el6 = -at(dl, tc - 360.0)"; new = "el6 = at(dl, tc - 360.0)"; assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s); print('patched: 1 anchor found')
