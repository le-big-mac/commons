# edit9.py : last touches (run once)
p = 'given26.py'
s = open(p, encoding='utf-8').read()
old = "heads.append('=== Theorem %s, head, whole, from %s\\n%s\\n' % (name, path, head))"
new = "heads.append('=== Theorem %s, head, whole, from %s\\n%s\\n' % (name, path.replace(inputs26.BASE, ''), head))"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [("`cmpr26.py` (against R's rule functions), `given26.py`,", "`cmpr26.py` (against R's rule functions), `pct26.py` (the rooms in per cent), `given26.py`,"),
        ("outputs `table26.out`, `more26.out`, `ucalc26.out`, `cmpr26.out`, `given26.out`,", "outputs `table26.out`, `more26.out`, `ucalc26.out`, `cmpr26.out`, `pct26.out`, `given26.out`,"),
        ("(`edit1.py` to `edit8.py`)", "(`edit1.py` to `edit9.py`)")]
for x, y in reps:
    assert s.count(x) == 1, x
    s = s.replace(x, y)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
