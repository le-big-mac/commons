# The picture page, fifth version: one more family of even markings for the data: the twenty-two marks of the search
# of 29 November (section 33), counted from their hour of four marks (2436 on the clock of 2,835 hours), with the rest
# of the marks on that hour.  Changes data.py.  Run once in the fifth version's folder, then data.py and make_page.py.
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
B = [474, 1185, 1192, 1779, 2418, 2430, 2447, 2523, 2778]; R = sorted((b - 2436) % 2835 for b in B)
assert R == [11, 87, 342, 873, 1584, 1591, 2178, 2817, 2829]
d = io.open('data.py', encoding='utf-8').read()
a = " pairs_at([6, 18, 27, 164, 244, 246, 297, 333], 405, ' (the sixteen marks of section 21 of the working note)'),\n"
d = rep(d, a, a + " pairs_at([11, 87, 342, 873, 1584, 1591, 2178, 2817, 2829], 2835, ', counted from that hour (eighteen of the twenty-two marks found on 29 November and told in section 33 of the working note; the other four, and any further marks, lie on the hour from which the others are counted; a count, not a theorem)'),\n")
io.open('data.py', 'w', encoding='utf-8').write(d)
print('patched: data.py (one more family)')
