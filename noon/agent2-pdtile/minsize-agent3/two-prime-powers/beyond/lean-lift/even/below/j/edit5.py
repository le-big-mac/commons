# one addition to part7-sure.md (asserted to match once)
import io
p = 'part7-sure.md'
t = io.open(p, encoding='utf-8').read()
a = 'and where a quotation has "…" the program looked up the pieces.'
b = a + ' The same program lists every number of this text that has a decimal point or four digits with the output files that hold it; seven are in no output and are a line of arithmetic each: 0.0028971875 = 0.009271·5/16, 1.182174603146 = 1 + 0.182174603146, 1182175 (the constant of (E)), 26904 = 21600 + 5304, 23.14 = 0.89·26, and the round numbers 0.157 (above 0.156250) and 0.8897002 (above λ).'
assert t.count(a) == 1
io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))
print('done')
