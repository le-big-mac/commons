# partdiff.py -- second look: the paragraphs of the referee's part, as returned against as at the second look, word by word.
import difflib, re, sys
old = open('/home/agent3/lean/lift-check/even/rows18/r14a/result.as-returned.md').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/rows18/r14a/result.as-at-second-look.md').read().split('\n')
heads = ['**The row.**', '**Proposition 1 ', '**Lemma I ', '**Lemma W ', '**Proof of Proposition 1.', '**Proof of Lemma I.', '**Proof of Lemma W.',
         '**(★)', 'If C has 3-split (14) or j < j_1', '*The 3-splits of C other than', '*(10,2,2), classes', '(1) j = j_1', '(2) j = j_1', '(3) j > j_1', 'So X_W ≤ 420',
         '**Theorem R ', '- (i) C not', '- (ii) C of', '**Proof of Theorem R.', '**Lemma H1 ', '**Corollary R′.']
def para(lines, h):
    c = [l for l in lines if l.startswith(h)]
    return c
def toks(s):
    return re.findall(r'\S+', s)
for h in heads:
    a, b = para(old, h), para(new, h)
    if len(b) != 1:
        print('==', h, ': paragraphs in the new text:', len(b)); continue
    if len(a) != 1:
        # as returned the paragraph may be inside a longer one
        a = [l for l in old if h.strip('*') in l][:1]
        if not a:
            print('==', h, ': not a paragraph of its own as returned'); continue
        i = a[0].index(h.strip('*')); a = [a[0][i - (2 if h.startswith('**') else 0):]]
    ta, tb = toks(a[0]), toks(b[0])
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    ch = [(tag, ' '.join(ta[i1:i2]), ' '.join(tb[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
    print('==', h, ': %d changes' % len(ch))
    for tag, x, y in ch:
        print('   %s | OLD: %s | NEW: %s' % (tag, x[:300], y[:420]))
