# For the lines of my part that the revision changed: what was taken out and what was put in (word level).
import difflib, re
old = open('../r866/result.as-returned.md').read().split('\n')
new = open('../r866/result.as-at-second-look.md').read().split('\n')
keys = ['**Fact X14', '**Lemma S866 (S', '- (a) S', '- (b) If neither', '- (c) If both', '- (d) If B', '**Theorem R866 (', '**Corollary', '**Proof of Fact X14', '**Proof of Lemma S866.', '*(b).*', '*(c).*', '*(d).*', '**Proof of Theorem R866.', '**Proof of the Corollary',
        '| Lemma S866 (a)', '| the count 16', '| Lemma S866 (b)', '| Lemma S866 (c)', '| Lemma S866 (d)', '| Fact X14', '| T14', '| T20', '| Theorem R866: \\|S', '| Theorem R866: E', '3. **Lemma S866 (c)']
for k in keys:
    o = [l for l in old if l.startswith(k)]
    n = [l for l in new if l.startswith(k)]
    if len(o) != 1 or len(n) < 1:
        print('KEY', k, ': old', len(o), 'new', len(n)); continue
    n = n[0]; o = o[0]
    if o == n:
        print('SAME  ', k); continue
    sm = difflib.SequenceMatcher(None, o.split(' '), n.split(' '), autojunk=False)
    print('CHANGED', k)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('    ', tag, '| OUT:', ' '.join(o.split(' ')[i1:i2])[:300], '| IN:', ' '.join(n.split(' ')[j1:j2])[:420])
# every line of the text as returned: is it still there word for word?
gone = [l for l in old if l.strip() and l not in new]
print('lines of the text as returned that are no longer there word for word:', len(gone))
for l in gone:
    print('   ', l[:90])
