import re
S = open('/home/agent3/pq2/rule-drafts/round-sec47/section-47.draft.md', encoding='utf-8').read()
J = open('/home/agent3/lean/lift-check/even/round24e/j24/result.final.md', encoding='utf-8').read()
def rows(t, key):
    out = {}
    for l in t.split('\n'):
        c = [x.strip() for x in l.split('|')]
        if len(c) >= 6 and re.search(r'\(\d+, ?\d+', c[1]):
            name = re.sub(r'\s', '', re.search(r'\(\d+(, ?\d+)+\)', c[1]).group())
            nums = [int(x) for x in c[3:5] if re.fullmatch(r'\d+', x)]
            if len(nums) == 2: out.setdefault(name, []).append(tuple(nums))
    return out
a = rows(S, 's'); b = rows(J, 'j')
print('section rows:', len(a), a)
print('J24 rows with (bound, below 501954):', {k: v for k, v in b.items() if k in a})
for k in a:
    assert a[k][0] in b.get(k, []), (k, a[k], b.get(k))
    assert 501954 - a[k][0][0] == a[k][0][1]
print('every row of the section table: bound and difference equal a row of J24 final text with the same name; differences recomputed: OK; rows:', len(a))
