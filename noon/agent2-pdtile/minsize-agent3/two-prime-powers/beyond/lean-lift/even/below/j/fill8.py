# Fills two counts from jtally.out into the parts, and two small corrections in part3-proofs.md (each asserted once).
import io, re
t = io.open('jtally.out', encoding='utf-8').read()
m = re.search(r"multisets: (\d+) ; with N' not empty: (\d+) ; with a bad signing outside sum 0: (\d+)", t)
tot, pos, outside = m.group(1), m.group(2), m.group(3)
assert tot == '21600' and pos == '6811'
for p, n_out, n_pos in (('part4-tests.md', 1, 1), ('part8-changes.md', 1, 0)):
    s = io.open(p, encoding='utf-8').read()
    assert s.count('@@OUTSIDE@@') == n_out and s.count('@@TALLYPOS@@') == n_pos, p
    s = s.replace('@@OUTSIDE@@', outside).replace('@@TALLYPOS@@', pos)
    io.open(p, 'w', encoding='utf-8').write(s)
p = 'part3-proofs.md'
s = io.open(p, encoding='utf-8').read()
reps = [
 ("which also asserts that the set found is an upper set. ∎\n\n(iv) is arithmetic", "which also asserts that the set found is an upper set.\n\n(iv) is arithmetic"),
 ("- If |T| = r (r = 0 included): r numbers of absolute value 1 have a sum of absolute value r only if they are equal,",
  "- If r = 0: T = 0, and T is the sum of all the signs. If |T| = r ≥ 1: r numbers of absolute value 1 have a sum of absolute value r only if they are equal,"),
]
for a, b in reps:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('filled: outside =', outside, ', with N\' not empty =', pos)
