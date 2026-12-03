# Checks of result.md as it stands after the last replacements: quotations against their sources; where the mark
# "read by nobody but its referee and me" stands; what part 6 lists as the referees'; old phrases; the words of the
# brief's list; numbers that are new against the copy of the second looks.
import re, glob, io
src0 = io.open('checkrev.py', encoding='utf-8').read()
ns = {}
exec(src0[:src0.index("res = rd('result.md')")], ns)
norm, rd, src, quotes = ns['norm'], ns['rd'], ns['src'], ns['quotes']
E = '/home/agent3/lean/lift-check/even/'
src['ja2'] = rd(E + 'below/report-referee-ja-2.md')
src['jb2'] = rd(E + 'below/report-referee-jb-2.md')
quotes = list(quotes) + [
 ('ja2', 'The revised text stands in the mathematics and in every number I formed again.'),
 ('jb2', 'The mathematics stands and no number of a statement is wrong.'),
 ('comb', "Taken, not rewritten: from last night's programs (W3's `layer.py`, my `combine_all.py`) ξ, X_n^B, U_2, U_1*, W1's table for 10 to 30 elements, Φ, the 121 rows above 240 and h*; from P3's `parts.out` the four constants."),
 ('comb', 'the referee itself worked out the rows (2, 2), (6, 10), (6, 6) and (2, 10) by hand at s = 0.009271'),
 ('comb', "The first line is P3's Theorem 6 as it states it"),
 ('comb', 'After the reading of section 29'),
 ('comb', "This text's referee has not seen them."),
 ('plan', 'every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000: `small1.out`)'),
 ('t24', 'NU(x+z)/2'),
]
res_raw = io.open('result.md', encoding='utf-8').read()
res = norm(res_raw)
bad = notin = 0
for k, q in quotes:
    ok = norm(q) in src[k]
    here = norm(q) in res
    bad += not ok
    notin += not here
    if not ok or not here:
        print('%s | %s | %s | %s' % ('found' if ok else 'NOT FOUND', 'stands in result.md' if here else 'NOT IN result.md', k, q[:90]))
print('quotations on the list: %d ; not found in their source: %d ; not standing in result.md word for word: %d' % (len(quotes), bad, notin))
lines = res_raw.split('\n')
mark = 'read by nobody but its referee and me'
print('the mark "%s": %d times' % (mark, res_raw.count(mark)))
for i, l in enumerate(lines, 1):
    for m in re.finditer(re.escape(mark), l):
        print('   line %d: %s ... | before the mark: ...%s' % (i, l[:60], l[max(0, m.start() - 70):m.start()]))
print('the mark "read by nobody)" or "read by nobody." in a parenthesis in italics (second looks): lines', [i for i, l in enumerate(lines, 1) if re.search(r'\*\([^)]*read by nobody\.\)\*|\*[^*]*read by nobody\)\.\*', l)])
for who in ("*referee jb's:*", "*referee ja's:*"):
    ls = [l for l in lines if who in l]
    assert len(ls) == 1
    items = [x for x in ls[0].split(who)[1].split(';') if x.strip(' .')]
    print('part 6, %s %d things' % (who, len(items)))
print('old phrases:')
for s in ['second footing', 'from 5 other', 'share nothing', 'one value of s', 'r ≤ 24 the bound', 'only the signings of sum 0', 'has smaller numbers', 'the Rules (R0) to (R6)', "part7-sure.md` from which", 'Nothing for odd m beyond the identity.', 'Three of the additions', '889 of 1000)', 'and so is the step']:
    print('   %-40s %d  %s' % (s, res_raw.count(s), [i for i, l in enumerate(lines, 1) if s in l]))
print('the words of the brief\'s list and what (J3) and Remark J7 take from T24, by lines of result.md:')
for s in ['first split', 'S′', 'III', ' II ', 'os(', 'O(r)', '(R0)', 'NU', 'Z(r)', '(R4)', '(R5)', '(R6)', '(H)', '(8.2)', '(8.4)']:
    print('   %-12s %d  lines %s' % (s, res_raw.count(s), sorted(set(i for i, l in enumerate(lines, 1) if s in l))[:14]))
outs = {p: rd(p) for p in sorted(glob.glob('*.out')) if p not in ('checklast.out', 'checkrev.out', 'checktext.out')}
old = rd('result.as-at-second-look.md')
nums = sorted(set(re.findall(r'\d+\.\d+|\d{4,}', res)))
new = [x for x in nums if x not in old]
print('numbers with a point or four digits that are not in the copy of the second looks: %d' % len(new))
for x in new:
    where = [p for p, t in outs.items() if x in t] + ['SRC:' + k for k, t in src.items() if x in t]
    print('   %s | %s' % (x, ', '.join(where[:6]) if where else 'IN NO FILE'))
