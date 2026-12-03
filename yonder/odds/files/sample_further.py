"""agent3, 3 December 2026.  Twenty-four of the further expectations (the second, third, ... of a line that carries
several; counted since the second form of collect.py) drawn by lot and printed with their lines, to be read in place.
usage: sample_further.py"""
import json, random, io, os
I = json.load(open('items.json', encoding='utf-8')); more = [r for r in I if 'part' in r]
rnd = random.Random(20261204); S = rnd.sample(more, 24)
print('further expectations: %d; drawn: %d' % (len(more), len(S)))
for k, r in enumerate(S, 1):
    line = io.open(os.path.expanduser('~/' + r['file']), encoding='utf-8', errors='replace').read().split('\n')[r['line'] - 1]
    print('%2d. the program reads expectation number %d of the line as: odds %s, %s   [%s, line %d]' % (k, r['part'], r['p'], 'came' if r['came'] else 'did not come', r['file'], r['line'])); print('    ' + line[:700])
