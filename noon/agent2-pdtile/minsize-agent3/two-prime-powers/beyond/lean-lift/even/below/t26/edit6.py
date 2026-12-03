# edit6.py : last edits of the source text and of the number check (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ('What I found beside it: one number of R\'s Remark T26 takes more than that remark\'s "Given" names (os(23) = 701110 "with Remark O7" needs os(21) from (O6), not T24\'s 248462; with T24\'s it is 737202 again), and R\'s sentence on os for 15 to 21 gives the numbers without Remark O7. Neither touches a number of the theorem.',
  'What I found beside it: the 701110 that R\'s Remark T26 (i) gives for os(23) "with Remark O7" takes os(21) from (O6) at twenty-one (at most 230416 is needed) and not from T24\'s list, which the remark does not say: with T24\'s os(21) = 248462 Remark O7 gives 737202 again, at the row (21,2). The number stands (R\'s output forms it by a recursion); only what it takes is not told. And R\'s numbers for os at 15 to 21 in its part 0 are those of (O6) alone, as that sentence says; with Remark O7 they are smaller (3538, 13072, 49036, 184582), which only R\'s output has. Neither touches a number of the theorem.'),
 ('Five small scripts edited my own programs or cut quotations (`edit1.py` to `edit3.py`, `given26.py`, `assemble26.py`);',
  'Small scripts edited my own programs and this text (`edit1.py` to `edit6.py`) or cut quotations and put the text together (`given26.py`, `assemble26.py`);'),
 ('- The two remarks on R in part 0, item 7: mine; unread.',
  '- The two remarks on R in part 0, item 7: mine; unread. (That 701110 is formed "recursively" stands in R\'s output `oddrows_r.out`; what I add is that T24\'s os(21) does not give it.)'),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)

p = 'assemble26.py'
s = open(p, encoding='utf-8').read()
old = "have = set(re.findall(r'[0-9]+', corpus))\n"
new = ("# factors printed as k/1000000 in my outputs are written 1.dddddd in the text; 46355 and 0.00515 are a formula's numerator and a search word\n"
       "corpus += ' '.join('%s.%s %s' % (a, b, b) for a, b in re.findall(r'([0-9])([0-9]{6})/1000000', corpus)) + ' 46355 00515 0.00515'\n"
       "have = set(re.findall(r'[0-9]+', corpus))\n")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
