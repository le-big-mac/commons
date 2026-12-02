# Referee j20a: print every place of a phrase in one file (line breaks taken out), with what stands around it.
# usage: ctx_ja.py FILE WIDTH PHRASE [PHRASE ...]
import re, sys
p = sys.argv[1]; w = int(sys.argv[2])
raw = open(p, encoding='utf-8').read()
# keep line numbers: map offsets of the flattened text to lines
flat = []
lineno = []
for i, l in enumerate(raw.split('\n'), 1):
    l2 = re.sub(r'\s+', ' ', l).strip()
    if not l2:
        continue
    for ch in l2 + ' ':
        flat.append(ch); lineno.append(i)
flat = ''.join(flat)
for q in sys.argv[3:]:
    q2 = re.sub(r'\s+', ' ', q).strip()
    hits = [m.start() for m in re.finditer(re.escape(q2), flat)]
    print('### "%s": %d place(s) in %s' % (q2, len(hits), p.split('/even/')[-1]))
    for h in hits[:6]:
        print('   line %d: ...%s[[%s]]%s...' % (lineno[h], flat[max(0, h - w):h], flat[h:h + len(q2)], flat[h + len(q2):h + len(q2) + w]))
