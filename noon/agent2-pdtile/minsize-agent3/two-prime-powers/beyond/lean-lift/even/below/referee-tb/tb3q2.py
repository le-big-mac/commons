# tb3q2.py : the quotations of T200's "Given" (4) and some short ones, cut from T200's text by their first and last words, looked up in the sources
E = '/home/agent3/lean/lift-check/even/'; B = E + 'below/'
def norm(s): return s.replace('**', '').replace('\\*', '*')
t = norm(open(B + 't200/result.as-returned.md', encoding='utf-8').read())
S = {k: norm(open(v, encoding='utf-8').read()) for k, v in {'T24': E + 'round24e/t24/result.final.md', 'sa': B + 'sa/result.final.md', 'T26': B + 't26/result.final.md', 'R': B + 'r/result.final.md'}.items()}
def cut(a, z):
    i = t.index(a); j = t.index(z, i) + len(z)
    assert t.count(a) >= 1
    return t[i:j]
qs = [cut('β(2), …, β(17) and β(19)', 'as T22 lists them'), cut('NP(r) = 0, 0, 0, 0, 2, 8', "N24's Lemma N24)"), cut('NU(r) = 0, 0, 2, 8, 26', 'for r = 1, 3, …, 23'),
      cut('os(r) = 0, 2, 8, 30, 124, 626, 4384', "T22's Theorem A22 list them"), 'NOT covered: any m > 200.', 'Without `kpairs/p2`\'s Lemma J (ii) and Lemma J′ (and then without Lemma A4)',
      "the finding is referee sac's, formed again by `sanum2.py`", 'statements of refereed texts', 'Lemma J (ii) and Lemma J′ of `kpairs/p2`']
for q in qs:
    print([k for k in S if q in S[k]] or 'NOT FOUND', '|', len(q), 'chars |', q[:80])
