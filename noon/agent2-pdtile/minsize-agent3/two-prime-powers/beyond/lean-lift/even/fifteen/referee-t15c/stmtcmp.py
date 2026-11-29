"""Compare, between the version read at the second look and the final version, the lines that carry the quoted statements."""
import sys, re
base = '/home/agent3/lean/lift-check/even/twelve/'
def lines(p): return open(p, encoding='utf-8').read().split('\n')
def block(ls, start_pat, n_after_stop):
    out = []
    for i, l in enumerate(ls):
        if l.startswith(start_pat):
            j = i
            while j < len(ls) and ls[j].strip() != '': out.append(ls[j]); j += 1
            break
    return out
for t, pats in (('t12', ['**(8.11) (eleven', '**Lemma N12 (twelve', '**Theorem A.**']), ('t13', ['**Lemma B (thirteen', '- (B5)', '- (B7)', '- (B11)', '- (B13)', 'So |N(B)| ≤ 330', '**Theorem 1.**'])):
    a = lines(base + t + '/result.as-at-second-look.md'); b = lines(base + t + '/result.final.md')
    for p in pats:
        ba, bb = block(a, p, 0), block(b, p, 0)
        print(t, repr(p), 'found:', len(ba) > 0, len(bb) > 0, 'lines:', len(ba), len(bb), 'identical:', ba == bb)
        if ba != bb:
            for x, y in zip(ba, bb):
                if x != y: print('   OLD:', x[:400]); print('   NEW:', y[:400])
