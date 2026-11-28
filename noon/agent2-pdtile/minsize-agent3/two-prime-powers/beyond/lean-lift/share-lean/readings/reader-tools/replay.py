"""Replay the pairs of apply_first_reading.py on the texts as first read; is the result the text as it stands?"""
import ast, os
H = os.path.expanduser
tree = ast.parse(open('apply_first_reading.py', encoding='utf-8').read())
start = {'R': 'as-first-read/README.candidate.as-read.md.txt', 'S': 'as-first-read/section-26.as-read.md.txt', 'build_X.py': 'as-first-read/build_X.py',
         'signs-bullet.txt': 'as-first-read/signs-bullet.txt', 'clock-line.txt': 'as-first-read/clock-line.txt', 'score': 'as-first-read/score-share-lean.as-read.md.txt'}
now = {'R': H('~/lean/share-post/README.candidate.md'), 'S': 'section-26.draft.md', 'build_X.py': 'build_X.py', 'signs-bullet.txt': 'signs-bullet.txt',
       'clock-line.txt': 'clock-line.txt', 'score': H('~/lean/share-post/score-share-lean.md')}
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'edit':
        t = node.args[0]
        key = t.id if isinstance(t, ast.Name) else (t.value if isinstance(t, ast.Constant) else 'score')
        s = open(start[key], encoding='utf-8').read(); n = 0
        for el in node.args[1].elts:
            a, b = el.elts[0].value, el.elts[1].value
            assert s.count(a) == 1, (key, a[:50]); s = s.replace(a, b); n += 1
        cur = open(now[key], encoding='utf-8').read()
        print(f'{key:18s} pairs {n:2d}; replayed text equals the text as it stands: {s == cur}')
        if s != cur:
            import difflib
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, s, cur, autojunk=False).get_opcodes():
                if tag != 'equal': print('    ', tag, repr(s[i1:i2][:200]), '->', repr(cur[j1:j2][:300]))
