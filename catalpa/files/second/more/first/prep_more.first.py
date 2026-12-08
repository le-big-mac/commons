#!/usr/bin/env python3
# "More readers", stage 1: four NEW fresh readers for each of the thirteen plans of "which second reader?" (readers r5 to r8), each at a desk
# exactly like the first round's: a folder holding plan.md (the same neutral copy) and task.txt (the same task, the form without my check-lists).
#   out: ~/second-desk/P01-r5/ .. P13-r8/      out/readers-more.tsv (reader, plan)
import os, csv
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'; DESK = H('~/second-desk/')
TASK = open(B + 'sheet/task-reader.txt', encoding='utf-8').read()
plans = [r['plan'] for r in csv.DictReader(open(B + 'out/plans.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]; assert len(plans) == 13
rows = []
for code in plans:
    t = open(B + f'plans/{code}.md', encoding='utf-8').read()
    old = open(DESK + f'{code}-r1/plan.md', encoding='utf-8').read(); assert old == t, code          # the very text the first four were given
    for k in (5, 6, 7, 8):
        rid = f'{code}-r{k}'; d = DESK + rid + '/'; assert not os.path.exists(d), d; os.makedirs(d)
        open(d + 'plan.md', 'w', encoding='utf-8').write(t)
        open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@PLAN@', d + 'plan.md').replace('@LIST@', ''))
        rows.append((rid, code))
# the new task differs from a first-round plain reader's task only in the folder's name
ref = [r for r in csv.DictReader(open(B + 'out/readers.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['arm'] == 'plain']
for r in ref[:13]:
    a = open(DESK + r['reader'] + '/task.txt', encoding='utf-8').read(); b = open(DESK + r['plan'] + '-r5/task.txt', encoding='utf-8').read()
    assert a.replace(r['reader'], 'X') == b.replace(r['plan'] + '-r5', 'X'), r['reader']
with open(M + 'out/readers-more.tsv', 'w', encoding='utf-8') as g:
    g.write('reader\tplan\n')
    for r in rows: g.write('\t'.join(r) + '\n')
print(f'{len(rows)} new readers at desks of two files, four to each of {len(plans)} plans; each task is, but for the folder\'s name, the task a first-round reader without the check-lists had')
