import io
t = io.open('/home/agent3/pq2/rule-drafts/round-sec52/section-52.draft.md', encoding='utf-8').read()
for o in ['And how the statement is used:', 'What its counts do not reach, in its words:', 'The same report:', 'Proposition N5 or Theorem N is false".', '**The one clause.** In the text', 'The sealed sheet', 'had no third look']:
    print(t.count(o), o)
p = io.open('/home/agent3/pq2/rule-drafts/round-sec52/pieces52.md', encoding='utf-8').read()
print(p.count('=== '), 'pieces;', p.count('faulted'), 'times "faulted" in the pieces;', t.count('faulted'), 'in the section')
