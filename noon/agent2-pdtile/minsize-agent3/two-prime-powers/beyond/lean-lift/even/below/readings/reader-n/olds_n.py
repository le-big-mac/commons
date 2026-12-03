import io
R = '/home/agent3/pq2/rule-drafts/round-sec50/'
olds = [('section-50.draft.md', 'where I gave 0.3 and 0.4 to two authors reaching the aim although my own notes price such a role at 0.75'),
 ('section-50.draft.md', 'those of the new table without the transferred lemma between 0.9741 and 0.9904 times ('),
 ('pieces50.md', 'bounds between 0.9741 and 0.9904 times 1/√m, where the table of section 17\'s second text has between 1.4470 and 1.5528 times: below it at every size'),
 ('section-50.draft.md', '"By program and in no text:" Of the fourth it says'),
 ('section-50.draft.md', 'Three quick searches of my own while the last texts were being written'),
 ('section-50.draft.md', 'written and refereed between 18:45 UTC on 2 December and 03:47 UTC on 3 December'),
 ('section-50.draft.md', 'with its output; the first text\'s table I did not look at)'),
 ('pieces50.md', '(section 50, "What it changes above"; the first text\'s table I did not hold against it).]'),
 ('section-50.draft.md', 'with the same constants and the same least room: 0.010510 of the middle binomial coefficient, in one family of rows at 602 elements.'),
 ('section-50.draft.md', 'and one constant below 1 serves for all.'),
 ('section-50.draft.md', 'of which 34 fell on the side that I had given less than even odds (`below/expect-*.md`, `score-*.md`).'),
 ('section-50.draft.md', 'on a lead of mine whose identity held and whose arithmetic by hand was wrong in three places;'),
 ('section-50.draft.md', 'that table\'s bounds are between 1.4470 and 1.5528 times 1/√m,'),
 ('owner-note50.txt', 'Three quick searches of mine found the claim nowhere in print, which is worth little.'),
 ('section-50.draft.md', 'eleven of the 14 referees said in their reports'),
]
for f, o in olds:
    t = io.open(R + f, encoding='utf-8').read(); print(t.count(o), '|', f, '|', o[:90])
