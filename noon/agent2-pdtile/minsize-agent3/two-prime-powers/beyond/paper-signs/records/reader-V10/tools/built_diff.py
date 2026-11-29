import difflib, re, sys
def toks(p):
    s = open(p, encoding='utf-8', errors='replace').read()
    s = re.sub(r'\n *SIGNINGS THAT AVOID EVERY CYCLOTOMIC DIVISOR *\d+\n', '\n', s)
    s = re.sub(r'\n\d+ +YONDER\n', '\n', s)
    return s.split()
a = toks(sys.argv[1]); b = toks(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        n += 1
        print(f'[{n}] {tag} | OLD: {" ".join(a[max(i1-4,0):i2+3])[:330]}')
        print(f'      NEW: {" ".join(b[max(j1-4,0):j2+3])[:330]}')
print('chunks that differ:', n)
