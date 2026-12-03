# edit8.py : the tests before "what the table shows" (the order that the brief lists); other small corrections
import re
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
a = s.index('## 4. What the table shows, and what it does not')
b = s.index('## 5. The tests')
c = s.index('## 6. What is taken from which text')
shows, tests = s[a:b], s[b:c]
head, tail = s[:a], s[c:]
occ = [(m.start(), s[max(0, m.start() - 45):m.end() + 25].replace('\n', ' ')) for m in re.finditer(r'part [45]', s)]
for o in occ:
    print(o)
# every "part 4" of mine means "what the table shows" and every "part 5" of mine means "the tests", except J's part 5
J5 = "the line for the table's author, part 5 items 1 and 2"
assert s.count(J5) == 1


def swap(t):
    t = t.replace(J5, '@@KEEP@@')
    t = t.replace('part 4', 'part @@four@@').replace('part 5', 'part 4').replace('part @@four@@', 'part 5')
    return t.replace('@@KEEP@@', J5)


shows = swap(shows).replace('## 4. What the table shows, and what it does not', '## 5. What the table shows, and what it does not')
tests = swap(tests).replace('## 5. The tests', '## 4. The tests')
s = swap(head) + tests + shows + swap(tail)
reps = [
 ('All by `table26.py` (output `table26.out`), `ucalc26.py` (`ucalc26.out`) and `more26.py` (`more26.out`);',
  'All by `table26.py` (output `table26.out`), `ucalc26.py` (`ucalc26.out`), `more26.py` (`more26.out`) and `cmpr26.py` (`cmpr26.out`);'),
 ('Tests 1 to 3 and the checks against R\'s rule D numbers are what stands against that.',
  'Tests 1 to 3, test 7 and the checks against R\'s rule D numbers are what stands against that.'),
 ('which are themselves given Theorem V (a) of the limit texts, which neither J nor I checked;',
  'which are themselves given Theorem V (a) of the combination text of kpairs, which neither J nor I checked;'),
 ('of its folder the parts of `rulesrun9.py` that set its inputs and the lines of `run-best-200.out` for 25 to 42 (to find the reasons of the differences; no line of its program is in mine).',
  'of its folder the parts of `rulesrun9.py` that set its inputs and the lines of `run-best-200.out` for 25 to 42 (to find the reasons of the differences; my search for "NP" in that program also showed me its lines for t, u, PP, (R5) and (R6); that was after my two functions were written, and no line of its program is in mine).'),
 ('`tables24.py`, R\'s programs, Theorem V and everything under it, N1.', '`tables24.py`, R\'s other programs, Theorem V and everything under it, N1.'),
 ('they define functions and four lists of numbers and write nothing.', 'they define functions and lists of numbers and write nothing (no line longer than my screen\'s cut).'),
 ('(`edit1.py` to `edit7.py`)', '(`edit1.py` to `edit8.py`)'),
]
for x, y in reps:
    assert s.count(x) == 1, x[:60]
    s = s.replace(x, y)
open(p, 'w', encoding='utf-8').write(s)
print('after:')
for m in re.finditer(r'part [45]', s):
    print('  ', s[max(0, m.start() - 45):m.end() + 25].replace('\n', ' '))
