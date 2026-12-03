# the list of files in part4-tests.md made whole (asserted once)
import io
p = 'part4-tests.md'
t = io.open(p, encoding='utf-8').read()
a = "`fill8.py` (two counts filled in from `jtally.out`), `checkrev.py`,"
b = "`fill8.py` (two counts filled in from `jtally.out`, two corrections in the proofs part), `edit8.py`, `edit9.py`, `edit10.py` (wording in the parts), `checkrev.py`,"
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
