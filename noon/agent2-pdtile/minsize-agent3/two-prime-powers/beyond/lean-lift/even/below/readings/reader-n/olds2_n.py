import io
R = '/home/agent3/pq2/rule-drafts/round-sec50/'
olds = [('pieces50.md', 'times: below it at every size (section 50, "What it changes above"; the first text\'s table I did not hold against it)'),
 ('pieces50.md', 'second text at every size (section 50, "What it changes above"; the first text\'s table I did not hold against it)'),
 ('pieces50.md', 'bounds between 0.9741 and 0.9904 times 1/√m, where the table of section 17\'s second text has between 1.4470 and 1.5528 times:'),
 ('section-50.draft.md', 'those of the new table without the transferred lemma between 0.9741 and 0.9904 times'),
 ('section-50.draft.md', 'Both came back after 64 and 66 minutes with the same constants and the same least room: 0.010510 of the middle binomial coefficient, in one family of rows at 602 elements.'),
 ('pieces50.md', '(my arithmetic by hand in it was wrong in three places)'),
 ('section-50.draft.md', 'Section 18\'s bracket of 11:14 UTC on 28 November has none of its own and stands beside the new one.'),
]
for f, o in olds:
    t = io.open(R + f, encoding='utf-8').read(); print(t.count(o), '|', f, '|', o[:100])
