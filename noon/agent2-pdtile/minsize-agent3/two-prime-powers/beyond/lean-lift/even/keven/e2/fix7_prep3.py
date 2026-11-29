s = open('fix7.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep('the second text has the statement with a proof, for every prime (next item but one).', 'the second text has the statement with a proof, for every prime (next item).')
rep('(by the referee\'s report; the arithmetic I checked against `table.out`)', '(by the referee\'s report; its arithmetic I checked from the fractions of `table.out`: `check24.py`)')
rep('`below_e2.py` (`below_e2.out`; the check of the decoration of 2.10 through its identity);',
    '`fix7_prep.py`, `fix7_prep2.py`, `fix7_prep3.py` (corrections of wordings inside `fix7.py` before its last run), `below_e2.py` (`below_e2.out`; the check of the decoration of 2.10 through its identity), `check24.py` (`check24.out`; the arithmetic of the referee\'s 2.4 and of its two remarks that are not required: the same numbers);')
rep('Both programs ran through `~/bin/cap2g.sh`, one at a time.', 'All of these ran through `~/bin/cap2g.sh`, one at a time.')
open('fix7.py', 'w', encoding='utf-8').write(s); print("prepared")
