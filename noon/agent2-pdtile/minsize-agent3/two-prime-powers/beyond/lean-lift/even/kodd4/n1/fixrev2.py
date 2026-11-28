s = open('revise.py').read()
a = '("Referee\'s change 1" to "Referee\'s change 7")'
b = '(\\"Referee\'s change 1\\" to \\"Referee\'s change 7\\")'
assert s.count(a) == 1
s = s.replace(a, b)
s = s.replace("`fixrev.py` (three corrections of wording in `revise.py`);", "`fixrev.py`, `fixrev2.py` (corrections of wording in `revise.py`);")
s = s.replace("`quotechk.py`, `fixrev.py`, `revise.py`)", "`quotechk.py`, `fixrev.py`, `fixrev2.py`, `revise.py`)")
open('revise.py', 'w').write(s)
print("revise.py corrected again")
