# one wording correction in part2-statements.md (asserted to match once)
import io
p = 'part2-statements.md'
t = io.open(p, encoding='utf-8').read()
a = "the planner's number needs s = 0.009270181 (0.009270181·3/8 = 0.003476317875), and that s stands"
b = "the planner's number follows with s = 0.009270181 (0.009270181·3/8 = 0.003476317875), and that s stands"
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
