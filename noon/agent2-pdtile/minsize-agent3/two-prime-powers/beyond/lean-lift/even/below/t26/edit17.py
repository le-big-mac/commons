# edit17.py : three more sentences that told the state before the second looks (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ("### Remarks added after the reports (each read by nobody but the referee named and me, or by nobody)",
  "### Remarks added after the reports (each as its head says: so as at the second looks, at which both referees formed again the numbers of the remarks on (I) and referee tb read Remark R5 line by line; the lines marked \"added after the second looks\" are read by nobody)"),
 ("statement (I) is formed by my program and by referee tb's, with the same numbers",
  "statement (I) is formed by my program and by referee tb's (and since, at its second look, by referee ta's), with the same numbers"),
 ("Each offered wording was looked up at its source before it was taken. Everything named here as made or added has been read by nobody.",
  "Each offered wording was looked up at its source before it was taken. Everything named here as made or added had been read by nobody when this list was written; the two second looks have read it since (part 0)."),
 ("After the second looks: `formd26.py` with `formd26.out`", "After the second looks: `formd26.py` with `formd26.out` (@@NRES_D@@ lines \"RESULT\", none \"FAILS\")"),
 ("`gen-trace.md` (those eight lines as cut), `edit16.py`,", "`gen-trace.md` (those eight lines as cut), `edit16.py`, `edit17.py`,"),
]
missing = [a[:70] for a, b in reps if s.count(a) != 1]
assert not missing, missing
for a, b in reps:
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
a = open('asmadd26.py', encoding='utf-8').read()
old = "    G['GEN_TRACE'] = text(os.path.join(HERE, 'gen-trace.md'))\n"
new = old + "    G['NRES_D'] = str(sum(1 for l in text(os.path.join(HERE, 'formd26.out')).split('\\n') if l.startswith('RESULT')))\n"
assert a.count(old) == 1
open('asmadd26.py', 'w', encoding='utf-8').write(a.replace(old, new))
print('edited')
