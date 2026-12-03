# one more replacement after the second looks (asserted once): the head of Remark J7 had the loose clause of the first sentence
import io
p = 'part2-statements.md'
t = io.open(p, encoding='utf-8').read()
a = "**Remark J7 (at most three other elements: only the signings of sum 0; referee jb's remark,"
b = "**Remark J7 (at most three other elements: only the signings of sum 0 are bad; referee jb's remark,"
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
p = 'part8-changes.md'
t = io.open(p, encoding='utf-8').read()
a = "Part 7: slip (6); the account of the quotation checks."
b = "Part 7: slip (6); the account of the quotation checks. The head of Remark J7: \"only the signings of sum 0 are bad\" for \"only the signings of sum 0\" (the loose clause of referee ja's change 6 stood there too). Part 4's list of files also names `last2.py`."
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
p = 'part4-tests.md'
t = io.open(p, encoding='utf-8').read()
a = "`last1.py` (the replacements in the parts, each asserted to match once), `checklast.py`,"
b = "`last1.py`, `last2.py`, `append8.py` with `part8-add.md` (the replacements in the parts, each asserted to match once, and the second list of part 8), `checklast.py`,"
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
