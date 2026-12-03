"""reader2: sheets counted twice, looser: runs of equal odds shared by two files; rows repeated inside one file; files that share many wordings."""
import json, re
from collections import Counter, defaultdict
R = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'read']
byf = defaultdict(list)
for o in R: byf[o['file']].append(o)
for f in byf: byf[f].sort(key=lambda x: x['line'])
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
# rows repeated inside one file
rep = 0
for f, v in byf.items():
    c = Counter(norm(x['full']) for x in v); rep += sum(n - 1 for n in c.values() if n > 1)
print('rows repeated word for word inside one file:', rep)
# longest common contiguous run of (odds) between two files
files = sorted(byf); seqs = {f: [x['p'] for x in byf[f]] for f in files}
def lcrun(a, b):
    best = 0; prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]: cur[j] = prev[j - 1] + 1; best = max(best, cur[j])
        prev = cur
    return best
hits = []
for i, f in enumerate(files):
    for g in files[i + 1:]:
        k = lcrun(seqs[f], seqs[g])
        if k >= 5: hits.append((k, f, g))
hits.sort(reverse=True)
print('pairs of files with a common run of 5 or more equal odds in order: %d' % len(hits))
for k, f, g in hits[:12]:
    print('   run %d: %s (%d rows) | %s (%d rows)' % (k, f, len(seqs[f]), g, len(seqs[g])))
# for the top hits: do the wordings agree too?
def wording(o): return norm(re.sub(r'\d+', '#', o['text'] or ''))
for k, f, g in hits[:12]:
    wf = Counter(wording(x) for x in byf[f] if len(wording(x)) > 25); wg = Counter(wording(x) for x in byf[g] if len(wording(x)) > 25)
    print('      shared wordings (numbers blanked): %d of %d and %d' % (sum((wf & wg).values()), sum(wf.values()), sum(wg.values())))
# pairs of files sharing at least half of their wordings
ws = {f: Counter(wording(x) for x in byf[f] if len(wording(x)) > 25) for f in files}
pairs = []
for i, f in enumerate(files):
    if sum(ws[f].values()) < 4: continue
    for g in files[i + 1:]:
        if sum(ws[g].values()) < 4: continue
        s = sum((ws[f] & ws[g]).values())
        if s >= 0.5 * min(sum(ws[f].values()), sum(ws[g].values())): pairs.append((s, f, g))
pairs.sort(reverse=True)
print('pairs of files (4 worded rows or more each) that share at least half of the smaller one\'s wordings, numbers blanked: %d; files in such a pair: %d' % (len(pairs), len(set(x for s, f, g in pairs for x in (f, g)))))
for s, f, g in pairs[:10]: print('   %d shared: %s | %s' % (s, f, g))
