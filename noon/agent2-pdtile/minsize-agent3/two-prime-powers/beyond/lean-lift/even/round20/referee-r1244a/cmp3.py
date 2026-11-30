# Referee: the proof of Lemma III12 against R10's proof of its Lemma III, word by word (after 10 -> 12, 38 -> 146, O10 -> O12).
import difflib, re
a = open('/home/agent3/lean/lift-check/even/rows18/r10/result.final.md').read()
b = open('/home/agent3/lean/lift-check/even/round20/r1244/result.as-returned.md').read()
pa = a[a.index('**Proof of Lemma III.**'):]
pa = pa[:pa.index('∎') + 1]
pb = b[b.index('**Proof of Lemma III12.**'):]
pb = pb[:pb.index('∎') + 1]
pa2 = pa.replace('Lemma III.', 'Lemma III12.').replace('(10)', '(12)').replace('O10', 'O12')
wa, wb = pa2.split(), pb.split()
sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
print("words: R10's proof", len(wa), "; this text's proof", len(wb), "; ratio %.3f" % sm.ratio())
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print(tag.upper(), "| R10:", ' '.join(wa[i1:i2]), "| here:", ' '.join(wb[j1:j2]))
# the statements
sa = a[a.index('**4. Lemma III (the column III outside N′).**'):]
sa = sa[:sa.index('\n')]
sb = b[b.index('**2. Lemma III12 (the column III outside N′).**'):]
sb = sb[:sb.index('\n')]
print("R10's statement:", sa[:420])
print("this text's statement:", sb[:520])
