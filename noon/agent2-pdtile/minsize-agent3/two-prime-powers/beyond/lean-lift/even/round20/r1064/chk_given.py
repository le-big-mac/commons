r"""R1064, after the reports: the "Given" of the two theorems held against the FINAL table text (round20/t20/result.final.md),
and T12's table (the two columns whose sum is Statement O12+).  Every line printed is an assertion that held."""
import hashlib, re
F = '../t20/result.final.md'; R = '../t20/result.as-returned.md'
raw = open(F, 'rb').read(); fin = raw.decode(); ret = open(R).read()
h = hashlib.sha256(raw).hexdigest()
assert h == '4f80d7191d8aa93b6986b28d2ebda057940a27ef72986abc8a9f7439992c0956'; print('sha256 of the final table text: as the coordinator gives it')
both = {
 'N20, first sentence (2178 for every multiset)': 'For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**',
 'N20 (b), five numbers': 'So |N′(B)| is at most **2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808** for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2).',
 'N20 (c)': '- (c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = **2076** (Lemma C20; crude).',
 'N20, the sentence after (c)': 'So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;',
 '(R0)': '- (R0) Bad(B) \\ F_0 ⊂ N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0).',
 '(R4), E and |E|': '- (R4) Three classes X, Y, Z of even sizes x, y, z: II \\ F_0 lies in E ∪ S′, where E = "the three class sums are equal and not 0", |E| = Σ_(s ≠ 0) C(x, (x+s)/2)·C(y, (y+s)/2)·C(z, (z+s)/2), and S′ is the set of the signings of II outside F_0 whose three sums are not all equal;',
}
for k, s in both.items():
    assert fin.count(s) == 1 and ret.count(s) == 1, k
    print('stands word for word in the final text and in the text as returned: %s' % k)
only_final = {
 'Remark R1 (i) (2048 outside (4,4,4,4,4))': '(i) **|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5, and 2048 occurs exactly if B is one full group (6,4,4,4,2) at a level of 5 and one full group (4,4,4,2,2,2,2) at a level of 7**',
 'Remark R1, 1906': 'has **|N′(B)| ≤ 1906** (Lemma N20 (c) has 2076)',
 'N20 (a), the changed clause': 'the kinds 11 and 13 can occur in one multiset (then at most 20 + 6 = 26 signings, which occurs)',
 'Remark R4′ (850 for (10,6,4))': '(10,6,4): 850 (was 884)',
 'Lemma P106′ (928)': 'In Lemma P106 the number is at most **928**. So a multiset with 3-split (10,6,4) has |III \\ F_0| ≤ 6·928 = 5568.',
 'the table now: 40 closed, 4 open, (10,6,4) at 35236': 'the table now stands at 40 rows closed and 4 open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872',
}
for k, s in only_final.items():
    assert fin.count(s) >= 1 and ret.count(s) == 0, k
    print('stands in the final text only: %s' % k)
assert ret.count('the kinds 11 and 13 do not occur together') >= 1; print('the clause "the kinds 11 and 13 do not occur together" stood in (a) as returned; neither theorem here uses (a)')
# T12's table
t12 = open('/home/agent3/lean/lift-check/even/twelve/t12/result.final.md').read()
assert 'the second and third columns are the numbers the proof gives for II \\ F_0 and III \\ F_0' in t12
i = t12.index('| 3-split | II \\ F_0 | III \\ F_0 | Bad \\ F_0 at most |'); rows = {}
for l in t12[i:].split('\n')[2:]:
    if not l.startswith('|'): break
    c = [x.strip() for x in l.strip('|').split('|')]; rows[c[0]] = int(c[1]) + int(c[2])
assert len(rows) == 19 and rows['(8,2,2)'] == 146 and max(v for k, v in rows.items() if k != '(8,2,2)') == 144
print('T12, Theorem A: "the second and third columns are the numbers the proof gives for II \\ F_0 and III \\ F_0"; their sum over the 19 rows: 146 for (8,2,2), at most 144 for every other row (%s)' % ', '.join('%s %d' % kv for kv in sorted(rows.items(), key=lambda t: -t[1])[:5]))
