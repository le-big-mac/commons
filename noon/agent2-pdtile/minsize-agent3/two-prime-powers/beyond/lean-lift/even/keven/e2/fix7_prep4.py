s = open('fix7.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep('its programs, which I have not read or run, are in `../referee-e2/`;', 'its programs are in `../referee-e2/`; of them I read only the first lines of `rbelow.py` and its output `rbelow.out`, and ran none;')
rep('`fix7_prep.py`, `fix7_prep2.py`, `fix7_prep3.py` (corrections', '`fix7_prep.py`, `fix7_prep2.py`, `fix7_prep3.py`, `fix7_prep4.py` (corrections')
open('fix7.py', 'w', encoding='utf-8').write(s); print("prepared")
