# are the title, the first sentence and part 0 of the revised text the ones that the author's account quotes?
B = '/home/agent3/lean/lift-check/even/below/'
t = open(B + 'l2a/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
a = open(B + 'report-l2a-after-referees.md', encoding='utf-8').read()
miss = []
for i in range(0, 23):
    l = t[i].strip()
    if not l: continue
    body = l.lstrip('# ').strip()
    if body not in a and l not in a:
        miss.append((i + 1, l[:90]))
print('lines 1 to 23 of the revised text that do not stand word for word in the account:', miss)
