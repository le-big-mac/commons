# last_r.py: two clauses made exact after the second reading in place; the file list
s = open('last_r.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("the definition of PP and the proof were right", "the definition of PP and the proof of (R3) were right")
rep("""The wording of the required changes is the referees' where part 9 says "in its words".""",
    """The wording of the required changes is the referees' where the text says "in its words" and the second list of part 9 "word for word".""")
rep("`fix_last.py`, `fix_last2.py`, which changed it", "`fix_last.py`, `fix_last2.py`, `fix_last3.py`, which changed it")
open('last_r.py', 'w', encoding='utf-8').write(s)
print('ok')
