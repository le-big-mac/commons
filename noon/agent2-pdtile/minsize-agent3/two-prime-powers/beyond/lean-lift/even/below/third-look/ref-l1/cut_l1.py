# Point 1 of the brief: cut every numbered statement, clause, constant and "Given" line out of both copies and compare.
import re, hashlib, difflib, sys
D = '/home/agent3/lean/lift-check/even/below/l1/'
OLD = open(D + 'result.as-at-second-look.md', encoding='utf-8').read()
NEW = open(D + 'result.final.md', encoding='utf-8').read()
print('sha256 final:', hashlib.sha256(NEW.encode('utf-8')).hexdigest())
print('sha256 as at second look:', hashlib.sha256(OLD.encode('utf-8')).hexdigest())

def part(text, a, b):
    i = text.index('\n## ' + a); j = text.index('\n## ' + b)
    return text[i:j]

def units(text):
    """part 2 cut into labelled units: head of each statement (its Given apart), each clause line, table rows, paragraphs."""
    p2 = part(text, '2.', '3.')
    out = []; cur = 'part 2 head'; n = 0
    for line in p2.split('\n'):
        s = line.strip()
        if not s or s.startswith('## '):
            continue
        m = re.match(r'\*\*(Statement \d+|Remark V|For a text that takes Statements 1, 2 and 6)', s)
        m2 = re.match(r'\*Remark V, three lines', s)
        if m:
            cur = m.group(1); n = 0
            # the Given part of the head, apart
            g = re.search(r'\*Given:.*?\*(?=\s|$)', s)
            if cur.startswith('Statement') and g:
                out.append((cur + ' / Given', g.group(0)))
                rest = s.replace(g.group(0), '<GIVEN>')
                out.append((cur + ' / head and what follows the Given', rest))
            else:
                out.append((cur + ' / head', s))
            continue
        if m2:
            cur = 'Remark V (added lines)'; out.append((cur + ' / head', s)); continue
        c = re.match(r'-\s*\((\w+′?)\)', s)
        if c:
            out.append((cur + ' / (' + c.group(1) + ')', s)); continue
        n += 1
        out.append((cur + ' / other line %d' % n, s))
    return out

uo = units(OLD); un = units(NEW)
do = dict(uo); dn = dict(un)
print('units in part 2: as at the second looks %d, final %d' % (len(uo), len(un)))
assert len(do) == len(uo) and len(dn) == len(un), 'labels not unique'
NUM = re.compile(r'\d+(?:\.\d+)?')
def words(s): return s.split(' ')
chg = 0
for lab in [l for l, _ in un] + [l for l, _ in uo if l not in dn]:
    a = do.get(lab); b = dn.get(lab)
    if a == b:
        continue
    chg += 1
    print('\n=== CHANGED UNIT:', lab)
    if a is None:
        print('  only in the final (%d words):' % len(words(b))); print('  + ' + b); continue
    if b is None:
        print('  only as at the second looks:'); print('  - ' + a); continue
    sm = difflib.SequenceMatcher(None, words(a), words(b), autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('  [%s]' % tag)
            print('    - ' + ' '.join(words(a)[max(0, i1 - 6):i2 + 6]))
            print('    + ' + ' '.join(words(b)[max(0, j1 - 6):j2 + 6]))
    na = sorted(NUM.findall(a)); nb = sorted(NUM.findall(b))
    if na != nb:
        from collections import Counter
        ca = Counter(na); cb = Counter(nb)
        print('  numbers gone:', sorted((ca - cb).elements()), ' numbers new:', sorted((cb - ca).elements()))
    else:
        print('  numbers: the same multiset')
print('\nunits changed or new in part 2:', chg, '; unchanged:', sum(1 for l in dn if do.get(l) == dn[l]))

# every "Given" in the whole text
def givens(text):
    flat = text
    g = re.findall(r'\*Given:[^\n]*?\*(?=\s|$)', flat)
    g += re.findall(r'Given also:[^.)]*[.)]', flat)
    g += re.findall(r'\*Statement 6 is given, by program:.*?\*(?=\s|$)', flat)
    g += re.findall(r'(?<=\. )Given: the definitions[^.]*\.', flat)
    g += re.findall(r'\(The share by the weights; given[^)]*\)', flat)
    return g
go = givens(OLD); gn = givens(NEW)
print('\n"Given" pieces: as at the second looks %d, final %d' % (len(go), len(gn)))
for x in gn:
    print('  %s  %s' % ('same   ' if x in go else 'NEW/CHG', x[:150].replace('\n', ' ')))
for x in go:
    if x not in gn:
        print('  GONE     %s' % x[:400])

# part 0, "What is proved" (the short copies of the statements) and the lines of the title and first sentence
def proved(text):
    i = text.index('**What is proved**'); j = text.index('**What the proofs take from programs.**')
    return [l for l in text[i:j].split('\n') if l.strip()]
po = proved(OLD); pn = proved(NEW)
print('\npart 0, "What is proved": lines %d and %d; different lines: %d' % (len(po), len(pn), sum(1 for a, b in zip(po, pn) if a != b) + abs(len(po) - len(pn))))
lo = OLD.split('\n'); ln = NEW.split('\n')
print('title equal:', lo[0] == ln[0], '; first sentence (line 3) equal:', lo[2] == ln[2])

# constants of statements: every number in the unchanged+changed statement units and in "What is proved"
from collections import Counter
def nums_of(us):
    c = Counter()
    for l, s in us: c.update(NUM.findall(s))
    return c
co = nums_of([(l, s) for l, s in uo if l.startswith(('Statement', 'Remark'))]); cn = nums_of([(l, s) for l, s in un if l.startswith(('Statement', 'Remark'))])
print('\nnumbers in the statements and Remark V of part 2: gone', sorted((co - cn).elements()))
print('numbers new:', sorted((cn - co).elements(), key=lambda x: (len(x), x)))
co = Counter(NUM.findall('\n'.join(po))); cn = Counter(NUM.findall('\n'.join(pn)))
print('numbers in part 0 "What is proved": gone', sorted((co - cn).elements()), 'new', sorted((cn - co).elements()))

# proofs: which paragraphs of part 3 changed
def paras(text, a, b): return [l for l in part(text, a, b).split('\n') if l.strip()]
for a, b in (('3.', '4.'),):
    xo = paras(OLD, a, b); xn = paras(NEW, a, b)
    print('\npart 3 paragraphs: %d and %d' % (len(xo), len(xn)))
    for i, (p, q) in enumerate(zip(xo, xn)):
        if p != q:
            print('  paragraph %d changed: begins %r' % (i + 1, q[:60]))
