# cutstmts.py -- cut the title, the head, every block of part 2 (statements, clauses, functions, remarks),
# every "Given" line anywhere, and the numeric constants of these, out of both copies; compare.
import re, sys, difflib, collections
D = '/home/agent3/lean/lift-check/even/below/sa/'
OLD = open(D + 'result.as-at-second-look.md', encoding='utf-8').read()
NEW = open(D + 'result.final.md', encoding='utf-8').read()

def blocks(text):
    """title, head, and the blocks of part 2, each (label, body)"""
    lines = text.split('\n')
    out = []
    out.append(('TITLE', lines[0]))
    # head: first nonempty paragraph after the title
    i = 1
    while not lines[i].strip():
        i += 1
    out.append(('HEAD', lines[i]))
    a = next(k for k, l in enumerate(lines) if l.startswith('## 2.'))
    b = next(k for k, l in enumerate(lines) if l.startswith('## 3.'))
    cur = None
    for l in lines[a + 1:b]:
        if not l.strip():
            continue
        m = re.match(r'^\*\*((?:Lemma|Proposition|Theorem|Remark) A?\w+|Two footings)', l)
        m2 = re.match(r'^- \*?\*?(\([0ivxabcd0-9]+\)|Direct|T_C|T_J)', l)
        if m:
            cur = m.group(1)
            out.append((cur, l))
        elif m2:
            out.append(((cur or '?') + ' ' + m2.group(1), l))
        else:
            out.append(((cur or '?') + ' [line: ' + l.strip()[:40] + ']', l))
    return out

def words(s):
    return s.split()

def show(label, o, n):
    wo, wn = words(o), words(n)
    sm = difflib.SequenceMatcher(None, wo, wn, autojunk=False)
    print('=== CHANGED:', label)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        c1 = ' '.join(wo[max(0, i1 - 8):i1])
        c2 = ' '.join(wo[i2:i2 + 8])
        print('   ...', c1)
        print('   OLD: [' + ' '.join(wo[i1:i2]) + ']')
        print('   NEW: [' + ' '.join(wn[j1:j2]) + ']')
        print('   ...', c2)
        print()

bo, bn = blocks(OLD), blocks(NEW)
lo, ln = [x[0] for x in bo], [x[0] for x in bn]
print('blocks old, new:', len(bo), len(bn))
do = collections.OrderedDict(); dn = collections.OrderedDict()
for k, v in bo:
    do.setdefault(k, []).append(v)
for k, v in bn:
    dn.setdefault(k, []).append(v)
same = 0; changed = []
for k in dn:
    if k not in do:
        print('=== NEW BLOCK (no old block of this label):', k); print('   ', ' | '.join(dn[k])[:3000]); print()
        continue
    if do[k] == dn[k]:
        same += 1
    else:
        changed.append(k)
        show(k, ' '.join(do[k]), ' '.join(dn[k]))
for k in do:
    if k not in dn:
        print('=== OLD BLOCK GONE:', k); print('   ', ' | '.join(do[k])[:3000]); print()
print('labels unchanged:', same, ' changed:', len(changed), changed)
print('labels all (new):', list(dn.keys()))

# "Given" lines anywhere in the text
def givens(text):
    t = text
    g = []
    for m in re.finditer(r'\*Given:\*?(.*?)(?=\*It does not reach|\*\s+(?:Let|For every|For each)|\.\*|$)', t, flags=re.M):
        g.append(m.group(0).strip())
    return g
go, gn = givens(OLD), givens(NEW)
print('\n"Given" lines: old', len(go), 'new', len(gn))
so, sn = set(go), set(gn)
for x in gn:
    if x not in so:
        print('  NEW or CHANGED Given:', x[:1500]); print()
for x in go:
    if x not in sn:
        print('  OLD Given gone or changed:', x[:1500]); print()

# numeric constants of title, head and part 2
def nums(bl):
    c = collections.Counter()
    for k, v in bl:
        for x in re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?:·10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+|·10\^\(−\d+\))?', v):
            c[x] += 1
    return c
no, nn = nums(bo), nums(bn)
print('\nnumbers in title, head, part 2: gone or fewer:', sorted((k, no[k], nn[k]) for k in no if nn[k] < no[k]))
print('numbers new or more:', sorted((k, no[k], nn[k]) for k in nn if nn[k] > no[k]))
