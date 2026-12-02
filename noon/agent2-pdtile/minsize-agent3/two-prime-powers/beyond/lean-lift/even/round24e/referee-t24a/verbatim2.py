# Referee, second look: are the outputs that part 3 quotes "whole" verbatim in the revised text?
T = set(l.strip() for l in open('../t24/result.as-at-second-look.md', encoding='utf-8').read().split('\n'))
for f in ('a-sens.out', 'a-after.out', 'a-exact.out', 'fast24.out', 'a-named.out', 'a-r1842-named.out'):
    L = [l.strip() for l in open('../t24/' + f, encoding='utf-8').read().split('\n') if l.strip()]
    miss = [l for l in L if l not in T]
    print('%s: %d lines; not verbatim in the text: %d' % (f, len(L), len(miss)))
    for l in miss[:4]: print('    ', l[:150])
