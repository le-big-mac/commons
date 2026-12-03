# Cuts statement-level lines out of both copies and compares them.
import re, sys, difflib
B = '/home/agent3/lean/lift-check/even/below/l2b/'
old = open(B + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
new = open(B + 'result.final.md', encoding='utf-8').read().split('\n')

def section_of(lines):
    sec = []
    cur = 'head'
    for l in lines:
        if l.startswith('## ') or l.startswith('### '):
            cur = l.strip()
        sec.append(cur)
    return sec

PAT = [
    r'^\*\*Proved here',                    # head sentence (holds the GIVEN)
    r'^\*The largest counts', r'^\*The table', r'^\*The constants', r'^\*A row\*',
    r'^\*\*Theorem L', r'^- \*\(G[1-4]\)', r'^\*No numbered hypothesis', r'^- \*\*\([abc]\)',
    r'^With T200', r'^\*With T200',
    r'^In the words of part 1', r'^\*Numbers for every size', r'^\*The step', r'^  \*\*\(even m\)',
    r'^\*Monotony', r'^\*The three parts', r'^\*Facts used',
    r'^  M\(m', r'^\*\*Each family function', r'^\*The bound', r'^\*The cap', r'^  a_X', r'^  \*\*S', r'^  \*\*J',
    r'^\|', r'^- E[a-g]:', r'^- O[a-e][12]?:', r'^\*\*The cover',
    r'^Let m > 600', r'^\*Constants for all sizes', r'^\*Two estimates',
    r'^- \*\*\(', r'^  - \*\(f', r'^\*\*Odd m', r'^\*\*Even m', r'^So for every m > 600', r'^So every row',
    r'^For even m > 200',
]
def is_stmt(l):
    return any(re.search(p, l) for p in PAT)

so, sn = section_of(old), section_of(new)
O = [(s, l) for s, l in zip(so, old) if is_stmt(l)]
N = [(s, l) for s, l in zip(sn, new) if is_stmt(l)]
print('statement-level lines cut: as at second look', len(O), '; final', len(N))
oset = set(l for _, l in O)
nset = set(l for _, l in N)
print('lines of the final cut that do not stand word for word in the second-look cut:', len([1 for _, l in N if l not in oset]))
print('lines of the second-look cut that do not stand word for word in the final cut:', len([1 for _, l in O if l not in nset]))

def words(s):
    return re.findall(r'\S+', s)

for s, l in N:
    if l in oset:
        continue
    # nearest old line
    best = max(O, key=lambda t: difflib.SequenceMatcher(None, t[1][:400], l[:400]).ratio())
    print('\n=== CHANGED in', s, '::', l[:60].replace('\n', ' '))
    a, b = words(best[1]), words(l)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        ctxa = ' '.join(a[max(0, i1 - 6):i1])
        print('  [' + tag + '] after "...' + ctxa + '"')
        print('     OLD: ' + ' '.join(a[i1:i2]))
        print('     NEW: ' + ' '.join(b[j1:j2]))

# every sentence with "Given" outside the cut, both copies
def given_sents(lines):
    out = []
    for l in lines:
        for m in re.finditer(r'(GIVEN:|Given:|\*Given:\*)', l):
            st = m.start()
            out.append(l[st:st + 220])
    return out
go, gn = given_sents(old), given_sents(new)
print('\n"Given:" places: second look', len(go), '; final', len(gn))
for g in gn:
    if g not in go:
        print('  NEW or CHANGED Given place:', g)
for g in go:
    if g not in gn:
        print('  GONE Given place:', g)

# the net: every line of parts 1 to 3.4 that differs
def part(lines, sec):
    return [l for s, l in zip(sec, lines) if re.match(r'^(## [123]\.|### 3\.)', s)]
po, pn = part(old, so), part(new, sn)
print('\nlines of parts 1 to 3.4: second look', len(po), '; final', len(pn))
d = [x for x in difflib.unified_diff(po, pn, lineterm='', n=0) if not x.startswith(('---', '+++', '@@'))]
print('differing lines in parts 1 to 3.4 (both signs):', len(d))
for x in d:
    if x.startswith('+'):
        print('  + ' + x[1:80])

# numbers of statement-level lines: decimals in both cuts
dec = lambda L: sorted(set(re.findall(r'\d+\.\d{3,}', ' '.join(l for _, l in L))))
do_, dn_ = dec(O), dec(N)
print('\ndecimals in the cut: second look', len(do_), '; final', len(dn_), '; gone:', [x for x in do_ if x not in dn_], '; new:', [x for x in dn_ if x not in do_])
# output blocks (``` ... ```) equal?
def blocks(lines):
    out, cur, inside = [], [], False
    for l in lines:
        if l.startswith('```'):
            if inside:
                out.append('\n'.join(cur)); cur = []
            inside = not inside
        elif inside:
            cur.append(l)
    return out
bo, bn = blocks(old), blocks(new)
print('quoted output blocks: second look', len(bo), '; final', len(bn), '; equal in order:', bo == bn)
