s = open('result.md').read()
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:60]); s = s.replace(old, new)
rep("(These two I did not evaluate.)", "(The first of these two I did not evaluate: it stands in a file of the referee's folder, which I did not open. The second I did, `after_referee_check2.out`: layers (5, 5); v_15 is new at 15 and ≡ r at 10 of the 2,048 signings, and equal to v_1 at two of them.)")
rep("the 28 elements on Z_45; I did not evaluate its 20 elements on Z_105 nor its 11 elements on Z_15)", "the 28 elements on Z_45; `after_referee_check2.py`: its 11 elements on Z_15; I did not evaluate its 20 elements on Z_105)")
rep("`table_lead.py`, `table-lead.out` (Remark 6a), `after_referee.py` (it made the changes of section 9;", "`after_referee_check2.py`, `after_referee_check2.out` (its 11 elements with odd layers), `table_lead.py`, `table-lead.out` (Remark 6a), `fix_ar.py`, `fix_ar2.py`, `fix_ar3.py` (a digit check of the next program corrected before it ran through; two labels of section 9; three sentences after the last evaluation), `after_referee.py` (it made the changes of section 9;", 2)
open('result.md', 'w').write(s); print('ok', len(s))
