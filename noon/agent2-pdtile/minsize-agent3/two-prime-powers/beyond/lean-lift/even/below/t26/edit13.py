# edit13.py : two last touches of the source text (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ("All by `table26.py` (output `table26.out`), `ucalc26.py` (`ucalc26.out`), `more26.py` (`more26.out`) and `cmpr26.py` (`cmpr26.out`);",
  "All by `table26.py` (output `table26.out`), `ucalc26.py` (`ucalc26.out`), `more26.py` (`more26.out`), `cmpr26.py` (`cmpr26.out`) and, after the reports, `formc26.py` (`formc26.out`);"),
 ("`edit10.py` to `edit12.py` (the pieces and scripts of the revision)", "`edit10.py` to `edit13.py` (the pieces and scripts of the revision)"),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
