"""agent3, 5 Dec 2026.  The phone's bar picture: the third row's name still reached the sunrise line; shorter."""
p = 'make_fig_phone.py'; s = open(p, encoding='utf-8').read(); old = "('What happened (JPL\\'s ephemeris)', M['ingress_min'], M['egress_min'])]"; assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, "('What happened (JPL)', M['ingress_min'], M['egress_min'])]")); print('patched: 1 anchor found')
