# Compare sections 2-5 of v1 and v2 word by word after removing the Lean-note wrappers.
import re, sys, difflib
base = '/home/agent3/paper2/'
def norm(s):
    s = s.replace('{\\raggedright\\leannote ', ' ').replace('{\\leannote ', ' ')
    s = s.replace('\\emph{In Lean:}', ' ')
    s = s.replace('\\par}', ' ')
    return s.split()
tot_notes = 0
for f in ['sec-slices.tex', 'sec-one.tex', 'sec-odd.tex', 'sec-two.tex']:
    a_raw = open(base + 'v1-before-W/' + f).read(); b_raw = open(base + 'v2-as-sent/' + f).read()
    n1 = a_raw.count('\\emph{In Lean:}'); n2 = b_raw.count('\\leannote '); n3 = b_raw.count('\\par}')
    tot_notes += n2
    a, b = norm(a_raw), norm(b_raw)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('==', f, ' In-Lean heads v1:', n1, ' leannote v2:', n2, ' closing \\par} v2:', n3, ' braces v1/v2:', a_raw.count('{')-a_raw.count('}'), b_raw.count('{')-b_raw.count('}'))
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('   ', tag, '| v1:', ' '.join(a[max(0,i1-3):i2+3])[:260], '| v2:', ' '.join(b[max(0,j1-3):j2+3])[:330])
print('leannote heads in all four sections of v2:', tot_notes)
