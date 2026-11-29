"""Print each occurrence of the given patterns (regex, case-insensitive) with context.
usage: ctx.py WIDTH PATTERN FILE [FILE ...]"""
import re, sys
w = int(sys.argv[1]); pat = re.compile(sys.argv[2], re.I)
for f in sys.argv[3:]:
    try:
        L = open(f, encoding='utf-8', errors='replace').read().split('\n')
    except OSError as e:
        print('!!', f, e); continue
    n = 0
    for i, l in enumerate(L, 1):
        for m in pat.finditer(l):
            n += 1
            a, b = max(0, m.start() - w), min(len(l), m.end() + w)
            print(f'{f.split("/")[-1]}:{i}: …{l[a:b]}…')
    print(f'== {f}: {n} occurrences')
