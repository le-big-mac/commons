"""R1244, after the reports: holds what this text takes of T20's Lemma N20 against the FINAL table text
(round20/t20/result.final.md).  ASSERTED: the file's hash is the one the coordinator names; each sentence below stands in it."""
import hashlib
p = '/home/agent3/lean/lift-check/even/round20/t20/result.final.md'
raw = open(p, 'rb').read(); h = hashlib.sha256(raw).hexdigest(); t = raw.decode('utf-8')
assert h == '4f80d7191d8aa93b6986b28d2ebda057940a27ef72986abc8a9f7439992c0956', h
print('sha256 of the final table text: %s (asserted equal to the hash named to me)' % h)
lines = t.split('\n')
def where(s):
    hits = [i + 1 for i, l in enumerate(lines) if s in l]
    assert hits, ('NOT FOUND', s)
    return hits
WANT = [('the bound 2178', '**Lemma N20 (twenty elements; divisors prime to 3).**'),
        ('the bound 2178', 'For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**'),
        ('(b): five numbers', '**2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808** for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)'),
        ('(b): 1904 and 1842', 'at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2)'),
        ('(c): 2076', '- (c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = **2076**'),
        ('more than 2076 only under (4,4,4,4,4)', 'So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5'),
        ('Remark R1 (i): 2048 outside (4,4,4,4,4)', '**|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5'),
        ('Remark R1: 1906', 'has **|N′(B)| ≤ 1906** (Lemma N20 (c) has 2076)'),
        ('the changed clause of (a)', 'the kinds 11 and 13 can occur in one multiset (then at most 20 + 6 = 26 signings, which occurs)'),
        ('the clause as returned, quoted there', 'As returned: "the kinds 11 and 13 do not occur together"'),
        ('the row (12,4,4) of its table', '| (12,4,4) | 26334 | 816 | 5544 | 2178 | 34872 | 219628 | **open** (438 above) |'),
        ('its Theorem R884', '**Theorem R884 (the row (8,8,4) is closed). ADDED AFTER THE REPORTS: the second referee\'s (its E1 (c))'),
        ('40 rows closed, 4 open', '40 of the 44 rows are closed and 4 are open')]
for name, s in WANT: print('found at line(s) %s: %s: %s' % (where(s), name, s[:110]))
i884 = where("**Theorem R884 (the row (8,8,4) is closed). ADDED AFTER THE REPORTS")[0] - 1
assert '34402' in lines[i884]; print('the line of its Theorem R884 has the number 34402 (asserted)')
# the same sentences in the text as returned (what I took then)
t0 = open('/home/agent3/lean/lift-check/even/round20/t20/result.as-returned.md', encoding='utf-8').read()
same = [s for name, s in WANT[1:6] if s in t0]
print('of the five sentences of Lemma N20 that I take (2178; (b) twice; (c); "more than 2076 only"), %d stand word for word in the text as returned too (asserted 5)' % len(same)); assert len(same) == 5
