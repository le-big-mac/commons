# rev3.py -- a count typed from memory is taken out of part 12.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
old = "every run holds with the referee's shares; five runs of mine are added and named as mine."
new = "every run holds with the referee's shares; runs of mine are added and named as mine where they stand."
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('done')
