# edit4.py -- two additions to the source text: sa's N' is T24's (its own words); what the plan's table takes above 200.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("Read: its first sentence, part 0 items 1 to 4, the first paragraph of part 1, Theorem A and Theorem B.",
 "Read: its first sentence, part 0 items 1 to 4, the first paragraph of part 1 and its definition of N′ (\"@@QSANP@@\", there \"From T24\": the object of R's NP(r)), Theorem A and Theorem B."),
("The plan's conclusion, that the table closes at every size to 200, stands in both forms.",
 "The plan's conclusion, that the table closes at every size to 200, stands in both forms. (Above 200 the plan's table takes no number of sa: its column NP/Z is 0.032810 at every even size from 202 on, a constant of another text; my comparison ends at 200.)"),
("the corrections of the source text `edit1.py` to `edit3.py`;", "the corrections of the source text `edit1.py` to `edit4.py` (with `edit3fix.py`), `showdef.py`;"),
]
for old, new in E:
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'asm200.py'
a = open(p).read()
old = "R['QSACIRC'] = q\n"
new = ("R['QSACIRC'] = q\nq = '**N′(B)**: the signings of B whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3.'\n"
       "assert sa.count(q) == 1\nR['QSANP'] = q.replace('**', '')\n"
       "pt = [l.split('\\t') for l in open(BASE + '/below/plan-tail/table-a.tsv', encoding='utf-8').read().split('\\n') if l and not l.startswith('#')]\n"
       "assert all(f[3] == '0.032810' for f in pt if len(f) == 19 and int(f[0]) >= 202) and any(int(f[0]) == 202 for f in pt if len(f) == 19)\n")
assert a.count(old) == 1
a = a.replace(old, new)
open(p, 'w').write(a)
print('done')
