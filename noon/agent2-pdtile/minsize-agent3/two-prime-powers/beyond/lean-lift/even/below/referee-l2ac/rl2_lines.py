# the lines of the statements of T200, N, L1: as returned against final, counted the referee's own way
# (a line "stands" if, with runs of white space made one blank, it is found whole in the final text made flat the same way;
#  for each line that does not stand, the nearest line of the final text and the words that differ)
import sys, difflib, re
B = '/home/agent3/lean/lift-check/even/below'
SRC = {'T200': (B + '/t200/result.as-returned.md', B + '/t200/result.final.md'),
       'N': (B + '/n1/result.as-returned.md', B + '/n1/result.final.md'),
       'L1': (B + '/l1/result.as-returned.md', B + '/l1/result.final.md')}


def norm(s):
    return ' '.join(s.split())


def block(lines, start, stop):
    a = [i for i, l in enumerate(lines) if l.startswith(start)]
    assert len(a) == 1, (start, len(a))
    b = [i for i, l in enumerate(lines) if i > a[0] and stop(l)]
    return a[0], b[0]


for k in ('T200', 'N', 'L1'):
    ret = open(SRC[k][0], encoding='utf-8').read().split('\n')
    fin_lines = open(SRC[k][1], encoding='utf-8').read().split('\n')
    fin_flat = norm(' '.join(fin_lines))
    fin_norm = [norm(l) for l in fin_lines if l.strip()]
    if k == 'T200':
        a, b = block(ret, '**Theorem T200 (I\\*)', lambda l: l.startswith('## '))
    elif k == 'N':
        # the theorem: its head, the displayed definitions and its clauses, up to the first line after clause (c)
        a, _ = block(ret, '**Theorem N (', lambda l: l.startswith('## '))
        c = [i for i in range(a, len(ret)) if ret[i].startswith('- (c)')][0]
        b = c + 1
    else:
        a, b = block(ret, '## 2. The statements', lambda l: l.startswith('## '))
        a += 1
    lines = [l for l in ret[a:b] if l.strip()]
    stand_line = [l for l in lines if norm(l) in set(fin_norm)]
    stand_sub = [l for l in lines if norm(l) in fin_flat]
    gone = [l for l in lines if norm(l) not in set(fin_norm)]
    print('%s: %d lines of the statements as returned (lines %d to %d of the file); %d stand as whole lines of the final text, '
          '%d as places in the flat text; %d do not' % (k, len(lines), a + 1, b, len(stand_line), len(stand_sub), len(gone)))
    for l in gone:
        nl = norm(l)
        best = max(fin_norm, key=lambda f: difflib.SequenceMatcher(None, nl[:400], f[:400]).quick_ratio())
        sm = difflib.SequenceMatcher(None, nl.split(' '), best.split(' '), autojunk=False)
        ch = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal':
                ch.append('%s [%s] -> [%s]' % (tag, ' '.join(nl.split(' ')[i1:i2])[:110], ' '.join(best.split(' ')[j1:j2])[:110]))
        print('   DIFFERS: %s' % nl[:100])
        print('      words: as returned %d, nearest final line %d; changes %d: %s' % (len(nl.split(' ')), len(best.split(' ')),
                                                                                   len(ch), ' | '.join(ch[:6])[:900]))
    # the lines that the text under review takes
    if k == 'T200':
        take = [l for l in lines if l.startswith('Let n be odd. **(a)**') or l.startswith('**(c)**') or l.startswith('- *odd r')
                or l.startswith('- *even m') or l.startswith('- *below 18') or l.startswith('- *The pair') or l.startswith('- No size')
                or l.startswith('- *Halves') or l.startswith('X') or l.startswith('r = ') or l.startswith('and X') or l.startswith('And every')]
    elif k == 'N':
        take = [l for l in lines if l.startswith('- **(a)') or l.startswith('- **(b)') or l.startswith('where Σ_att')]
    else:
        take = [l for l in lines if re.match(r'\*\*Statement [1-4] ', l) or l.startswith('- (ii)') or l.startswith('  - (ii)')
                or re.match(r'- \([a-e]\)', l)]
    print('   lines of the kind that the text takes: %d; of them not standing: %d' % (len(take), len([l for l in take if l in gone])))
