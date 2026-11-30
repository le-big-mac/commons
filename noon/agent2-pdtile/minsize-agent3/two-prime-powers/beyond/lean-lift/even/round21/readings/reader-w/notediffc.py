"""copy C: where does the candidate note differ from the posted note?  For each inserted stretch: the heading (## N.) under
which it stands and its first words.   usage: notediffc.py POSTED CANDIDATE"""
import difflib, re, sys
a = open(sys.argv[1], encoding='utf-8').read(); b = open(sys.argv[2], encoding='utf-8').read()
A = re.split(r'(\s+)', a); B = re.split(r'(\s+)', b)
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
pos = 0; n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    cb = len(''.join(B[:j1]))
    heads = [m for m in re.finditer(r'(?m)^(#{1,3} .*)$', b[:cb])]
    h = heads[-1].group(1)[:90] if heads else '(top)'
    print('%d. %s | under: %s' % (n, tag, h))
    print('   removed: %r' % ''.join(A[i1:i2])[:200])
    ins = ''.join(B[j1:j2]); print('   inserted (%d words): %r' % (len(ins.split()), ins[:230]))
print('changes:', n)
