"""For each pair (old, new) of apply_first_reading.py: is new in the file as it stands; which inserted words are not word for word in my report."""
import ast, difflib, os, re
H = os.path.expanduser
src = open('apply_first_reading.py', encoding='utf-8').read()
rep = open('report-reader.md', encoding='utf-8').read()
rep_n = re.sub(r'\s+', ' ', rep)
tree = ast.parse(src)
files = {'R': H('~/lean/share-post/README.candidate.md'), 'S': 'section-26.draft.md'}
n = 0
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'edit':
        tgt = node.args[0]
        if isinstance(tgt, ast.Name): path = files[tgt.id]
        elif isinstance(tgt, ast.Constant): path = tgt.value
        else: path = H('~/lean/share-post/score-share-lean.md')   # the program edits the original; I look at the posted copy
        cur = open(path, encoding='utf-8').read()
        for el in node.args[1].elts:
            a, b = el.elts[0].value, el.elts[1].value; n += 1
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            ins = [b[j1:j2] for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ('insert', 'replace')]
            whole = ''.join(ins) if len(ins) == 1 else None
            # the new text with the unchanged head and tail cut off
            k = 0
            while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
            t = 0
            while t < min(len(a), len(b)) - k and a[-1 - t] == b[-1 - t]: t += 1
            new = b[k:len(b) - t]
            # back off to word boundaries
            inrep = re.sub(r'\s+', ' ', new).strip() in rep_n
            print(f'{n:2d} {os.path.basename(path)[:22]:22s} now in file: {cur.count(b) == 1!s:5s} new words in my report word for word: {inrep!s:5s} | {new[:110]!r}')
