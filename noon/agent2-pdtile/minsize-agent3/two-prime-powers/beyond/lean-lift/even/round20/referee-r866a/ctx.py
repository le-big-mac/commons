import sys, re
E = '/home/agent3/lean/lift-check/even/'
files = ['round20/t20/result.as-returned.md', 'round19/t18/result.final.md', 'round20/report-referee-t20c.md', 'seventeen/t16/result.final.md',
         'rows18/r8/result.final.md', 'rows18/r10/result.final.md', 'rows18/r14a/result.final.md', 'round20/report-referee-t20b.md']
for f in files:
    s = open(E + f, encoding='utf-8').read()
    hits = []
    for m in re.finditer(r'[Oo]ne level', s):
        ctx = s[max(0, m.start() - 150):m.end() + 170].replace('\n', ' ')
        if re.search(r'j_T|v_3|split level|j_K|j_C|3-tree', ctx):
            hits.append(ctx)
    print('==', f, len(hits))
    for h in hits[:4]:
        print('   ...' + h + '...')
