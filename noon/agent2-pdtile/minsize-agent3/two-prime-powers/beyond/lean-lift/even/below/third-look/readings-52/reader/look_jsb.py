"""Reader of section 52: in the texts J and sb (not among the eight), which lines of the final text do not stand in
the copy as at the second looks, and under which heading; so that one can see whether the places that the eight
texts take of them (by the reports and the joining text: J's Lemma J1 (i) and (F2); sb's Lemma 2, Lemma 3 and the
proof of its Theorem 5 (iii)) are among what changed unread.  A line of these files is a paragraph."""
import io, re, sys
def rd(p): return io.open(p, encoding='utf-8').read()
B = '/home/agent3/lean/lift-check/even/below/'
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
for role, keys in (('j', [r'Lemma J1', r'\(F2\)']), ('sb', [r'Lemma 2\b', r'Lemma 3\b', r'Theorem 5\b'])):
    a = [l.rstrip() for l in rd(B + role + '/result.as-at-second-look.md').split('\n') if l.strip()]
    b = [l.rstrip() for l in rd(B + role + '/result.final.md').split('\n') if l.strip()]
    sa = set(a); ssa = set(s for l in a for s in sents(l))
    print('==== %s: %d paragraphs as at the second looks, %d final; final paragraphs not in the earlier copy: %d' % (role, len(a), len(b), sum(1 for l in b if l not in sa)))
    head = ''
    nchs = 0; nw = 0
    for i, l in enumerate(b):
        if l.startswith('#'): head = l[:90]
        if l in sa: continue
        new = [s for s in sents(l) if s not in ssa]
        nchs += len(new); nw += sum(len(s.split()) for s in new)
        start = l[:110].replace('\n', ' ')
        hit = [k for k in keys if re.search(k, l[:160])]
        print('[%s] par %d  new sentences %d of %d  | %s' % (head[:60], i, len(new), len(sents(l)), start))
        if hit:
            for s in new[:12]:
                print('      + ' + s[:330])
    print('%s: sentences of the final text that stand in no paragraph of the earlier copy: %d, words %d' % (role, nchs, nw))
