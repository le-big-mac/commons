# appends the second list (part8-add.md) to part8-changes.md, once
import io
a = io.open('part8-add.md', encoding='utf-8').read()
p = 'part8-changes.md'
t = io.open(p, encoding='utf-8').read()
assert 'After the second looks: every numbered change' not in t
io.open(p, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + a)
print('appended')
