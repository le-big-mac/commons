# rev4.py -- two wordings after the read in place.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("(the 2480 are the rows (a, c, 1) with a, c odd of test 4's odd sizes; by the report",
 "(the 2480 are the rows (a, c, 1) with a, c odd, of the odd sizes; by the report"),
("referee ta's \"directly\" would leave unsaid that Theorem V is not under sa.",
 "referee ta's \"directly\" would leave unsaid that sa does not use Theorem V."),
]
for old, new in E:
    assert s.count(old) == 1, old[:60]
for old, new in E:
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('done')
