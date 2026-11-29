s = open('edit_after_referee.py', encoding='utf-8').read()
old = "`fix_tbl.py`, `fix2.py`, `fix3.py` are corrections of that program made before its last run);"
new = "`fix_tbl.py`, `fix2.py`, `fix3.py`, `fix4.py` are corrections of that program made before its last run; `check_changes.py` with its output checks the old and new wordings of §8, the statements' numbers and the quotations of the report);"
assert s.count(old) == 1
open('edit_after_referee.py', 'w', encoding='utf-8').write(s.replace(old, new)); print("fixed")
