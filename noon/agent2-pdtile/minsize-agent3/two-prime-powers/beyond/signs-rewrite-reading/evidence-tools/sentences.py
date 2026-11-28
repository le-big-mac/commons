# Splits both pages into sentences; lists the sentences of the first page that do not stand word for word in the second,
# each with its closest sentence there (difflib ratio).  Usage: sentences.py A B [min_ratio_to_hide]
import re, sys, difflib
def sents(path):
    out = []
    for ln, line in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        line = line.strip()
        if not line: continue
        line = re.sub(r'^[-#*\s]+(?=\S)', lambda m: m.group(0) if m.group(0).strip().startswith('**') else '', line) if line.startswith(('- ', '#', '  - ')) else line
        parts = re.split(r'(?<=[.…?!\]])\s+(?=[A-Z"“\[*(β`]|\d+\.\s)', line)
        for p in parts:
            p = p.strip()
            if p: out.append((ln, p))
    return out
A, B = sents(sys.argv[1]), sents(sys.argv[2])
btext = re.sub(r'\s+', ' ', open(sys.argv[2], encoding='utf-8').read())
bs = [s for _, s in B]
n_verb = 0; rows = []
for ln, s in A:
    core = re.sub(r'\s+', ' ', s)
    if core in btext:
        n_verb += 1; continue
    best = max(bs, key=lambda t: difflib.SequenceMatcher(None, core, t, autojunk=False).ratio())
    r = difflib.SequenceMatcher(None, core, best, autojunk=False).ratio()
    rows.append((ln, r, s, best))
print("sentences in %s: %d; word for word in the other page: %d; not word for word: %d" % (sys.argv[1].split('/')[-1], len(A), n_verb, len(rows)))
for ln, r, s, best in rows:
    print("\n[line %d] ratio %.2f\n  A: %s\n  B: %s" % (ln, r, s, best if r >= 0.45 else '(no close sentence)'))
