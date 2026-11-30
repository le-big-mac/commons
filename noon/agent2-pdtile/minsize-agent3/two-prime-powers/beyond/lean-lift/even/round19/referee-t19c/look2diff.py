# second look: for each paragraph of my part in the text as returned, what changed in the text at the second look
import difflib, re, sys
old = open('/home/agent3/lean/lift-check/even/round19/t19/result.as-returned.md').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round19/t19/result.as-at-second-look.md').read().split('\n')
newset = {}
for i, l in enumerate(new):
    newset.setdefault(l, []).append(i + 1)
starts = ['**Setting and words.**', '*New words.*', '**Given**', '- Q3:', '- N1:', '- T12:', '- β(2)', 'The setting M (Lemma K',
          '**Lemma L7', '**Lemma B19', '- (B5)', '- (B7)', '- (B11)', '- So |N(B)|', '(These are crude', '**Lemma C18', '**Lemma D19',
          '**Lemma S19', '**Theorem 1.**', '- 57346', '- 65126', '- 64982', '**Proof of Lemma L7', '**Two tools**', '*Pure powers of 5.*',
          '*A level of q', '*A full group of 7', 'The numbers.', '**Proof of Lemma B19', '*(B5).*', 'So |N_5(B)|', '*(B7).*',
          'So |N_7(B)|', '*(B11)', '*The sum:*', '**Proof of Lemma C18', '*q = 5:*', '*q = 7:*', '*q = 11', '(For 17 the structures',
          '**Proof of Lemma D19', '**Proof of Lemma S19', '- (19)', '- (a,b), a', '- (a,b,1)', '- (a,b,c), all at least', '- (a,b,c) all odd',
          'The table (`tab19.py`', '**Proof of Theorem 1.**', '**The crude lemmas B19', 'Not asserted: that the eighteen', '**The tables**']
tok = lambda s: re.findall(r'\s+|[^\s]+', s)
same = changed = 0
for i, l in enumerate(old):
    if not any(l.startswith(s) for s in starts):
        continue
    if l in newset:
        same += 1
        continue
    # best match among new lines with the same start
    key = l[:25]
    cands = [(j, m) for j, m in enumerate(new) if m[:25] == key]
    if not cands:
        print('OLD LINE %d HAS NO COUNTERPART: %s' % (i + 1, l[:80]))
        continue
    j, m = max(cands, key=lambda c: difflib.SequenceMatcher(None, l[:2000], c[1][:2000]).ratio())
    changed += 1
    a, b = tok(l), tok(m)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('--- old line %d -> new line %d : %s' % (i + 1, j + 1, l[:60]))
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            continue
        da, db = ''.join(a[a1:a2]), ''.join(b[b1:b2])
        if da.strip():
            print('   DELETED: ' + da[:700])
        if db.strip():
            print('   ADDED (%d chars): %s' % (len(db), db[:330] + (' …' if len(db) > 330 else '')))
print('paragraphs of my part unchanged:', same, ' changed:', changed)
# the table rows and the code blocks of my part
rows_old = [l for l in old if l.startswith('| (')]
rows_new = [l for l in new if l.startswith('| (')]
print('table rows as returned:', len(rows_old), ' of them standing unchanged at the second look:', sum(1 for r in rows_old if r in rows_new))
