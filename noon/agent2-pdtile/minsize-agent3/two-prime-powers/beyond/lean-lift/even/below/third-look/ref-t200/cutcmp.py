# Cuts the statements, their clauses, constants and "Given" lines out of both copies of T200 and compares them.
import re, sys, difflib, hashlib
D = '/home/agent3/lean/lift-check/even/below/t200/'
old = open(D + 'result.as-at-second-look.md', encoding='utf-8').read()
new = open(D + 'result.final.md', encoding='utf-8').read()
print('sha256 final', hashlib.sha256(new.encode('utf-8')).hexdigest())
print('sha256 old  ', hashlib.sha256(old.encode('utf-8')).hexdigest())

def part(t, a, b):
    i = t.index(a)
    j = t.index(b, i)
    return t[i:j]

def sentences(p):
    # a rough cut at "; " and ". " keeps pieces short enough to show
    return [s for s in re.split(r'(?<=[.;:])\s+', p) if s.strip()]

def show(name, o, n):
    if o == n:
        print('SAME   ', name, '(%d characters)' % len(n))
        return
    print('CHANGED', name, '(%d -> %d characters)' % (len(o), len(n)))
    so, sn = sentences(o), sentences(n)
    sm = difflib.SequenceMatcher(None, so, sn, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        for s in so[i1:i2]:
            print('   - ' + s)
        for s in sn[j1:j2]:
            print('   + ' + s)

# 1. the first sentence (the bold paragraph), cut into its statements
fo = old.split('\n')[2]
fn = new.split('\n')[2]
def cut_first(f):
    a = f.index('(I\\*) GIVEN')
    b = f.index('(I°) GIVEN')
    c = f.index('NOT proved:')
    d = f.index('No signing was counted')
    e = f.index('Written by one fresh instance')
    return {'first sentence, head': f[:a], 'first sentence, (I*)': f[a:b], 'first sentence, (I°)': f[b:c],
            'first sentence, NOT proved': f[c:d], 'first sentence, plan numbers': f[d:e], 'first sentence, readings': f[e:]}
co, cn = cut_first(fo), cut_first(fn)
for k in cn:
    show(k, co[k], cn[k])

# 2. part 2, line by line: heads, Given (1), (2), (3*), (4), the sentence after, (a), (b), (c), (I°) ...
po = part(old, '## 2. Theorem T200', '## 3. The proof').split('\n')
pn = part(new, '## 2. Theorem T200', '## 3. The proof').split('\n')
po = [l for l in po if l.strip()]
pn = [l for l in pn if l.strip()]
print('part 2: lines', len(po), len(pn))
def label(l):
    m = re.match(r'^(\*\*Theorem T200 \(I..?\)|- \*\(\d.?.?\)|\*No numbered hypothesis|Let n be odd\. \*\*\(a\)\*\*|\*\*\(c\)\*\*|- \*[^*]{1,40}\*|\*\*Which numbers differ|\*With os|And every multiset|- No size|X.{0,3}\(\d+\)|r = \d+)', l)
    return (m.group(0) if m else l[:40])
if len(po) == len(pn):
    for i, (a, b) in enumerate(zip(po, pn)):
        show('part 2 line %d [%s]' % (i, label(b)), a, b)
else:
    for l in difflib.unified_diff(po, pn, lineterm='', n=0):
        print(l[:300])

# 3. part 3, the proof steps
qo = [l for l in part(old, '## 3. The proof', '## 4. The program').split('\n') if l.strip()]
qn = [l for l in part(new, '## 3. The proof', '## 4. The program').split('\n') if l.strip()]
print('part 3: lines', len(qo), len(qn))
for i, (a, b) in enumerate(zip(qo, qn)):
    show('part 3 line %d [%s]' % (i, b[:28]), a, b)

# 4. part 0, the table of item 1 and items 1 to 5
to = part(old, '1. **Both statements close', '6. **For a reader')
tn = part(new, '1. **Both statements close', '6. **For a reader')
show('part 0, items 1 to 5 with the table', to, tn)

# 5. every number of the two copies
num = re.compile(r'\d+(?:\.\d+)?')
from collections import Counter
no, nn = Counter(num.findall(old)), Counter(num.findall(new))
gone = sorted(k for k in no if k not in nn)
print('numbers of the copy as at the second looks that stand nowhere in the final text:', gone)
big = [k for k in no if len(k.replace('.', '')) >= 5]
print('numbers of five or more digits as at the second looks:', len(big), '; of them not in the final text:', [k for k in big if k not in nn])
fresh = sorted((k for k in nn if k not in no), key=lambda s: (len(s), s))
print('numbers of the final text that stand nowhere in the copy as at the second looks (%d):' % len(fresh))
print('  ', fresh)
less = sorted(k for k in no if nn[k] < no[k] and k in nn and len(k) >= 5)
print('numbers (5+ characters) that stand in fewer places than before:', [(k, no[k], nn[k]) for k in less])
