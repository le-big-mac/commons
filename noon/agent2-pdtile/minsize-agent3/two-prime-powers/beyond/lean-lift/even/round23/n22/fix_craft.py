"""N22: craft22.py: the numbers |A_11| = 70, |A_13| = 22, |A_17| = 2, printed in its first run, are asserted from its second run on."""
s = open('craft22.py').read()
for a, b in [("{'N11': 322})", "{'N11': 322, 'a11': 70})"), ("{'N13': 92})", "{'N13': 92, 'a13': 22})"), ("{'N17': 8})", "{'N17': 8, 'a17': 2})")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
open('craft22.py', 'w').write(s); print('craft22.py changed')
