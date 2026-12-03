D = '/home/agent3/pq2/rule-drafts/round-sec50/'
S = open(D + 'section-50.draft.md', encoding='utf-8').read()
for o in ['(its own tracing, at its second look, read by nobody)', 'for twenty-six marks; a fresh instance read the new version (the page says what it checked).']:
    print(S.count(o), '|', o[:70])
import os
print([f for f in sorted(os.listdir('/home/agent3/signspicture/v15/')) if 'report' in f or 'return' in f])
