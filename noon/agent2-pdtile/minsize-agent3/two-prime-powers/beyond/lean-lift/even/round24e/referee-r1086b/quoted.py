# Referee, second look: every line of the output blocks of part 3 of the revised text against the output files of r1086:
# is it (cut or whole) a line of an output on disk, and of which file; and is that file younger than its program?
import os, glob, sys
R = '/home/agent3/lean/lift-check/even/round24e/r1086/'
text = open(R + 'result.as-at-second-look.md').read().split('\n')
start = next(i for i, l in enumerate(text) if l.startswith('## 3. The tests')); end = next(i for i, l in enumerate(text) if l.startswith('## 4.'))
outs = {}
for f in sorted(glob.glob(R + '*.out')):
    outs[os.path.basename(f)] = open(f).read().split('\n')
inblock = False; quoted = []
for i in range(start, end):
    l = text[i]
    if l.startswith('```'): inblock = not inblock; continue
    if inblock and l.strip(): quoted.append((i + 1, l))
missing = []; files = {}
for no, l in quoted:
    hit = [f for f, ls in outs.items() if any(x == l or (len(l) >= 330 and x.startswith(l)) for x in ls)]
    if not hit: missing.append((no, l[:160]))
    for f in hit: files[f] = files.get(f, 0) + 1
print('quoted lines in the blocks of part 3:', len(quoted), '; not found in any output of r1086:', len(missing))
for m in missing: print('  NOT FOUND, text line', m[0], ':', m[1])
print('outputs that hold a quoted line:', len(files), 'of', len(outs), 'outputs on disk')
print('outputs on disk with no quoted line:', sorted(set(outs) - set(files)))
