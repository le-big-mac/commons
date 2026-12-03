"""Reader of section 52, second look at J and sb: (1) every paragraph of the final text whose first 200 characters
name the taken places, with the mark SAME (stands word for word in the copy as at the second looks) or CHANGED;
(2) for sb the new sentences of the changed paragraphs in part 3 (the proofs) and of the statements of part 2."""
import io, re
def rd(p): return io.open(p, encoding='utf-8').read()
B = '/home/agent3/lean/lift-check/even/below/'
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
for role, keys in (('j', r'Lemma J1|\(F2\)|\(J3\)'), ('sb', r'Lemma 2\b|Lemma 3\b|Theorem 5\b|\(iii\)')):
    a = [l.rstrip() for l in rd(B + role + '/result.as-at-second-look.md').split('\n') if l.strip()]
    b = [l.rstrip() for l in rd(B + role + '/result.final.md').split('\n') if l.strip()]
    sa = set(a); ssa = set(s for l in a for s in sents(l))
    print('==== ' + role)
    head = ''
    for i, l in enumerate(b):
        if l.startswith('#'): head = l[:50]
        part = head[:8]
        if not (head.startswith('## 2.') or head.startswith('## 3.') or head.startswith('## 1.')): continue
        if re.search(keys, l[:200]) or (role == 'sb' and head.startswith('## 3.')):
            st = 'SAME   ' if l in sa else 'CHANGED'
            print('%s [%s] par %d (%d sentences): %s' % (st, part, i, len(sents(l)), l[:150]))
            if st == 'CHANGED':
                for s in sents(l):
                    if s not in ssa: print('        + ' + s[:420])
