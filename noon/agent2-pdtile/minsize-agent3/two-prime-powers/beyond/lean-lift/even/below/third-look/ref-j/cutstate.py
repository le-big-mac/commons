# Cuts the numbered statements, clauses, "Given" lines and constants out of both copies and compares them.
import re, sys, difflib, hashlib
OLD = '/home/agent3/lean/lift-check/even/below/j/result.as-at-second-look.md'
NEW = '/home/agent3/lean/lift-check/even/below/j/result.final.md'

def load(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def sections(txt):
    # split on "## N." heads; return dict head -> list of lines (paragraphs)
    out = {}
    cur = 'HEAD'
    out[cur] = []
    for line in txt.split('\n'):
        m = re.match(r'^## (\d+)\.', line)
        if m:
            cur = 'S' + m.group(1)
            out[cur] = []
        out[cur].append(line)
    return out

def sents(par):
    # crude sentence split: at ". " / ".) " / ": " followed by capital or bracket; keep it simple
    parts = re.split(r'(?<=[.!?:;])\s+(?=[A-Z(*\"“\[|`0-9−-])', par)
    return [p for p in parts if p.strip()]

def label(line):
    s = line.strip()
    m = re.match(r'^\*\*(Lemma J1|Theorem J|Corollary J5|Remark J6|Remark J7|Remark R|Proof of [^.*]+|Two facts[^*]*|Test \d[^*]*|The counter|After the second looks[^*]*)', s)
    if m:
        return m.group(1)
    m = re.match(r'^- \*\*\((J\d)\)\*\*', s)
    if m:
        return '(' + m.group(1) + ')'
    m = re.match(r'^- \(([ivabc]+)\)', s)
    if m:
        return '(' + m.group(1) + ')'
    m = re.match(r'^\((F\d)\)', s)
    if m:
        return '(' + m.group(1) + ')'
    m = re.match(r'^\*\((J\d)\)\.\*', s)
    if m:
        return 'proof ' + m.group(1)
    m = re.match(r'^\(([a-e])\) ', s)
    if m:
        return 'J1 proof (' + m.group(1) + ')'
    return None

def units(seclines):
    # each nonempty line is a unit; give it a running label "parent / own"
    res = []
    parent = ''
    for ln in seclines:
        if not ln.strip():
            continue
        lab = label(ln)
        if lab and (lab.startswith('Lemma') or lab.startswith('Theorem') or lab.startswith('Corollary') or lab.startswith('Remark') or lab.startswith('Proof') or lab.startswith('Two facts')):
            parent = lab
        res.append((parent, lab or '', ln))
    return res

def main():
    o, n = load(OLD), load(NEW)
    print('sha256 old', hashlib.sha256(o.encode()).hexdigest())
    print('sha256 new', hashlib.sha256(n.encode()).hexdigest())
    so, sn = sections(o), sections(n)
    print('sections old', {k: len(v) for k, v in so.items()})
    print('sections new', {k: len(v) for k, v in sn.items()})
    for sec in ['HEAD', 'S2', 'S3']:
        uo, un = units(so[sec]), units(sn[sec])
        lo = [u[2] for u in uo]
        lnn = [u[2] for u in un]
        print('\n==== section', sec, ': units old', len(lo), 'new', len(lnn), 'identical units', len(set(lo) & set(lnn)))
        sm = difflib.SequenceMatcher(None, lo, lnn, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                for k in range(i1, i2):
                    print('  SAME   [%s | %s] %s...' % (uo[k][0], uo[k][1], uo[k][2][:60].replace('\n', ' ')))
                continue
            print('  -- %s: old units %d..%d, new units %d..%d' % (tag, i1, i2, j1, j2))
            olds = []
            for k in range(i1, i2):
                olds += sents(uo[k][2])
            news = []
            for k in range(j1, j2):
                news += sents(un[k][2])
            labs = sorted(set([uo[k][0] + ' | ' + uo[k][1] for k in range(i1, i2)] + [un[k][0] + ' | ' + un[k][1] for k in range(j1, j2)]))
            print('     labels:', labs)
            sm2 = difflib.SequenceMatcher(None, olds, news, autojunk=False)
            nsame = 0
            for t2, a1, a2, b1, b2 in sm2.get_opcodes():
                if t2 == 'equal':
                    nsame += a2 - a1
                    continue
                for k in range(a1, a2):
                    print('     OLD: ' + olds[k])
                for k in range(b1, b2):
                    print('     NEW: ' + news[k])
                print('     ..')
            print('     (sentences unchanged inside these units: %d)' % nsame)
    # the "Given" lines: every *Given ...* stretch
    def givens(txt):
        return re.findall(r'\*Given:?\*?[^\n]*?(?=\*\s*Let|\* Let|\*\s*$|\n)', txt)
    def givens2(txt):
        res = []
        for line in txt.split('\n'):
            for m in re.finditer(r'\*Given:', line):
                st = m.start()
                # to the closing star of this italic stretch: first "*" that is followed by space+capital or end, after st+1
                rest = line[st + 1:]
                m2 = re.search(r'\*(?= |$)', rest)
                en = m2.start() if m2 else len(rest)
                res.append(rest[:en])
        return res
    go, gn = givens2(o), givens2(n)
    print('\n==== "Given" stretches: old', len(go), 'new', len(gn))
    for g in gn:
        print('  NEW-GIVEN %s : %s' % ('same as old' if g in go else 'CHANGED OR NEW', g[:110]))
    for g in go:
        if g not in gn:
            print('  OLD-GIVEN not in new: ' + g)
    for g in gn:
        if g not in go:
            print('  NEW-GIVEN whole: ' + g)
    # constants of the statements: every number with a decimal point or of 4+ digits in section 2
    def nums(lines):
        t = '\n'.join(lines)
        return re.findall(r'\d+\.\d+|\d{4,}', t)
    from collections import Counter
    co, cn = Counter(nums(so['S2'])), Counter(nums(sn['S2']))
    print('\n==== numbers in section 2: old distinct', len(co), 'new distinct', len(cn))
    print('  in old only:', sorted(set(co) - set(cn)))
    print('  in new only:', sorted(set(cn) - set(co)))
    ch = {k: (co[k], cn[k]) for k in co if k in cn and co[k] != cn[k]}
    print('  counts changed (old, new):', ch)
    co, cn = Counter(nums(so['S3'])), Counter(nums(sn['S3']))
    print('==== numbers in section 3: in old only', sorted(set(co) - set(cn)), 'in new only', sorted(set(cn) - set(co)))
    # the three things the round takes: J1 (i), (F2), evenness in (J3), with proofs
    def grab(txt, start, end):
        i = txt.index(start)
        j = txt.index(end, i)
        return txt[i:j]
    pieces = [
        ('Lemma J1 statement whole', '**Lemma J1 (the heavy step', '**Theorem J (the joined'),
        ('(F1),(F2)', '**Two facts used throughout.**', '**Proof of Lemma J1.**'),
        ('Proof of Lemma J1', '**Proof of Lemma J1.**', '**Proof of Theorem J.**'),
        ('Theorem J head and Given', '**Theorem J (the joined', '- **(J2)**'),
        ('(J2) statement', '- **(J2)**', '- **(J3)**'),
        ('(J3) statement first paragraph', '- **(J3)**', '  So, given Theorem V (a), the number'),
        ('(J3) second paragraph + table + "The table should take"', '  So, given Theorem V (a), the number', '- **(J4)**'),
        ('(J4) statement', '- **(J4)**', '**Corollary J5'),
        ('Corollary J5 whole', '**Corollary J5', '**Remark J6'),
        ('Remark J6 whole', '**Remark J6', '**Remark J7'),
        ('Remark J7 whole', '**Remark J7', '**Remark R'),
        ('Remark R statement', '**Remark R', '## 3. The proofs'),
        ('Proof of Theorem J whole (J2, J3 with evenness, J4)', '**Proof of Theorem J.**', '**Proof of Corollary J5.**'),
        ('Proof of Corollary J5', '**Proof of Corollary J5.**', '**Proof of Remark J7**'),
        ('Proof of Remark J7', '**Proof of Remark J7**', '**Proof of Remark R.**'),
        ('Proof of Remark R', '**Proof of Remark R.**', '## 4. The tests'),
        ('part 1 whole', '## 1. Setting and words', '## 2. The statements'),
    ]
    print('\n==== pieces, old against new')
    for name, a, b in pieces:
        po, pn = grab(o, a, b), grab(n, a, b)
        print('  %-62s %s  (old %d chars, new %d chars)' % (name, 'IDENTICAL' if po == pn else 'CHANGED', len(po), len(pn)))

main()
