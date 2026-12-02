def rep(fn, old, new, cnt=1):
    s = open(fn).read(); assert s.count(old) == cnt, (fn, old[:70], s.count(old)); open(fn, 'w').write(s.replace(old, new))
s = open('part0.md').read()
assert s.startswith('# Twenty-two elements: the least divisors of a signing.')
s = "**This is a smaller statement than the full one of my role (U22), proved on paper and tested; the full statement did not close: part 0 says what is done and what is not.**\n\n" + s
open('part0.md', 'w').write(s)
rep('part0.md', 'the "exactly if" of Statement 3 (III); Statement 5). No assertion failed.', 'the "exactly if" of Statement 3 (III); the bound 2 of Statement 3 (V) (c), which is asserted as 4; Statement 5). No assertion failed.')
print('text patched 15')
