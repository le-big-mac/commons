# last correction: the list of the small scripts in part4-tests.md (asserted to match once)
import io
p = 'part4-tests.md'
t = io.open(p, encoding='utf-8').read()
a = "with the small scripts `edit3.py`, `edit4.py` that corrected wording in them"
b = "with the small scripts `edit3.py` to `edit7.py` that corrected wording in them"
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
