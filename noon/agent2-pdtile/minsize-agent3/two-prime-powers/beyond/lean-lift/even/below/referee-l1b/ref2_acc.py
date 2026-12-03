# Second look: the author's account against the frozen text: its copies of the statements, title, first sentence and part 0.
B = '/home/agent3/lean/lift-check/even/below/'
acc = open(B + 'report-l1-after-referees.md').read().split('\n')
txt = set(open(B + 'l1/result.as-at-second-look.md').read().split('\n'))
def sect(start, end):
    i = [j for j, l in enumerate(acc) if l.startswith(start)]
    assert len(i) == 1, (start, len(i))
    j = len(acc)
    if end:
        e = [k for k, l in enumerate(acc) if l.startswith(end) and k > i[0]]
        j = e[0]
    return i[0], j
for start, end in (("## The numbered statements as they now stand", "## What I could not do"), ("## The new title, first sentence and part 0", None)):
    a, b = sect(start, end)
    lines = [l for l in acc[a + 1:b] if l.strip()]
    notin = [l for l in lines if l not in txt and ('# ' + l) not in txt]
    print(f"{start}: {len(lines)} lines that are not empty; not word for word a line of the frozen text: {len(notin)}")
    for l in notin: print("    …", l[:200])
