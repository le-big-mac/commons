"""After the second looks: exact replacements (each Old found once in its part file), read from revise3.txt."""
import sys
blocks = []
cur = None; mode = None
for line in open('revise3.txt', encoding='utf-8').read().split('\n'):
    if line.startswith('@@FILE '):
        cur = {'file': line[7:].strip(), 'name': '', 'old': [], 'new': []}; mode = None
    elif line.startswith('@@NAME '):
        cur['name'] = line[7:].strip()
    elif line == '@@OLD':
        mode = 'old'
    elif line == '@@NEW':
        mode = 'new'
    elif line == '@@END':
        blocks.append(cur); cur = None; mode = None
    elif mode:
        cur[mode].append(line)
texts = {}
for b in blocks:
    f = b['file']
    if f not in texts:
        texts[f] = open(f, encoding='utf-8').read()
    old = '\n'.join(b['old']); new = '\n'.join(b['new'])
    n = texts[f].count(old)
    assert n == 1 and old, (b['name'], f, n)
    texts[f] = texts[f].replace(old, new)
for f in texts:
    open(f, 'w', encoding='utf-8').write(texts[f])
for b in blocks:
    print('%s | %s' % (b['file'], b['name']))
print('replacements made: %d in %d files' % (len(blocks), len(texts)))
