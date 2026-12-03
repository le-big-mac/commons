# one wording in part2-statements.md (asserted once): the example with four other elements is of ten elements
import io
p = 'part2-statements.md'
t = io.open(p, encoding='utf-8').read()
a = "it has content for 4 or 5 other elements (m = 32, …, 38), where bad signings outside sum 0 occur (six copies of 0 beside 5, 5, 10, 10 on Z_15, ten elements: 282 bad signings where C(10, 5) = 252)."
b = "it has content for 4 or 5 other elements (m = 32, …, 38): with 4 other elements bad signings outside sum 0 occur (already at ten elements: six copies of 0 beside 5, 5, 10, 10 on Z_15 have 282 bad signings where C(10, 5) = 252)."
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
