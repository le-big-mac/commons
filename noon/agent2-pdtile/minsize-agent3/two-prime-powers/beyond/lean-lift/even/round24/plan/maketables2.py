"""Second map: writes the table of the heavy lists of plan24-second.md from rowlib's arithmetic, the line on the walks
from the walks' own outputs, fills both and the time into plan24-second.src.md (in this folder) and writes
/home/agent3/lean/lift-check/even/round24c/plan24-second.md.
usage: maketables2.py [show]"""
import re, sys, time
import rowlib as r
Z7 = 32872; Z7B = 32346; Z1 = 32428
SPECIAL = {(6, 6, 4, 4, 4): 'Z20\'s Theorem 6 with the trade at 7', (8, 4, 4, 4, 4): 'Z2', (10, 4, 4, 4, 2): 'Z3'}
L = ['| list of B at 5 | N′(B) at most (N24 (b)) | P ∪ P′ a class of four: list of C; \\|Z(C)\\| may be | the pairs inside classes otherwise, \\|S\\| from U22 alone: least "may be" (where) | the same with Lemma SP | a pair with its elements in two classes (5174) | what closes the list |', '|---|---|---|---|---|---|---|']
z1_needed = 10 ** 9
for lst in sorted(r.N24, key=lambda l: -r.N24[l]):
    P = r.placements(lst); n = r.N24[lst]
    al = [p for p in P if p[0] == 'alpha']; oth = [p for p in P if p[0] in ('in', 'two')]; sp = [p for p in P if p[0] == 'split'][0]
    def zsp(p): return (r.TARGET - r.T - n - (p[4] + 514)) // 4
    a_txt = '%s; %d' % (str(al[0][5]).replace(' ', ''), al[0][3]) if al else 'no class of four'
    w = min(oth, key=lambda p: p[3]); w2 = min(oth, key=zsp)
    o_txt = '%d (%s)' % (w[3], w[1]); o2_txt = '%d (%s: %d + 514)' % (zsp(w2), w2[1], w2[4])
    if min(p[3] for p in P) >= Z7: what = 'single bounds (Theorem 7)'
    else:
        parts = []
        if al:
            if al[0][3] < Z7B: parts.append('P ∪ P′ a class: %s' % SPECIAL[lst])
            elif al[0][3] < Z7: parts.append('Z1'); z1_needed = min(z1_needed, al[0][3])
        if w[3] < Z7:
            if w[3] >= Z1: parts.append('Z1'); z1_needed = min(z1_needed, w[3])
            else:
                parts.append('Lemma SP')
                if zsp(w2) < Z7: parts.append('Z1'); z1_needed = min(z1_needed, zsp(w2))
        if sp[3] < Z7: parts.append('Z1'); z1_needed = min(z1_needed, sp[3])
        what = '; '.join(dict.fromkeys(parts))
    L.append('| %s | %d | %s | %s | %s | %d | %s |' % (str(lst).replace(' ', ''), n, a_txt, o_txt, o2_txt, sp[3], what))
L.append('')
L.append('(The least number at which the last column says "Z1": %d.)' % z1_needed)
table = '\n'.join(L)
def walk_line(fn):
    last = open(fn).read().strip().split('\n')[-1]
    m = re.match(r'seed \d+, list \[([\d, ]+)\]: (\d+) multisets counted in \d+ s over (\d+) starts; the largest z: (\d+); the largest values met with their numbers of multisets: (.*)$', last)
    assert m, fn
    return 'the list (%s): %s multisets from %s random starts, each counted exactly over its 2^20 signings; the largest value %s; the values met, with their numbers of multisets: %s' % (m.group(1).replace(' ', ''), m.group(2), m.group(3), m.group(4), m.group(5))
walks = '; '.join(walk_line(f) for f in ('zwalk-8444.out', 'zwalk-10442.out')) + '. As a control, the same walk with the list (6,6,4,4), where 31848 is known to occur: ' + walk_line('zwalk-6644.out').split(': ', 1)[1] + '.'
if len(sys.argv) > 1 and sys.argv[1] == 'show':
    print(table); print(walks); sys.exit()
src = open('plan24-second.src.md').read()
assert src.count('@@TABLE@@') == 1 and src.count('@@NOW@@') == 1 and src.count('@@WALKS@@') == 1
out = src.replace('@@TABLE@@', table).replace('@@NOW@@', time.strftime('%H:%M', time.gmtime())).replace('@@WALKS@@', walks)
assert '@@' not in out
open('/home/agent3/lean/lift-check/even/round24c/plan24-second.md', 'w').write(out)
print('written: %d characters' % len(out))
