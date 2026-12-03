# Cuts the statement-level units out of both copies of role N's text and compares them.
# Units: title, head paragraph, part 0 item 1, the definitions of part 1 ("Mine, for this text" and the formula lines),
# and in part 2 every statement head (Lemma, Proposition, Theorem, Remark) split into: name, "Given" line, body,
# and every following line (clause, formula, table row) up to the next statement head.
import re, sys, difflib
B = '/home/agent3/lean/lift-check/even/below/n1/'
OLD = open(B + 'result.as-at-second-look.md', encoding='utf-8').read().split('\n')
NEW = open(B + 'result.final.md', encoding='utf-8').read().split('\n')

HEAD = re.compile(r'^\*\*((?:Lemma|Proposition|Theorem|Remark) N\d*)\b')

def units(lines):
    u = {}
    order = []
    def put(k, v):
        n = 1
        kk = k
        while kk in u:
            n += 1
            kk = '%s #%d' % (k, n)
        u[kk] = v
        order.append(kk)
    part = None
    cur = None
    sub = 0
    for i, ln in enumerate(lines):
        if ln.startswith('# '):
            put('TITLE', ln); continue
        if ln.startswith('**Proved here'):
            put('HEAD paragraph', ln); continue
        m = re.match(r'^## (\d+)\.', ln)
        if m:
            part = int(m.group(1)); cur = None; continue
        if part == 0 and ln.startswith('1. **The statement.**'):
            put('part 0 item 1', ln); continue
        if part == 1 and ln.strip():
            put('part 1 / ' + ln.strip()[:28], ln); continue
        if part == 2:
            if not ln.strip():
                continue
            h = HEAD.match(ln)
            if h:
                cur = h.group(1); sub = 0
                # split head line: name (bold), Given (first italic segment that starts with Given), body
                g = re.search(r'\*Given.*?[^\\*]\*(?=\s|$)', ln)
                if cur.startswith('Theorem'):
                    # the Given of Theorem N is long and has quotes with asterisks escaped; cut up to "* Let m₀"
                    j = ln.find('.* Let m₀')
                    g2 = ln.find('*Given')
                    if j > 0 and g2 > 0:
                        put(cur + ' / Given', ln[g2:j + 2])
                        put(cur + ' / body', ln[:g2] + ln[j + 2:])
                        continue
                if g:
                    put(cur + ' / Given', g.group(0))
                    put(cur + ' / body', ln[:g.start()] + ln[g.end():])
                else:
                    put(cur + ' / body', ln)
                continue
            if cur is None:
                put('part 2 / ' + ln.strip()[:20], ln); continue
            sub += 1
            c = re.match(r'^\s*- (\*\*)?\(([ivxabc0-9]+)\)', ln)
            if c:
                put('%s / clause (%s)' % (cur, c.group(2)), ln)
            elif ln.startswith('|'):
                put('%s / table row %s' % (cur, ln.split('|')[1].strip()[:22]), ln)
            else:
                put('%s / line %s' % (cur, ln.strip()[:24]), ln)
    return u, order

uo, oo = units(OLD)
un, on = units(NEW)
print('units cut: old %d, new %d' % (len(uo), len(un)))
print('names only in old:', [k for k in oo if k not in un])
print('names only in new:', [k for k in on if k not in uo])

NUM = re.compile(r'(?<![\w.])\d[\d ]*(?:\.\d+)?(?:e-?\d+)?')
def nums(s):
    return sorted(x.strip() for x in NUM.findall(s))

def clauses(s):
    # split after ". " "; " ": " keeping the delimiters, for a readable diff
    return [x for x in re.split(r'(?<=[.;:)])\s+', s) if x]

same = 0
changed = []
for k in on:
    if k in uo:
        if uo[k] == un[k]:
            same += 1
        else:
            changed.append(k)
print('units the same word for word: %d; changed: %d' % (same, len(changed)))
for k in changed:
    print('\n==== CHANGED: %s' % k)
    a, b = clauses(uo[k]), clauses(un[k])
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        print('  OLD: ' + ' '.join(a[i1:i2]))
        print('  NEW: ' + ' '.join(b[j1:j2]))
    na, nb = nums(uo[k]), nums(un[k])
    from collections import Counter
    ca, cb = Counter(na), Counter(nb)
    gone = list((ca - cb).elements()); came = list((cb - ca).elements())
    print('  numbers gone: %s' % gone)
    print('  numbers new : %s' % came)
# the units that carry statements proper (not remarks): were any of them changed?
core = [k for k in changed if not k.startswith('Remark') and not k.startswith('part 0') and k not in ('TITLE', 'HEAD paragraph')]
print('\nchanged units outside remarks, title, head and part 0:', core)
# part 3 (proofs): the same?
def part(lines, n):
    out = []; on_ = False
    for ln in lines:
        m = re.match(r'^## (\d+)\.', ln)
        if m:
            on_ = (int(m.group(1)) == n)
            continue
        if on_:
            out.append(ln)
    return out
for n in range(0, 10):
    a, b = part(OLD, n), part(NEW, n)
    d = sum(1 for x in difflib.unified_diff(a, b, lineterm='', n=0) if x[:1] in '+-' and x[:3] not in ('+++', '---'))
    print('part %d: %d lines old, %d new, %d changed lines in the line diff' % (n, len(a), len(b), d))
