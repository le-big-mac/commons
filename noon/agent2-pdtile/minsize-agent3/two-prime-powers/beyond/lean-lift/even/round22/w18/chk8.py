"""check: every Old and New of the two second-look reports, taken from the report files themselves, counted in the frozen text and in result.md"""
import re
new = open('result.md', encoding='utf-8').read(); old = open('result.as-at-second-look.md', encoding='utf-8').read()
for rp in ['../report-referee-w18a-2.md', '../report-referee-w18b-2.md']:
    t = open(rp, encoding='utf-8').read()
    t = t[t.index('## Report (the referee)'):]
    items = re.findall(r'^\s*(Old|New): (`+)(.*?)\2\s*$', t, flags=re.M)
    print(rp, len(items), 'Old/New lines')
    for k in range(0, len(items), 2):
        (a, _, o), (b, _, n) = items[k], items[k+1]
        assert a == 'Old' and b == 'New'
        print('  Old in frozen %d, in result %d | New in result %d | %s' % (old.count(o), new.count(o), new.count(n), o[:48]))
