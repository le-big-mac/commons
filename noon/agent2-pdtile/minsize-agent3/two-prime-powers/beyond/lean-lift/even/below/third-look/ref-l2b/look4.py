# Does E's final text carry text b's theorem lines in the form they have in text b's final?
import re
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s):
    s = re.sub(r'(?m)^>\s?', '', s)
    return re.sub(r'\s+', ' ', s).strip()
fin_lines = open(B + 'l2b/result.final.md', encoding='utf-8').read().split('\n')
old_lines = open(B + 'l2b/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
E = norm(open(B + 'e/result.final.md', encoding='utf-8').read())
pats = [r'^\*\*Theorem L', r'^- \*\(G[1-4]\)', r'^\*No numbered hypothesis', r'^- \*\*\([abc]\)', r'^With T200', r'^\*With T200', r'^\*\*Proved here']
for nm, L in (('final', fin_lines), ('second look', old_lines)):
    for l in L:
        if any(re.search(p, l) for p in pats):
            n = norm(l)
            whole = n in E
            # sentence pieces
            pieces = [x for x in re.split(r'(?<=[.;:])\s', n) if len(x) > 40]
            got = sum(1 for x in pieces if x in E)
            print('%-11s %-28s whole line in E: %-5s ; pieces of 40 signs or more in E: %d of %d' % (nm, n[:28], whole, got, len(pieces)))
# what E says of the second-look form of (G2): any place where E has "(a) and (b), with all that it is given"?
for q in ['(I°), (a) and (b), with all', '(I°), (a), (b) and (c), with all', 'Statements 1 to 4: the definitions', 'without the transferred lemma', 'without the transfer of Lemma J (ii)']:
    print('in E: %-45s %d' % (q, E.count(q)))
