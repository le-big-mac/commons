"""Role T19.  Puts result.md together from the text parts and the outputs of the programs (the tables and the lines
of the test runs are copied from the output files, not typed)."""
import re, sys
def lines(path, *starts, cut=None):
    out = []
    for ln in open(path, encoding='utf-8').read().split('\n'):
        if any(ln.startswith(s) for s in starts): out.append(ln if cut is None else ln[:cut])
    assert out, (path, starts)
    return out
def block(ls): return '```\n' + '\n'.join(ls) + '\n```'
def whole(path): return open(path, encoding='utf-8').read().rstrip('\n')
T = 'tab19.out'
sub = {
    'ZQ19OUT': block([l for l in whole('zq19.out').split('\n') if l.startswith('q = ') or 'largest value' in l or 'pairwise disjoint' in l or re.match(r'   (272|258|76|6|4|2) = ', l) and ('P = ' in l or l.startswith('   6 =') or l.startswith('   4 =') or l.startswith('   2 ='))]),
    'TAB5': block(lines(T, 'nineteen, pure powers of 5') + lines(T, 'largest and second')),
    'TAB7': block(lines(T, 'nineteen, level of 7')),
    'TAB11': block(lines(T, 'nineteen, level of 11', 'nineteen, level of 13', 'nineteen, level of 17', 'nineteen, level of 19') + lines(T, 'N19 =')),
    'TAB5D': block(lines(T, 'eighteen, pure powers of 5')),
    'TAB7D': block(lines(T, 'eighteen, level of 7')),
    'TAB11D': block(lines(T, 'eighteen, level of 11', 'eighteen, level of 13', 'eighteen, level of 17') + lines(T, 'eighteen elements:', '3-split (17,1,1)')),
    'TABROWS': '\n'.join(lines(T, '|')) + '\n\n' + block(lines(T, 'number of 3-splits')),
}
parts = []
for name in sys.argv[2:]:
    s = whole(name)
    for k, v in sub.items():
        if k in s: s = s.replace('\n' + k + '\n', '\n' + v + '\n')
    # files to be included verbatim: a line  @@FILE name [prefix ...]
    def inc(m):
        args = m.group(1).split('|')
        path = args[0].strip()
        if len(args) == 1: return block(whole(path).split('\n'))
        return block(lines(path, *args[1:]))
    s = re.sub(r'^@@FILE (.*)$', inc, s, flags=re.M)
    parts.append(s)
text = '\n\n'.join(parts) + '\n'
for k in sub: assert ('\n' + k + '\n') not in text, k
assert '@@' not in text
open(sys.argv[1], 'w', encoding='utf-8').write(text)
print('written', sys.argv[1], len(text), 'characters')
