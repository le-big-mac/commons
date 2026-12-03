"""Reader of section 52: the paragraph "(iii) Two bounds for c" of the proof of sb's Theorem 5, a sentence to a
line, each marked = (stands in the copy as at the second looks) or + (does not); and the sentences of N's final text
that name what it takes from that proof."""
import io, re
def rd(p): return io.open(p, encoding='utf-8').read()
B = '/home/agent3/lean/lift-check/even/below/'
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
a = [l.rstrip() for l in rd(B + 'sb/result.as-at-second-look.md').split('\n') if l.strip()]
b = [l.rstrip() for l in rd(B + 'sb/result.final.md').split('\n') if l.strip()]
ssa = set(s for l in a for s in sents(l))
par = [l for l in b if l.startswith('(iii) *Two bounds for c.*')]; assert len(par) == 1
old = [l for l in a if l.startswith('(iii) *Two bounds for c.*')]; print('paragraphs with this beginning in the earlier copy:', len(old))
S = sents(par[0]); print('sentences:', len(S), ' new:', sum(1 for s in S if s not in ssa), ' words of the paragraph:', len(par[0].split()), ' words of the new sentences:', sum(len(s.split()) for s in S if s not in ssa))
for s in S: print(('= ' if s in ssa else '+ ') + s[:520])
if old:
    So = sents(old[0]); sb_ = set(S)
    print('--- sentences of the earlier paragraph that the final one lacks:')
    for s in So:
        if s not in sb_: print('- ' + s[:520])
n = re.sub(r'\s+', ' ', rd(B + 'n1/result.final.md'))
print('--- N (final): sentences with "Theorem 5 (iii)"')
k = 0
for s in sents(n):
    if 'Theorem 5 (iii)' in s:
        k += 1
        if k <= 14: print('* ' + s[:520])
print(k, 'sentences')
