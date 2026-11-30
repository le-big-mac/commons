# word-level differences of the paired -/+ lines of a unified diff that match a pattern
import sys, re, difflib
path, pat = sys.argv[1], sys.argv[2]
lines = open(path, encoding='utf-8').read().split('\n')
minus = [l[1:] for l in lines if l.startswith('-') and not l.startswith('---')]
plus = [l[1:] for l in lines if l.startswith('+') and not l.startswith('+++')]
if not minus and not plus:   # normal diff format
    minus = [l[2:] for l in lines if l.startswith('< ')]
    plus = [l[2:] for l in lines if l.startswith('> ')]
def key(l): return l[:60]
pk = {key(l): l for l in plus}
for m in minus:
    if not re.search(pat, m[:200]): continue
    p = pk.get(key(m))
    if p is None:
        cands = difflib.get_close_matches(m, plus, n=1, cutoff=0.5)
        p = cands[0] if cands else None
    print('=== line starting:', m[:90])
    if p is None: print('   (no partner found; deleted?)'); continue
    a, b = m.split(' '), p.split(' ')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        print('   OLD:', ' '.join(a[max(0, i1 - 6):i1]), '[[', ' '.join(a[i1:i2]), ']]', ' '.join(a[i2:i2 + 6]))
        print('   NEW:', ' '.join(b[max(0, j1 - 6):j1]), '[[', ' '.join(b[j1:j2]), ']]', ' '.join(b[j2:j2 + 6]))
