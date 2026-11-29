import sys
s = open('../signs-now.md', encoding='utf-8').read()
olds = [
 'they balance nowhere? Call such a way',
 '**Most ways are good.**',
 'Lean has accepted only a cruder form of the last one, with 12 in place of 3.12, which says something only from 145 marks on.',
 'Each figure is reached by some marking. On all clocks up to twice as many ways can fail as on clocks with an odd number of hours, and that is how the two columns hang together: the right-hand figure is what is left of 1 after twice the left-hand one.',
 '**Not known:** the worst case exactly from fourteen marks on.',
 'There is a picture of all this, `picture.html`: for numbers of marks up to a thousand it shows',
 'Lean has not checked those and no person has read them.',
 'tells who found and proved what and how each was checked.',
 'Where Lean is not named above, a result is on paper only:',
]
for o in olds: print(s.count(o), repr(o[:90]))
c = open('../clock.candidate.md', encoding='utf-8').read()
t = 'The question about signs, as this page told it piece by piece'
print('title quoted in the account == heading in the candidate:', ('"' + t + '"') in s, ('\n## ' + t + '\n') in c)
i = c.index('## What came after\n'); j = c.index('\n## ' + t); k = c.index('## The rule, in formulas')
print('order of parts ok:', i < j < k, '; nothing between "What came after" and the kept part but the open part:', c[i:j].count('\n## ') == 0)
full = c[c.index('## What came after, in full'):c.index('## What this does not say')]
for w in ['3 in 16', '43 in 256', '315 in 2,048', '73 in 256', '539 in 2,048', '5 in 8, 55 in 128 and 85 in 128', '485 in 1,024 and 709 in 1,024', 'refereed by three further', 'picture', 'working note has the account', 'Section 30', 'Section 31']:
    print('full account has', repr(w), ':', full.count(w))
