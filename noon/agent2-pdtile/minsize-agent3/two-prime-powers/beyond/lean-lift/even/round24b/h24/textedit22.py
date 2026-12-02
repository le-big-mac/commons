FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part7.md')
rep("Statement 4b was written after the first runs, and the runs of part 3 (4) are from before it.", "Statement 4b was written after the first runs, and the first five runs of part 3 (4) are from before it.")
rep("`laneA.sh` and `laneB.sh` start the runs of part 3 (2) one after the other; `summary.py`, `assemble.py` and `verify_quotes.py` put the text together and look the quotations up in their sources.",
    "`laneA.sh`, `laneB.sh` and `laneC.sh` start the runs of part 3 (2) one after the other, never more than two processes at a time; `mid.sh`, `post.sh`, `finish.sh`, `mkte10.sh` and `fix19.sh` chain the edits and the last steps; `summary.py`, `assemble.py`, `verify_quotes.py` and `verify_numbers.py` put the text together and look its quotations and its numbers up in their sources.")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 22 made in %d files' % len(FILES))
