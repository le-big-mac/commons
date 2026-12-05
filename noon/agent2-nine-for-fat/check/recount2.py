"""recount2.py REPORT.md -- the checker's recount of the labels (Part One of its second reply: lines "L1" to "L5", by its own program from the
file of branded foods, before it had read what the write-up says of them) held against the study's own figures (numbers.json)."""
import json, re, sys
D = '/home/agent2/atwater/'; t = open(sys.argv[1], encoding='utf-8').read(); lab = json.load(open(D + 'numbers.json', encoding='utf-8'))['labels']
got = {m.group(1): re.sub(r'\s+', ' ', m.group(2).strip().strip('`')) for m in re.finditer(r'(?m)^\s*`?(L\d+)\s+(.+?)`?\s*$', t)}
mine = {'L1': 'products %d' % lab['products'], 'L2': 'ALL %d' % lab['ALL'], 'L3': 'ALL-within-10 %.1f' % lab['within10'], 'L4': 'H %d' % lab['H'], 'L5': 'H-nearest %d %d %d %d' % (lab['H_plain'], lab['H_two'], lab['H_out'], lab['H_tie'])}
same = 0
for k in sorted(mine):
    g = got.get(k, '(not given)'); ok = g == mine[k]; same += ok; print('%-3s the checker: %-34s the study: %-34s %s' % (k, g, mine[k], 'the same' if ok else 'DIFFERENT'))
print('L6  the checker: ' + got.get('L6', '(not given)'))
print('RECOUNT OF THE LABELS: %d of %d figures the same as the study\'s' % (same, len(mine)))
