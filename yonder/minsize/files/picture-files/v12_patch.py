# The picture page, twelfth version (1 December 2026): for twenty-four to thirty-two marks the worst markings found are new
# ones, pairs of marks from searches that hold the shape of the worst markings for twenty and twenty-two (section 42 of
# the working note); they are counted by exactmulti.py, an exact count for hours with their numbers of marks (with exactn.py, the counter of the
# reader of section 37's numbers, beside it).  Run once in the twelfth version's folder (a copy of the eleventh's
# programs as they stood after v11_patch.py), then ceilings.py, data.py, make_page.py.  The multisets are read from
# final24.json (made by collect_final.py in the records' folder twenty-four/) and written into data.py as they are.
import io, json, os
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70]); return s.replace(a, b)
F = json.load(open(os.path.expanduser('~/lean/lift-check/even/twenty-four/final24.json'))); SIZES = [24, 26, 28, 30, 32] + list(range(34, 56, 2)); assert sorted(int(k) for k in F) == SIZES
W = {24: 'twenty-four', 26: 'twenty-six', 28: 'twenty-eight', 30: 'thirty', 32: 'thirty-two'}
for _m in range(34, 56, 2): W[_m] = str(_m)
def hours(P): return ', '.join(format(x, 'd') for x in P[:-1]) + ' and ' + format(P[-1], 'd')
lines = []
for m in SIZES:
    r = F[str(m)]; P = r['pairs']; how = ("found on 1 December by a search of mine that held the shape of the worst markings for twenty and twenty-two marks" if m == 24 else "found on 1 December by a search of mine that held the classes for the powers of 3")
    if m >= 34:
        x, mu = r['heavy']; Q = sorted(set(P)); assert mu == m - 30 and sorted(set(F['32']['pairs'])) == Q and x in Q
        items = [(b, 2) for b in Q if b != x] + [(x, mu)]
        lines.append(" (%d, %r, %d, %d, \"%s marks on a clock of %s hours: the thirty-two marks of the row for thirty-two marks, with %d marks at the hour %d where they have two (an exact count told in section 42 of the working note, not a theorem; the hour is the best of the sixteen for thirty-four marks, and no other search was made for this number of marks)\")," % (m, items, r['n'], r['count'], W[m], format(r['n'], ','), mu, x)); continue
    lines.append(" (%d, %r, %d, %d, \"%s marks on a clock of %s hours: two marks at each of the hours %s (%s; an exact count told in section 42 of the working note, not a theorem)\")," % (m, [(b, 2) for b in P], r['n'], r['count'], W[m], format(r['n'], ','), hours(P), how))
d = io.open('data.py', encoding='utf-8').read()
d = rep(d, "wh = {}\n", "# twenty-four to fifty-four marks: markings given whole as (hour, number of marks there), each with the count that section 42 has for it; the count is made again here, exactly, by exactmulti.py\nWHOLEPAIRS = [   # (marks, the hours with their numbers of marks, the clock, the count told in section 42, the description)\n" + '\n'.join(lines) + "\n]\nfrom exactmulti import count_multi\nwhp = {}\nfor m, P, L, told, text in WHOLEPAIRS:\n    assert sum(mu for b, mu in P) == m; c, first = count_multi(P, L); assert c == told, (m, c, told)\n    whp[m] = (F(c, 2 ** m), None, text)\nwh = {}\n")
d = rep(d, "        if m in wh: cands.append(wh[m])\n", "        if m in wh: cands.append(wh[m])\n        if m in whp: cands.append(whp[m])\n")
io.open('data.py', 'w', encoding='utf-8').write(d)
p = io.open('make_page.py', encoding='utf-8').read()
p = rep(p, "which the rows from twenty-six marks on use", "which the rows from fifty-six marks on use (the rows from twenty-six to fifty-four marks used them until 1 December)")
p = rep(p, "For ten to twenty-four marks the worst markings found are not laid out by this rule", "For ten to thirty-two marks (until 1 December: to twenty-four) the worst markings found are not laid out by this rule")
c = {m: format(F[str(m)]['count'], ',') for m in SIZES}; n = {m: format(F[str(m)]['n'], ',') for m in SIZES}
clocks = sorted(set(F[str(m)]['n'] for m in (26, 28, 30, 32)))
new = (" Added on 1 December: for twenty-four to thirty-two marks the picture shows other markings now, all of them pairs of marks, found by searches of mine that hold the shape of the worst markings for twenty and twenty-two (section 42 of the working note): "
       "for twenty-four marks twelve pairs on a clock of %s hours with %s failing ways of 16,777,216, where the marking shown until then had 3,204,966; for twenty-six, twenty-eight, thirty and thirty-two marks pairs on clocks of %s hours with %s, %s, %s and %s failing ways, where the rows had one hour marked several times and the twenty-four marks of section 21 (exact counts, not theorems: nothing says that any of these is the worst marking for its number of marks). "
       "For thirty-four to fifty-four marks the picture shows the new marking for thirty-two marks with more marks on one of its hours (four marks there for thirty-four, twenty-four for fifty-four), which fails more often than the rows had; the hour is the best of the sixteen for thirty-four marks, and no other search was made for these numbers of marks. From fifty-six marks on the rows are as they were: at fifty-six, fifty-eight, sixty, sixty-four and seventy-two marks the old markings fail more often than this one, and beyond seventy-two this one was not counted."
       % (n[24], c[24], ' and '.join(format(x, ',') for x in clocks) if len(clocks) <= 2 else ', '.join(format(x, ',') for x in clocks[:-1]) + ' and ' + format(clocks[-1], ','), c[26], c[28], c[30], c[32]))
a = "The marking for twenty-four marks is as it was. The test with more marks on one hour (<a href=\"picture-files/family_test.py\">family_test.py</a>) was not made for the new marking."
if p.count(a) != 1: a = "The marking for twenty-four marks is as it was. The test with more marks on one hour (family_test.py) was not made for the new marking."
p = rep(p, a, a + new)
p = rep(p, "brought up to date on 30 November, and twenty-two on 1 December.", "brought up to date on 30 November, and twenty-two on 1 December; the markings for twenty-four to fifty-four marks changed on 1 December.")
p = rep(p, "On 1 December: the dot for twenty-two.</p>", "On 1 December: the dot for twenty-two; and later that day new markings for twenty-four to fifty-four marks.</p>")
p = rep(p, '<a href="picture-files/make_page.py">make_page.py</a>;', '<a href="picture-files/make_page.py">make_page.py</a>, <a href="picture-files/exactmulti.py">exactmulti.py</a> and <a href="picture-files/exactn.py">exactn.py</a> (the second is the exact counter that the AI instance which checked the numbers of section 37 wrote; the first counts, with it, markings given as hours with their numbers of marks, for twenty-four to fifty-four marks);')
io.open('make_page.py', 'w', encoding='utf-8').write(p)
print('patched: data.py 2, make_page.py 6')
