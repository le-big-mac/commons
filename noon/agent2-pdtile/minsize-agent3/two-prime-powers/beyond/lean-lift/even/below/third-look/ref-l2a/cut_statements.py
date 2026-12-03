# Cuts statement-level units out of both copies of text a (Theorem L) and compares them.
# Units: title; the sentences of the head paragraph; every line of parts 1, 2, 3.1 to 3.6 (definitions, "Given" lines,
# clauses, facts, claims, table rows, constants); every sentence elsewhere that holds "Given"/"GIVEN"/"given";
# every decimal, fraction and long integer of parts 1 to 3.6 (as multisets).
import re, sys, difflib, collections
OLD = '/home/agent3/lean/lift-check/even/below/l2a/result.as-at-second-look.md'
NEW = '/home/agent3/lean/lift-check/even/below/l2a/result.final.md'
def load(p):
    return open(p, encoding='utf-8').read().split('\n')
def parts(lines):
    # map heading -> list of lines
    d = collections.OrderedDict(); cur = 'title+head'; d[cur] = []
    for ln in lines:
        m = re.match(r'^(#{2,3}) (.*)$', ln)
        if m:
            cur = m.group(2).strip(); d[cur] = []
        else:
            if ln.strip(): d[cur].append(ln)
    return d
def sentences(s):
    out = re.split(r'(?<=[.;:∎])\s+(?=[A-Z*`(“"0-9])', s)
    return [x.strip() for x in out if x.strip()]
def wdiff(a, b):
    aw, bw = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
    res = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            ctxa = ' '.join(aw[max(0, i1-6):i1])
            res.append((tag, ctxa, ' '.join(aw[i1:i2]), ' '.join(bw[j1:j2])))
    return res
old, new = load(OLD), load(NEW)
po, pn = parts(old), parts(new)
print('headings old:', len(po), 'new:', len(pn))
ho = [h for h in po]; hn = [h for h in pn]
for a, b in zip(ho, hn):
    if a != b: print('HEADING CHANGED:\n  -', a, '\n  +', b)
stmt_parts = [h for h in hn if re.match(r'^(1\.|2\.|3\.)', h)]
print('statement parts:', stmt_parts)
nchg = 0
for h in ['title+head'] + stmt_parts:
    a = po.get(h); b = pn.get(h)
    if a is None:
        print('PART MISSING IN OLD:', h); continue
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        nchg += 1
        print('\n=== part "%s": %s old lines %d-%d, new lines %d-%d' % (h, tag, i1, i2, j1, j2))
        for k in range(max(i2 - i1, j2 - j1)):
            la = a[i1 + k] if i1 + k < i2 else ''
            lb = b[j1 + k] if j1 + k < j2 else ''
            print('  line starts:', (lb or la)[:90].replace('\n', ' '))
            for tg, ctx, x, y in wdiff(la, lb):
                print('    [%s] after "…%s"\n       - %s\n       + %s' % (tg, ctx, x, y))
print('\nchanged line groups in title, head, parts 1 to 3.6:', nchg)
# numbers in parts 1 to 3.6
numre = re.compile(r'\d+\.\d+|\d+/\d+|\d{3,}')
def nums(p):
    c = collections.Counter()
    for h in stmt_parts:
        for ln in p[h]:
            for x in numre.findall(ln): c[x] += 1
    return c
no, nn = nums(po), nums(pn)
print('\nnumbers of parts 1 to 3.6: old %d (distinct %d), new %d (distinct %d)' % (sum(no.values()), len(no), sum(nn.values()), len(nn)))
print('  gone or fewer:', {k: (no[k], nn[k]) for k in no if no[k] > nn[k]})
print('  new or more  :', {k: (no[k], nn[k]) for k in nn if nn[k] > no[k]})
# bold constants of part 3.5
def bolds(p, h):
    return re.findall(r'\*\*([^*]+)\*\*', '\n'.join(p[h]))
for h in stmt_parts:
    bo, bn = bolds(po, h), bolds(pn, h)
    print('bold strings of part "%s": old %d, new %d, equal as lists: %s' % (h[:30], len(bo), len(bn), bo == bn))
# sentences elsewhere with "Given"
def given_sents(p):
    s = []
    for h in p:
        if h in stmt_parts or h == 'title+head': continue
        for ln in p[h]:
            for se in sentences(ln):
                if re.search(r'[Gg]iven|GIVEN', se): s.append((h[:25], se))
    return s
go, gn = given_sents(po), given_sents(pn)
so = set(x[1] for x in go); sn = set(x[1] for x in gn)
print('\nsentences with "given" outside parts 1 to 3.6 and the head: old %d, new %d; only old %d; only new %d' % (len(go), len(gn), len(so - sn), len(sn - so)))
for h, se in go:
    if se not in sn: print('  - [%s] %s' % (h, se[:600]))
for h, se in gn:
    if se not in so: print('  + [%s] %s' % (h, se[:600]))
