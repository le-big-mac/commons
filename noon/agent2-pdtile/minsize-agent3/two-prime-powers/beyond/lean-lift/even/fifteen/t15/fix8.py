c = open('part-c.md').read()
old = "(2) A listing of my processes, made to see which runs were left, also showed command lines of the other role's jobs; I touched nothing of them."
assert c.count(old) == 1
c = c.replace(old, old + " (3) One shell command of mine, after the three last runs had ended, held a left-over loop with three bare calls of the Python interpreter (`python3 -c \"print(1)\"`), not through the cap script; they computed nothing and ran one after the other, with no other Python process of mine running.")
old = "`fix3.py`, `fix4.py`, `fix5.py`, `fix6.py` (changes"
assert c.count(old) == 1
c = c.replace(old, "`fix3.py` to `fix8.py` (changes")
open('part-c.md', 'w').write(c)
print('ok')
