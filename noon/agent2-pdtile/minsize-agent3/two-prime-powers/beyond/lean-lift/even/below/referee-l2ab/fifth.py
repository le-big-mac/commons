# fifth.py -- referee l2ab, second look: is the copy of the title, first sentence and part 0 in the author's account
# (its part 6), which I read, the text's own?  line by line against the revised text
B = '/home/agent3/lean/lift-check/even/below/'
acc = open(B + 'report-l2a-after-referees.md', encoding='utf-8').read().split('\n')
rev = open(B + 'l2a/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
i = [j for j, l in enumerate(acc) if l.startswith('## 6. The new title, first sentence and part 0')]
assert len(i) == 1
part = [l for l in acc[i[0] + 1:] if l.strip()]
revset = set(rev)
revflat = ' '.join(' '.join(rev).split())
n_in = n_sub = 0
for l in part:
    if l in revset:
        n_in += 1
    else:
        core = ' '.join(l.split())
        for pre in ('**Title.** ', '**First sentence.** ', '**0. In short**'):
            if core.startswith(pre):
                core = core[len(pre):]
        if core and core in revflat:
            n_sub += 1
        elif core:
            print('NOT FOUND: %s' % l[:160])
print('%d lines of the account\'s part 6; %d are lines of the revised text word for word, %d more stand in it after the label is cut' % (len(part), n_in, n_sub))
print('lines 1 to 23 of the revised text that are not empty: %d' % len([l for l in rev[:23] if l.strip()]))
