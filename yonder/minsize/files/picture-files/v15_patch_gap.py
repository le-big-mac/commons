# The picture page, fifteenth version: the sentence on what is left of the gap, with the numbers of data.json for the
# odd numbers of marks too.  Run once, after data.py.
import io, json
D = {r['m']: r for r in json.load(open('data.json'))['rows']}
assert '%.4f' % D[26]['example_scaled'] == '0.9366' and '%.4f' % D[1000]['example_scaled'] == '0.9393' and '%.4f' % D[25]['example_scaled'] == '0.5402' and '%.4f' % D[999]['example_scaled'] == '0.5276'
assert all(r['example_scaled'] <= r['ceiling_scaled'] + 1e-12 and r['ceiling_scaled'] < 1 for r in D.values())
p = io.open('make_page.py', encoding='utf-8').read()
a = 'for an odd number, from about 0.53 up to them.</li>'; b = 'for an odd number, from the worst markings found (0.5402 at twenty-five marks, 0.5276 at 999) up to them.</li>'
assert p.count(a) == 1; io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, b)); print('make_page.py: the sentence on the gap has its numbers')
