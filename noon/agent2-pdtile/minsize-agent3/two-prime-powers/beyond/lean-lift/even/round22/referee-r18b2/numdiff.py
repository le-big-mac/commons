# numdiff.py -- second look: for every hunk of the author's diff, the number tokens of the removed lines that are
# missing from the added lines of the same hunk (a number of the text as returned that went away or changed).
import re, collections

path = '/home/agent3/lean/lift-check/even/round22/r18b/result.changes-after-referees.diff'
hunks = []
cur = None
for line in open(path, encoding='utf-8'):
    if line.startswith('@@'):
        cur = {'head': line.strip(), 'minus': [], 'plus': []}
        hunks.append(cur)
    elif cur is not None:
        if line.startswith('-'):
            cur['minus'].append(line[1:])
        elif line.startswith('+'):
            cur['plus'].append(line[1:])
print('hunks:', len(hunks), ' removed lines:', sum(len(h['minus']) for h in hunks), ' added lines:', sum(len(h['plus']) for h in hunks))
tok = lambda s: collections.Counter(re.findall(r'\d+', s))
for h in hunks:
    if not h['minus']:
        continue
    for old in h['minus']:
        # the added line that shares the longest prefix with the removed one
        best = max(h['plus'], key=lambda new: len(re.match(r'^(.*?)', '').group(0)) + sum(1 for a, b in zip(old, new) if a == b), default='')
        allplus = tok(' '.join(h['plus']))
        gone = tok(old) - allplus
        if gone:
            print(h['head'], '| removed line begins:', old[:70].replace('\n', ''))
            print('     numbers of the removed line missing from the added lines of the hunk:', dict(gone))
print('done')
