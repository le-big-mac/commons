"""Second look: apply the renaming mechanically to the copy as returned, and list what else differs from the revised text;
then list every place in the revised text where an old or a new name stands."""
import re, difflib, sys
old = open('/home/agent3/lean/lift-check/even/nine/n1/result.as-returned.md').read()
new = open('/home/agent3/lean/lift-check/even/nine/n1/result.md').read()
cnt = {}
def sub(pat, rep, s):
    s2, k = re.subn(pat, rep, s); cnt[pat] = k; return s2
m = old
m = sub(r'\(S([2-9])([);])', r'(8.\1\2', m)
m = sub(r'Lemmas T, S, N', 'Lemmas T, 8, N', m)
m = sub(r'Lemmas S and N', 'Lemmas 8 and N', m)
m = sub(r'Lemma S(?![0-9A-Za-z])', 'Lemma 8', m)
print('mechanical replacements in the copy as returned:', cnt, 'sum', sum(cnt.values()))
left = [(i + 1, l) for i, l in enumerate(m.split('\n')) if re.search(r'\(S[0-9]|Lemma S|Lemmas [^.;]*\bS\b', l)]
print('old names left in the copy as returned after the mechanical renaming:', left)
# lines of the mechanically renamed copy that are not in the revised text = lines changed for another reason
ml, nl = m.split('\n'), new.split('\n')
sm = difflib.SequenceMatcher(None, ml, nl, autojunk=False)
print('--- hunks that differ after the mechanical renaming (old line range -> new line range, first 90 characters of each old line):')
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print(tag, 'old %d-%d' % (i1 + 1, i2), 'new %d-%d' % (j1 + 1, j2))
        for l in ml[i1:i2]: print('    - ' + l[:110])
print('--- every line of the REVISED text with an old name (S2..S9, Lemma S, moduli prime to 3):')
for i, l in enumerate(nl):
    for mm in re.finditer(r'\(S[0-9][^)]{0,3}\)?|Lemmas? [^.;:]{0,12}\bS[0-9]?\b|moduli prime to 3|\(S-[a-c]\)', l):
        print('   line', i + 1, ':', l[max(0, mm.start() - 60):mm.end() + 50])
print('--- count of new names in the revised text:')
for pat in [r'\(8\.[2-9]', r'Lemma 8\b', r'Lemmas T, 8, N', r'Lemmas 8 and N', r'8\.r']:
    print('  ', pat, len(re.findall(pat, new)))
print('--- every "8.<digit>" in the revised text that is not of the form (8.2)..(8.9):')
for i, l in enumerate(nl):
    for mm in re.finditer(r'(?<![0-9(])8\.[0-9]|\(8\.[01]|\(8\.[2-9][0-9]', l):
        print('   line', i + 1, ':', l[max(0, mm.start() - 40):mm.end() + 40])
