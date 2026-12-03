# tbdiff.py : (1) is every line of the author's account from "## The numbered statements" on a line of the revised text?
# (2) the added lines of the diff that stand in the revised text at lines I have not read (not 98..165, 276..366) and not in the account
B = '/home/agent3/lean/lift-check/even/below/'
txt = open(B + 't26/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
acc = open(B + 'report-t26-after-referees.md', encoding='utf-8').read().split('\n')
i0 = [i for i, l in enumerate(acc) if l.startswith('## The numbered statements')][0]
tset = {l: i + 1 for i, l in enumerate(txt)}
miss = [(i + 1, l[:90]) for i, l in enumerate(acc[i0 + 1:], i0 + 1) if l.strip() and not l.startswith('## ') and l not in tset]
print('account lines after the head "The numbered statements": not lines of the text:', len(miss))
for m in miss: print('   ', m)
accset = set(acc)
diff = open(B + 't26/result.changes-after-referees.diff', encoding='utf-8').read().split('\n')
add = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
rem = [l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
print('diff: added lines', len(add), 'removed lines', len(rem))
unseen = []
for l in add:
    if not l.strip(): continue
    n = tset.get(l)
    if n is None:
        unseen.append((None, l)); continue
    if (98 <= n <= 165) or (276 <= n <= 366) or l in accset:
        continue
    unseen.append((n, l))
print('added lines not yet read:', len(unseen))
for n, l in unseen:
    print('--- [text line %s, %d chars] %s' % (n, len(l), l[:3000]))
