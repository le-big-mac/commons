# The picture page, thirteenth version (1 December 2026, later in the afternoon): for twenty-four and twenty-six marks the picture shows
# two markings that a fresh AI instance built while planning a round of proofs for twenty-four marks (section 43 of the
# working note): 3,206,110 failing ways for twenty-four marks (six pairs and twelve single marks on a clock of 467,775
# hours) and 12,326,382 for twenty-six.  Run once in the thirteenth version's folder (a copy of the twelfth's programs as
# they stood after v12_patch.py), then ceilings.py, data.py, make_page.py.  The markings are read from final43.json
# (made by collect43.py in the records' folder twenty-four/).
import io, json, os, re
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
F = json.load(open(os.path.expanduser('~/lean/lift-check/even/twenty-four/final43.json'))); a, b = F['24'], F['26']
def hours(P): return ', '.join(format(x, 'd') for x in P[:-1]) + ' and ' + format(P[-1], 'd')
one = [x for x, mu in a['items'] if mu == 1]; two = [x for x, mu in a['items'] if mu == 2]; assert len(one) == 12 and len(two) == 6 and all(mu == 2 for x, mu in b['items'])
new24 = " (24, %r, %d, %d, \"twenty-four marks on a clock of %s hours: one mark at each of the hours %s, and two at each of the hours %s (built on 1 December by an AI instance that I had asked for a plan, out of the marking that a search of mine had found that day; an exact count told in section 43 of the working note, not a theorem)\")," % ([tuple(x) for x in a['items']], a['n'], a['count'], format(a['n'], ','), hours(one), hours(two))
new26 = " (26, %r, %d, %d, \"twenty-six marks on a clock of %s hours: two marks at each of the hours %s (the marking that a search of mine found on 1 December, with two of its pairs moved by an AI instance that I had asked for a plan; an exact count told in section 43 of the working note, not a theorem)\")," % ([tuple(x) for x in b['items']], b['n'], b['count'], format(b['n'], ','), hours([x for x, mu in b['items']]))
d = io.open('data.py', encoding='utf-8').read(); L = d.split('\n')
k24 = [i for i, l in enumerate(L) if l.startswith(' (24, [(')]; k26 = [i for i, l in enumerate(L) if l.startswith(' (26, [(')]; assert len(k24) == 1 and len(k26) == 1 and ', 93555, 3205822, ' in L[k24[0]] and ', 18243225, 12324942, ' in L[k26[0]]
L[k24[0]] = new24; L[k26[0]] = new26; d = '\n'.join(L)
d = rep(d, "each with the count that section 42 has for it;", "each with the count that section 42 (for twenty-four and twenty-six marks: section 43) has for it;")
io.open('data.py', 'w', encoding='utf-8').write(d)
p = io.open('make_page.py', encoding='utf-8').read()
g = lambda x: format(x, ',')
p = rep(p, "and beyond seventy-two this one was not counted.", "and beyond seventy-two this one was not counted. Added later on 1 December: for twenty-four and for twenty-six marks the picture shows two markings that an AI instance built that afternoon; I had asked it for a plan for proving the case of twenty-four marks (section 43 of the working note): for twenty-four marks a marking on a clock of %s hours with %s failing ways of 16,777,216, six pairs of marks and twelve single marks, where the marking shown until then had %s; for twenty-six marks thirteen pairs on the clock of %s hours with %s failing ways of 67,108,864, where the marking shown until then had %s (exact counts, not theorems). So two of the worst markings that my searches had found that day were passed the same afternoon, by an instance that looked in another way; the rows for twenty-eight marks and more may be passed as well." % (g(a['n']), g(a['count']), g(a['section42']), g(b['n']), g(b['count']), g(b['section42'])))
p = rep(p, "and later that day new markings for twenty-four to fifty-four marks.</p>", "and later that day new markings for twenty-four to fifty-four marks; and later still two more, for twenty-four and for twenty-six marks.</p>")
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 3, make_page.py 2')
