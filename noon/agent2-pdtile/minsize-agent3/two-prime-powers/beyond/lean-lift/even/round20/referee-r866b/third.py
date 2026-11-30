# Third look: are my replacements made, and are the words given as mine in my second-look report?
import repl2, re
txt = open('../r866/result.after-last-replacements.md').read()
rep2 = open('../report-referee-r866b-2.md').read()
for lab, kind, old, new in repl2.R:
    print(lab, kind, '| Old stands', txt.count(old), '| New stands', txt.count(new), '| New line by line:', [txt.count(l) for l in new.split('\n')] if '\n' in new else '')
qs = ['Nothing fails. Every bound of the text holds on the multiset with 218824, which my counter also gives.',
      'After replacements 1 to 16, my part (Fact X14, Lemma S866, Theorem R866, the Corollary), my additions as the author wrote them out (Lemma S866⁺, Theorem R866⁺) and what I read as new (Remarks L1 to L5) may stand as they are.',
      '"At most 448 if all levels are equal" is false as worded.',
      'Each step is sound as written, and no statement is wider than its proof. This is not an independent reading.',
      'holds with replacements 11 and 12', 'holds with replacement 13',
      'The Corollary given the final table text (40 rows closed there) was not redrawn.']
for q in qs:
    print('in the text:', txt.count(q), '| in my second-look report:', rep2.count(q), '|', q[:80])
# the places of 10 and 11 as made
for pat in ['between 34068 and 34', 'at most 448 if', '448 ']:
    for m in re.finditer(re.escape(pat), txt):
        s = txt[max(0, m.start() - 160): m.end() + 200].replace('\n', ' / ')
        if pat == '448 ' and 'levels' not in s:
            continue
        print('PLACE', pat, '|', s)
        print()
print('arithmetic:', 27232 + 4544 + 452 + 2178, 27232 + 4544 + 452 + 1840, 27232 + 4544 + 448 + 2048, 27232 + 4544 + 468 + 1840, 27232 + 4544 + 448 + 1928, 184756 + 34272, 34434 - 34406)
