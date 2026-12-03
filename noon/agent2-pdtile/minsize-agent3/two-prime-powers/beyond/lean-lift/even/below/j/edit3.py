# wording corrections in part4-tests.md (each asserted to match once)
p = 'part4-tests.md'
t = open(p, encoding='utf-8').read()
reps = [
 ("No multiset came within a third of the bound of (A); (D) and (G)", "The largest ratio in (A) was 0.6741; (D) and (G)"),
 ("(B) with 6811 + 1825 nonzero counts, (F) always with a nonzero count)", "(B) with 6811 + 1825 nonzero counts, (F) with a nonzero count in every multiset of even size)"),
 ("any multiset with more than thirteen distinct elements", "any multiset with more than eleven distinct elements"),
 ("the largest (share)²·m met is 0.8547.", "the largest (share)²·m among the designed ones is 0.8547."),
 ("by a factor 2.23 to 2.52 (the plan", "by a factor 2.23 to 2.51 (the plan"),
]
for a, b in reps:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8').write(t)
print('done', len(reps))
